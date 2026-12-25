"""Merge per-batch agent outputs (08_Intermediate) into canonical files in 01_Data.

Only batches whose task status is COMPLETED or VERIFIED are merged. Training split only, unless
--include-holdout is passed (allowed only after the framework freeze; holdout output goes to
separate *_Holdout files so the training files stay unchanged).

What it does
- Chart records: applies reviewer corrections (08_Intermediate/Chart_Analysis/corrections_*.jsonl),
  recording every change in `corrections_applied`.
- `capture_timing` "intraday" becomes "unknown" when every linked message was posted with the market
  closed (nothing in the archive shows when such a screenshot was taken; DECISIONS.md D-021).
- Text and document records: applies auditor corrections (Agent_Reports/*_corrections.jsonl).
  Record-level "drop or mark duplicate" corrections move a record to Evidence_Superseded.jsonl.
  Free-text corrections to analysis.md are logged, not applied (analysis.md is not canonical data).
- Evidence ID collisions (document batches reusing a chat anchor already used by a student-room batch):
  the document-batch record gets an unused letter (from z downwards) and references inside its batch
  are rewritten. Logged in Merge_Log.json.
- Trades and sessions described by more than one batch: the review-channel version is primary and the
  others are attached under `other_accounts`.
- An unknown trade result without a note on profit or loss has no `outcome.basis`.
- Escalations: status taken from reviewer verdict tables (Agent_Reports/ACR-*.md) where present.
- Files that would be empty (superseded records or documents of the holdout) are not written.

Outputs (01_Data): Chart_Records.jsonl, Evidence.jsonl, Evidence_Superseded.jsonl, Trades.jsonl,
Trade_Journal.csv, Sessions.jsonl, Blocks.jsonl, QA_Pairs.jsonl, Documents.jsonl, Escalations.jsonl,
Merge_Log.json. Standard library only.
"""
from __future__ import annotations

import argparse
import copy
import csv
import glob
import json
import re
import string
from collections import Counter, defaultdict
from pathlib import Path

from common import BATCH_DIR, CONTROL, DATA, INTERMEDIATE, REPO_ROOT, log_event, read_json

DONE = {"COMPLETED", "VERIFIED"}
TEXT_FILES = ["blocks", "sessions", "trades", "evidence", "qa_pairs", "documents"]


def jl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    out = []
    with path.open(encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def wjl(path: Path, rows: list[dict], skip_empty: bool = False) -> None:
    if skip_empty and not rows:
        path.unlink(missing_ok=True)
        return
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False, sort_keys=False) + "\n")


def get_path(obj, dotted):
    cur = obj
    for part in dotted.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return None, False
        cur = cur[part]
    return cur, True


def set_path(obj, dotted, value):
    parts = dotted.split(".")
    cur = obj
    for part in parts[:-1]:
        if not isinstance(cur.get(part), dict):
            cur[part] = {}
        cur = cur[part]
    cur[parts[-1]] = value


def replace_ids(obj, mapping):
    """Return a copy of obj with string values equal to a mapped ID replaced."""
    if isinstance(obj, dict):
        return {k: replace_ids(v, mapping) for k, v in obj.items()}
    if isinstance(obj, list):
        return [replace_ids(v, mapping) for v in obj]
    if isinstance(obj, str) and obj in mapping:
        return mapping[obj]
    return obj


def task_status() -> dict:
    tq = read_json(CONTROL / "TASK_QUEUE.json")
    tasks = tq["tasks"] if isinstance(tq, dict) else tq
    return {t["task_id"]: t["status"] for t in tasks}


def batch_priority(batch_id: str) -> int:
    """Lower is preferred as the primary account: review channel, then student room, then documents."""
    if batch_id.startswith(("TB-R", "TBH-R")):
        return 0
    if batch_id.startswith(("TB-S", "TBH-S")):
        return 1
    return 2


def acr_verdicts() -> dict:
    """Parse '| ESC-... | refs | VERDICT | ... |' rows from advanced-chart-reviewer reports
    (Agent_Reports/ACR-*.md) and Phase 5 synthesis tasks (Synthesis/<TASK_ID>/escalations.md).
    A resolving verdict (RESOLVED, CONFIRMED, CORRECTED) from any source wins over UNRESOLVED."""
    found = {}
    sources = [(Path(r), "advanced-chart-reviewer ({})".format(Path(r).stem))
               for r in sorted(glob.glob(str(INTERMEDIATE / "Agent_Reports" / "ACR-*.md")))]
    sources += [(Path(r), "{} (synthesis)".format(Path(r).parent.name))
                for r in sorted(glob.glob(str(INTERMEDIATE / "Synthesis" / "*" / "escalations.md")))]
    for rep, who in sources:
        columns = None
        for line in rep.read_text(encoding="utf-8").splitlines():
            if re.fullmatch(r"\|(\s*:?-+:?\s*\|)+", line.strip()):
                columns = line.count("|") - 1
            m = re.match(r"\|\s*(ESC-\S+?-\d\d)(?=[\s|(])[^|]*\|[^|]*\|\s*([A-Z]+)", line)
            if m:
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if columns and len(cells) != columns:
                    raise SystemExit(f"{rep.parent.name}/{rep.name}: the row of {m.group(1)} has {len(cells)} cells, the "
                                     f"table has {columns}; a '|' inside the text would cut the answer")
                found.setdefault(m.group(1), []).append(
                    {"verdict": m.group(2), "report": rep.stem, "by": who,
                     "resolution": cells[-1][:1500] if cells else None})
    out = {}
    for esc_id, vs in found.items():
        good = [v for v in vs if v["verdict"] in ("RESOLVED", "CONFIRMED", "CORRECTED")]
        out[esc_id] = dict(good[0] if good else vs[-1], all_verdicts=[(v["by"], v["verdict"]) for v in vs])
    return out


def downgrade_capture_timing(rec: dict, phase: dict) -> bool:
    """'intraday' needs a message posted in PRE or RTH; otherwise the capture time is unknown."""
    if rec.get("capture_timing") != "intraday":
        return False
    phases = [phase[m] for m in rec.get("message_ids") or [] if m in phase]
    if not phases or any(p in ("PRE", "RTH") for p in phases):
        return False
    rec["capture_timing"] = "unknown"
    rec.setdefault("corrections_applied", []).append(
        {"field": "capture_timing", "reviewer": "merge_extraction.py (rule)", "source": "DECISIONS.md D-021",
         "reason": "was 'intraday'; every linked message was posted with the market closed", "old_mismatch": False})
    return True


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--include-holdout", action="store_true",
                    help="merge holdout batches into *_Holdout files (only after the framework freeze)")
    a = ap.parse_args()

    status = task_status()
    splits = ["training"] + (["holdout"] if a.include_holdout else [])
    phase = {m["message_id"]: m["et_phase"] for m in jl(DATA / "Messages.jsonl")}
    log = {"batches": {}, "corrections": {"chart_applied": 0, "chart_old_mismatch": 0, "text_applied": 0,
                                           "text_skipped": [], "superseded": []},
           "evidence_id_remaps": {}, "trade_multi_account": [], "session_multi_account": [],
           "qa_duplicates": [], "block_duplicates": [], "missing_outputs": []}

    for split in splits:
        suffix = "" if split == "training" else "_Holdout"
        batches = []
        for p in sorted(BATCH_DIR.glob("*.json")):
            b = read_json(p)
            if b.get("split") != split or b.get("kind") not in ("visual", "text", "document"):
                continue
            st = status.get(b["batch_id"])
            log["batches"][b["batch_id"]] = st
            if st in DONE:
                batches.append(b)

        # ---------------- charts ----------------
        corr = defaultdict(list)
        cdir = INTERMEDIATE / ("Chart_Analysis" if split == "training" else "Holdout/Chart_Analysis")
        for cf in sorted(cdir.glob("corrections_*.jsonl")):
            for c in jl(cf):
                c["_source"] = cf.name
                corr[c["img_id"]].append(c)
        charts = []
        capture_downgraded = 0
        for b in batches:
            if b["kind"] != "visual":
                continue
            path = REPO_ROOT / b["output"]
            rows = jl(path)
            if not rows:
                log["missing_outputs"].append(b["batch_id"])
            for r in rows:
                r.setdefault("batch_id", b["batch_id"])
                applied = []
                for c in corr.get(r["img_id"], []):
                    cur, ok = get_path(r, c["field"])
                    mismatch = ok and c.get("old") is not None and cur != c.get("old")
                    set_path(r, c["field"], c["new"])
                    applied.append({"field": c["field"], "reviewer": c.get("reviewer"),
                                    "source": c["_source"], "reason": (c.get("reason") or "")[:300],
                                    "old_mismatch": bool(mismatch)})
                    log["corrections"]["chart_applied"] += 1
                    log["corrections"]["chart_old_mismatch"] += int(bool(mismatch))
                if applied:
                    r["corrections_applied"] = applied
                capture_downgraded += downgrade_capture_timing(r, phase)
                charts.append(r)
        charts.sort(key=lambda r: (r.get("batch_id", ""), r["img_id"]))
        wjl(DATA / f"Chart_Records{suffix}.jsonl", charts)

        # ---------------- text and documents ----------------
        per_batch = {}
        for b in batches:
            if b["kind"] == "visual":
                continue
            d = REPO_ROOT / b["output_dir"]
            recs = {k: jl(d / f"{k}.jsonl") for k in TEXT_FILES}
            if not recs["evidence"] and not recs["blocks"]:
                log["missing_outputs"].append(b["batch_id"])
            for k in TEXT_FILES:
                for r in recs[k]:
                    r.setdefault("batch_id", b["batch_id"])
            per_batch[b["batch_id"]] = recs

        # auditor corrections for text records
        rdir = INTERMEDIATE / ("Agent_Reports" if split == "training" else "Holdout/Agent_Reports")
        superseded = []
        for cf in sorted(rdir.glob("*_corrections.jsonl")):
            for c in jl(cf):
                fpath = c.get("file", "")
                m = re.search(r"Monthly_Analysis/([^/]+)/([a-z_]+)\.(jsonl|md)$", fpath)
                if not m or m.group(3) == "md" or m.group(1) not in per_batch:
                    log["corrections"]["text_skipped"].append({"record": c.get("record_id"), "field": c.get("field"),
                                                               "why": "analysis.md or batch not merged"})
                    continue
                kind = m.group(2)
                rows = per_batch[m.group(1)].get(kind, [])
                key = {"evidence": "evidence_id", "trades": "trade_id", "sessions": "session_id",
                       "blocks": "block_id", "qa_pairs": "qa_id", "documents": "document_id"}.get(kind)
                if c["field"] == "(new record)":  # one record that held two trades is split
                    rows.append({**copy.deepcopy(c["new"]), "batch_id": m.group(1),
                                 "corrections_applied": [{"field": "(new record)", "source": cf.name, "reason": (c.get("reason") or "")[:300],
                                                          "severity": c.get("severity")}]})
                    log["corrections"]["text_applied"] += 1
                    continue
                target = next((r for r in rows if r.get(key) == c["record_id"]), None)
                if target is None:
                    log["corrections"]["text_skipped"].append({"record": c["record_id"], "field": c["field"],
                                                               "why": "record not found"})
                    continue
                field = c["field"]
                note = {"field": field, "source": cf.name, "reason": (c.get("reason") or "")[:300],
                        "severity": c.get("severity")}
                if field == "(record)":
                    target["superseded"] = True
                    target["superseded_note"] = c.get("new")
                    dup = re.findall(r"EV-[RS]-\d{8}-\d{3}-[a-z]", str(c.get("new")))
                    if dup:
                        target["duplicate_of"] = dup
                    superseded.append(c["record_id"])
                elif field == "temporal_class / retrospective_account":
                    tc, ra = [x.strip() for x in str(c["new"]).split("/")]
                    target["temporal_class"] = tc
                    target["retrospective_account"] = ra.lower() == "true"
                elif re.fullmatch(r"[a-z_]+(\.[a-z_]+)*", field):
                    set_path(target, field, c["new"])
                else:
                    log["corrections"]["text_skipped"].append({"record": c["record_id"], "field": field,
                                                               "why": "free-text field description"})
                    continue
                target.setdefault("corrections_applied", []).append(note)
                log["corrections"]["text_applied"] += 1
        log["corrections"]["superseded"] = superseded

        # evidence ID collisions: keep the higher-priority batch's ID, re-letter the other
        owner = {}
        for bid in sorted(per_batch, key=lambda x: (batch_priority(x), x)):
            for e in per_batch[bid]["evidence"]:
                owner.setdefault(e["evidence_id"], bid)
        used = Counter(e["evidence_id"] for recs in per_batch.values() for e in recs["evidence"])
        all_ids = set(used)
        for bid, recs in per_batch.items():
            mapping = {}
            for e in recs["evidence"]:
                eid = e["evidence_id"]
                if used[eid] > 1 and owner[eid] != bid:
                    stem = eid[:-1]
                    for letter in reversed(string.ascii_lowercase):
                        if stem + letter not in all_ids:
                            mapping[eid] = stem + letter
                            all_ids.add(stem + letter)
                            break
            if mapping:
                log["evidence_id_remaps"][bid] = mapping
                for k in TEXT_FILES:
                    recs[k] = [replace_ids(r, mapping) for r in recs[k]]

        evidence = [e for recs in per_batch.values() for e in recs["evidence"]]
        ev_main = [e for e in evidence if not e.get("superseded")]
        ev_sup = [e for e in evidence if e.get("superseded")]
        ev_main.sort(key=lambda e: e["evidence_id"])
        wjl(DATA / f"Evidence{suffix}.jsonl", ev_main)
        wjl(DATA / f"Evidence_Superseded{suffix}.jsonl", ev_sup, skip_empty=True)

        def merge_accounts(kind, key, logname):
            groups = defaultdict(list)
            for bid, recs in per_batch.items():
                for r in recs[kind]:
                    groups[r[key]].append(r)
            out = []
            for k in sorted(groups):
                rs = sorted(groups[k], key=lambda r: (batch_priority(r["batch_id"]), r["batch_id"]))
                prim = copy.deepcopy(rs[0])
                if len(rs) > 1:
                    prim["other_accounts"] = rs[1:]
                    log[logname].append({key: k, "batches": [r["batch_id"] for r in rs]})
                out.append(prim)
            return out

        for recs in per_batch.values():
            for t in recs["trades"]:
                o = t.get("outcome")
                if isinstance(o, dict) and o.get("result") in (None, "unknown") and not o.get("pnl_note"):
                    o["basis"] = None
        trades = merge_accounts("trades", "trade_id", "trade_multi_account")
        sessions = merge_accounts("sessions", "session_id", "session_multi_account")
        wjl(DATA / f"Trades{suffix}.jsonl", trades)
        wjl(DATA / f"Sessions{suffix}.jsonl", sessions)

        def unique(kind, key, logname):
            seen, out = {}, []
            for bid in sorted(per_batch, key=lambda x: (batch_priority(x), x)):
                for r in per_batch[bid][kind]:
                    if r.get(key) in seen:
                        log[logname].append({key: r.get(key), "kept": seen[r.get(key)], "dropped_from": bid})
                        continue
                    seen[r.get(key)] = bid
                    out.append(r)
            return sorted(out, key=lambda r: str(r.get(key)))

        wjl(DATA / f"Blocks{suffix}.jsonl", unique("blocks", "block_id", "block_duplicates"))
        wjl(DATA / f"QA_Pairs{suffix}.jsonl", unique("qa_pairs", "qa_id", "qa_duplicates"))
        docs = [r for recs in per_batch.values() for r in recs["documents"]]
        wjl(DATA / f"Documents{suffix}.jsonl", docs, skip_empty=True)

        # trade journal CSV
        with (DATA / f"Trade_Journal{suffix}.csv").open("w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(["trade_id", "trading_date", "ticker", "direction", "status", "setup_labels_raw",
                        "entry_prices", "exit_prices", "stop", "outcome_result", "pnl_note", "evidence_ids",
                        "chart_ids", "batch_id", "other_account_batches"])
            for t in trades:
                ex = t.get("execution") or {}
                entries = [str(x.get("price")) for x in ex.get("entries") or [] if isinstance(x, dict) and x.get("price") is not None]
                exits = [str(x.get("price")) for x in ex.get("exits") or [] if isinstance(x, dict) and x.get("price") is not None]
                stop = (ex.get("stop") or {}).get("price") if isinstance(ex.get("stop"), dict) else None
                evs = sorted({i for x in (ex.get("entries") or []) + (ex.get("exits") or []) if isinstance(x, dict)
                              for i in x.get("evidence_ids") or []} | set(t.get("evidence_ids") or []))
                out = t.get("outcome") or {}
                w.writerow([t.get("trade_id"), t.get("trading_date"), t.get("ticker"), t.get("direction"),
                            t.get("status"), "; ".join(t.get("setup_labels_raw") or []), " / ".join(entries),
                            " / ".join(exits), stop, out.get("result") if isinstance(out, dict) else None,
                            out.get("pnl_note") if isinstance(out, dict) else None, " ".join(evs),
                            " ".join(t.get("chart_ids") or []), t.get("batch_id"),
                            " ".join(r["batch_id"] for r in t.get("other_accounts", []))])

        # escalations
        edir = INTERMEDIATE / ("Escalations" if split == "training" else "Holdout/Escalations")
        verdicts = acr_verdicts()
        esc = []
        for f in sorted(edir.glob("*.jsonl")):
            if f.stem not in log["batches"] or log["batches"][f.stem] not in DONE:
                continue
            for e in jl(f):
                e.setdefault("batch_id", f.stem)
                v = verdicts.get(e.get("escalation_id"))
                if v:
                    e["status"] = "RESOLVED" if v["verdict"] in ("CONFIRMED", "CORRECTED") else v["verdict"]
                    e["resolution"] = v["resolution"]
                    e["resolved_by"] = v["by"]
                    if len(v["all_verdicts"]) > 1:
                        e["verdict_sources"] = v["all_verdicts"]
                esc.append(e)
        wjl(DATA / f"Escalations{suffix}.jsonl", esc)

        log[f"counts{suffix}"] = {
            "batches_merged": len(batches), "chart_records": len(charts),
            "capture_timing_downgraded": capture_downgraded, "evidence": len(ev_main),
            "evidence_superseded": len(ev_sup), "trades": len(trades), "sessions": len(sessions),
            "qa_pairs": sum(len(r["qa_pairs"]) for r in per_batch.values()), "documents": len(docs),
            "escalations": len(esc), "escalations_by_status": dict(Counter(e.get("status") for e in esc)),
            "evidence_by_classification": dict(Counter(e.get("classification") for e in ev_main)),
            "evidence_by_confidence": dict(Counter(e.get("confidence") for e in ev_main)),
            "evidence_by_author_role": dict(Counter(e.get("author_role") for e in ev_main)),
        }

    (DATA / "Merge_Log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    log_event("merge_extraction", splits=splits, **{k: v for k, v in log.items() if k.startswith("counts")})
    for k, v in log.items():
        if k.startswith("counts"):
            print(k, json.dumps(v, ensure_ascii=False))
    print("text corrections skipped:", len(log["corrections"]["text_skipped"]),
          "| evidence remaps:", sum(len(v) for v in log["evidence_id_remaps"].values()),
          "| multi-account trades:", len(log["trade_multi_account"]),
          "| missing outputs:", log["missing_outputs"])


if __name__ == "__main__":
    main()
