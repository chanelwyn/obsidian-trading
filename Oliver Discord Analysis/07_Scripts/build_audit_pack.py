#!/usr/bin/env python3
"""Build the tables for an outside auditor in 09_External_Audit/ from tracked records.

  CLAIMS_REGISTER.csv     one row per claim: principles, setup conditions, conflicts and measured results, each with its
                          source lines in the archive, support, counterevidence, confidence, audits and where it is used
  COVERAGE_MATRIX.csv     one row per file of the archive: hash, what was done with it, records made from it
  COVERAGE_MESSAGES.csv   one row per message: place in the log, batch that read it, records that cite it

  python build_audit_pack.py           # write the three tables
  python build_audit_pack.py --check   # compare with the tracked tables; writes nothing

Standard library only. Paths in the tables are relative to the repository root.
"""
from __future__ import annotations

import csv
import glob
import io
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (ASSISTANT, BATCH_DIR, CHANNELS, CONTROL, DATA, INTERMEDIATE, MASTERY, METHOD, OUTPUT_DIR,  # noqa: E402
                    VALIDATION, VISUAL, read_json, read_jsonl, rel)

OUT = OUTPUT_DIR / "09_External_Audit"
REPORTS = INTERMEDIATE / "Agent_Reports"
ID_RE = re.compile(r"\b(?:KR-\d{4}|CON-\d{3}|SET-[A-Z0-9-]+-M\d+)\b")
MSG_RE = re.compile(r"^(?:EV-)?([RS]-\d{8}-\d{3})")
JOIN = "; "


def both(name: str) -> list[dict]:
    """Records of the period before the freeze, then of the later months."""
    return [r for s in ("", "_Holdout") if (DATA / f"{name}{s}.jsonl").exists() for r in read_jsonl(DATA / f"{name}{s}.jsonl")]


def message_of(record_id: str) -> str | None:
    m = MSG_RE.match(record_id)
    return m.group(1) if m else None


def by_channel(message_id: str) -> str:
    return rel(CHANNELS[message_id[0]])


def used_in() -> dict[str, list[str]]:
    """Which deliverable names which claim ID."""
    found: dict[str, set] = defaultdict(set)
    for folder in (METHOD, VISUAL, MASTERY, ASSISTANT, VALIDATION):
        for path in sorted(folder.rglob("*")):
            if path.suffix in (".md", ".json", ".jsonl") and path.is_file():
                for cid in set(ID_RE.findall(path.read_text(encoding="utf-8"))):
                    found[cid].add(path.relative_to(OUTPUT_DIR).as_posix())
    return {k: sorted(v) for k, v in found.items()}


def audits() -> dict[str, list[str]]:
    """Verdicts of the independent auditors and of the check against the later months, by claim ID."""
    out: dict[str, list[str]] = defaultdict(list)
    for path in sorted(REPORTS.glob("P[69]-AUD-*_verdicts.jsonl")):
        name = path.name.replace("_verdicts.jsonl", "")
        for r in read_jsonl(path):
            ids = ID_RE.findall(r["claim_id"])
            kinds = f" ({', '.join(r['error_types'])})" if r.get("error_types") else ""
            for cid in ids or [r["claim_id"]]:
                out[cid].append(f"{name}: {r['verdict']}{kinds}{', material' if r.get('material') else ''}")
    return out


def share(d: dict) -> str:
    return f"{d['agree']} of {d['of']}"


def measured() -> list[dict]:
    """Results that the reports quote, computed here from the records so that the row cannot go out of date."""
    msgs, files = read_jsonl(DATA / "Messages.jsonl"), read_json(CONTROL / "SOURCE_MANIFEST.json")["files"]
    trades, charts = both("Trades"), both("Chart_Records")
    first = read_jsonl(DATA / "Trades.jsonl")
    s = read_json(VALIDATION / "Blind_Test" / "Scores.json")
    later = read_json(VALIDATION / "Blind_Test" / "Found_Later.json")["without"]
    e1, e2, e3 = (s["readers"][k] for k in ("E1", "E2", "E3"))
    kb = Counter(r["record_type"] for r in read_jsonl(ASSISTANT / "Knowledge_Base.jsonl"))
    con = Counter(r["status"] for r in read_jsonl(ASSISTANT / "Knowledge_Base.jsonl") if r["record_type"] == "contradiction")
    freeze = read_json(VALIDATION / "Framework_Freeze.json")

    def results(rows: list[dict]) -> str:
        c = Counter((t.get("outcome") or {}).get("result") or "unknown" for t in rows if t["status"] == "taken")
        return ", ".join(f"{c.get(k, 0)} {w}" for k, w in (("win", "won"), ("loss", "lost"), ("mixed", "mixed"), ("scratch", "break-even"), ("unknown", "without a documented result")))

    def verdicts(pattern: str) -> tuple[int, Counter]:
        c = Counter(r["verdict"] for p in sorted(REPORTS.glob(pattern)) for r in read_jsonl(p))
        return sum(c.values()), c

    def audit_text(pattern: str, what: str = "claims") -> str:
        n, c = verdicts(pattern)
        return (f"{n} {what}: {c['PASS']} correct, {c['PASS_MINOR']} with a small fault, {c['PARTIAL']} partly right, {c['FAIL']} wrong. "
                "The faults were corrected.")

    support = read_jsonl(INTERMEDIATE / "Synthesis" / "P7-SUP" / "cases.jsonl")
    library = sum(len(read_jsonl(p)) for p in (INTERMEDIATE / "Visual_Library").glob("P8-LIB-*_picks.jsonl"))
    gap_charts = {r["img_id"] for p in INTERMEDIATE.glob("**/Chart_Analysis/corrections_P9-GAP.jsonl") for r in read_jsonl(p)}
    gap_records = {r["record_id"] for r in read_jsonl(REPORTS / "P9-GAP_corrections.jsonl")}
    looked = {r["claim_id"].split("/")[0] for p in REPORTS.glob("P9-ACR-V*_verdicts.jsonl") for r in read_jsonl(p)}
    images = {f["image_id"] for f in files if f.get("image_id")}
    seen = {c["img_id"] for c in charts if c.get("inspected") is True}
    rows = [
        ("Coverage", f"All {len(msgs):,} messages of the two chat logs were read.", "COVERAGE_MESSAGES.csv",
         "python run_all.py build --from-source, then validate.py --all-batches", "HIGH", ""),
        ("Coverage", f"{len(images & seen):,} of {len(images):,} different images have a record made by looking at the picture.",
         "COVERAGE_MATRIX.csv", "validate.py --all-batches", "HIGH", f"A record says what an AI model saw. 30 records in Phase 6 and the {len(looked)} pictures of the chart library had a second look."),
        ("Coverage", "One file could not be read: a voice message of 91 seconds (ATT-da12e19ae371f56d).", "00_Control/OPEN_QUESTIONS.md",
         "listen to the file", "HIGH", "What it says is unknown."),
        ("Coverage", f"The {len(files):,} files of the archive are unchanged since the work began.", "00_Control/SOURCE_REVISION.json",
         "incremental_update.py --strict; git diff --stat 474f553 HEAD -- \"Oliver Discord Achive\"", "HIGH", ""),
        ("Trades", f"Trades he took, posts up to 30 November 2025: {sum(t['status'] == 'taken' for t in first)}: {results(first)}.",
         "01_Data/Trades.jsonl", "doc_counts.py", "MEDIUM", "He reports results selectively. This is not a win rate."),
        ("Trades", f"Trades he took in the whole archive: {sum(t['status'] == 'taken' for t in trades)}: {results(trades)}.",
         "01_Data/Trades.jsonl, Trades_Holdout.jsonl", "count status and outcome.result", "MEDIUM", "He reports results selectively. This is not a win rate."),
        ("Blind test", f"Side of the trade agreed with his in {share(e1['side'])} (E1) and {share(e2['side'])} (E2) unseen cases with the framework, and in {share(e3['side'])} without it (E3).",
         "06_Validation/Blind_Test/Scores.json", "blind_score.py --check", "MEDIUM", "34 cases, mostly trades he liked; always saying long gives " + share(s["baselines"]["always long (side)"]) + "."),
        ("Blind test", f"Act now or wait agreed in {share(e1['action'])} (E1), {share(e2['action'])} (E2) and {share(e3['action'])} (E3).",
         "06_Validation/Blind_Test/Scores.json", "blind_score.py --check", "MEDIUM", "The only one of the comparisons with a two-sided p below 0.05 between E2 and E3, not corrected for the number of comparisons."),
        ("Blind test", f"Side and action both agreed in {share(e1['both'])} (E1), {share(e2['both'])} (E2) and {share(e3['both'])} (E3).",
         "06_Validation/Blind_Test/Scores.json", "blind_score.py --check", "MEDIUM", "Small sample."),
    ]
    for label, d in later.items():
        rows.append(("Blind test", f"Without the {len(d['left_out'])} cases where {label}: {d['cases']} cases, side and action E1 {d['E1']['side']['agree']} and {d['E1']['action']['agree']}, "
                     f"E2 {d['E2']['side']['agree']} and {d['E2']['action']['agree']}, E3 {d['E3']['side']['agree']} and {d['E3']['action']['agree']}.",
                     "06_Validation/Blind_Test/Found_Later.json", "blind_score.py --check", "MEDIUM", "Found by the final audit, after the test. Answers and scores were left as they are."))
    rows += [
        ("Freeze", f"The framework was frozen at commit {freeze.get('git_commit') or freeze.get('commit') or freeze.get('git_head')} before any later post was read by the researchers.",
         "06_Validation/Framework_Freeze.json", "freeze_framework.py --verify", "HIGH", "The older summaries in the archive cover the later months too. They were closed to the researchers until Phase 7."),
        ("Audit", "Phase 6 audit, " + audit_text("P6-AUD-*_verdicts.jsonl"), "06_Validation/Evidence_Audit.md", "count verdicts in P6-AUD-*_verdicts.jsonl", "MEDIUM", "The auditors are AI agents of the same model family."),
        ("Audit", "Final audit of what was written after the freeze, " + audit_text("P9-AUD-*_verdicts.jsonl"), "06_Validation/Quality_Report.md",
         "count verdicts in P9-AUD-*_verdicts.jsonl", "MEDIUM", "The auditors are AI agents of the same model family."),
        ("Support study", f"{len(support)} decisions of his at a level after a fall were compared to find when he buys, waits or sells.",
         "02_Methodology/Support_After_a_Fall.md", "08_Intermediate/Synthesis/P7-SUP/", "MEDIUM", "Made after the blind test had shown the weakness, on the same archive. Not tested on unseen cases."),
        ("Knowledge base", f"{kb['principle']} principles, {kb['setup_condition']} setup conditions, {kb['contradiction']} conflicts and {kb['term']} terms.",
         "05_AI_Assistant/Knowledge_Base.jsonl", "build_assistant.py --check", "HIGH", ""),
        ("Knowledge base", "State of the conflicts: " + ", ".join(f"{n} {k.lower()}" for k, n in con.most_common()) + ".",
         "05_AI_Assistant/Knowledge_Base.jsonl", "build_assistant.py --check", "MEDIUM", "‘Settled’ and ‘leans’ rest on posts after the freeze."),
        ("Audit", "Chart library compared with the pictures, " + audit_text("P9-ACR-V*_verdicts.jsonl", f"of {library} entries"),
         "08_Intermediate/Agent_Reports/P9-ACR-V.md, P9-ACR-V2.md", "count verdicts in P9-ACR-V*_verdicts.jsonl", "MEDIUM",
         "The four reviewers are AI agents of the same model family. The coordinator checked their material findings on the pictures."),
        ("Audit", f"The word ‘gap’ was wrong in the notes of {len(gap_charts)} charts and in {len(gap_records)} trade and evidence records. It was corrected.",
         "08_Intermediate/Agent_Reports/P9-GAP.md", "count the records in the P9-GAP correction files", "MEDIUM", "Checked by the coordinator, in part by measuring the pictures."),
    ]
    return [{"claim_id": f"VAL-{i:03d}", "claim_type": "measured result", "group": g, "claim": text, "classification": "OBSERVED", "confidence": conf,
             "confidence_reason": "counted by script from tracked records", "source_document": src, "how_to_check": how, "limitations": lim}
            for i, (g, text, src, how, conf, lim) in enumerate(rows, 1)]


def claims_register() -> list[dict]:
    lines = {m["message_id"]: m["line_start"] for m in read_jsonl(DATA / "Messages.jsonl")}
    places, verdicts = used_in(), audits()
    evidence = {e["evidence_id"]: e for e in both("Evidence") + both("Evidence_Superseded")}
    out = []
    for r in read_jsonl(ASSISTANT / "Knowledge_Base.jsonl"):
        if r["record_type"] == "term":
            continue
        support = r.get("supporting_evidence_ids") or []
        messages = list(dict.fromkeys(m for e in support for m in ([message_of(e)] if message_of(e) else []) + (evidence.get(e, {}).get("message_ids") or [])))
        after = r.get("later_evidence") or {}
        dates = r.get("date_range") or {}
        out.append({
            "claim_id": r["id"], "claim_type": r["record_type"].replace("_", " "), "group": r.get("category"),
            "claim": f"{r['title']}. {r['principle']}", "classification": JOIN.join(r.get("evidence_classification") or []),
            "confidence": r.get("confidence"), "confidence_reason": r.get("confidence_reason"),
            "status": r.get("status"), "source_document": f"{OUTPUT_DIR.name}/{r['source_document']}",
            "supporting_evidence": JOIN.join(support),
            "source_lines": JOIN.join(f"{by_channel(m)}:{lines[m]} ({m})" for m in messages if m in lines),
            "charts": JOIN.join(r.get("chart_ids") or []),
            "counterevidence": JOIN.join(r.get("counterexample_ids") or []),
            "exceptions": JOIN.join(r.get("exceptions") or []),
            "first_date": dates.get("first"), "last_date": dates.get("last"),
            "later_months_verdict": after.get("verdict"), "later_months_evidence": JOIN.join(after.get("evidence_ids") or []),
            "audits": JOIN.join(verdicts.get(r["id"], [])), "limitations": JOIN.join(r.get("limitations") or []),
            "how_to_check": "open the source lines and compare them with the claim", "affected_deliverables": JOIN.join(places.get(r["id"], []))})
    return out + measured()


def coverage() -> tuple[list[dict], list[dict]]:
    """One row per archive file and one row per message."""
    manifest = read_json(CONTROL / "SOURCE_MANIFEST.json")["files"]
    hold = read_json(VALIDATION / "Holdout_Manifest.json")
    later_msgs = {m for v in hold["holdout_message_ids"].values() for m in v}
    later_images = set(hold["holdout_image_ids"])
    charts = {c["img_id"]: c for c in both("Chart_Records")}
    documents = {d["attachment_id"]: d for d in both("Documents")}
    msgs = read_jsonl(DATA / "Messages.jsonl")
    batch_of, owner = {}, {}
    for f in sorted(glob.glob(str(BATCH_DIR / "*.json"))):
        b = read_json(Path(f))
        for i in b.get("images") or []:
            batch_of[i["img_id"]] = b["batch_id"]
        for m in b.get("message_ids") or [] if b["kind"] == "text" else []:
            owner[m] = b["batch_id"]
    cites, by_image, by_document = defaultdict(lambda: defaultdict(set)), defaultdict(set), defaultdict(set)
    for kind, key, name in (("evidence", "evidence_id", "Evidence"), ("evidence", "evidence_id", "Evidence_Superseded"), ("trades", "trade_id", "Trades")):
        for r in both(name):
            for m in r.get("message_ids") or []:
                cites[m][kind].add(r[key])
            for i in r.get("chart_ids") or []:
                by_image[i].add(r[key])
            if r.get("source_document"):
                by_document[r["source_document"]].add(r[key])
    for q in both("QA_Pairs"):
        for m in (q.get("question_message_ids") or []) + (q.get("answer_message_ids") or []):
            cites[m]["qa"].add(q["qa_id"])
    second = defaultdict(list)
    for i in read_json(VALIDATION / "Audit_Sample.json")["CHARTS"]["images"]:
        second[i].append("second look in Phase 6")
    for i in sorted({r["claim_id"].split("/")[0] for p in REPORTS.glob("P9-ACR-V*_verdicts.jsonl") for r in read_jsonl(p)}):
        second[i].append("second look in the final check of the library")
    posting = {a: m["message_id"] for m in msgs for a in (x["attachment_id"] if isinstance(x, dict) else x for x in m.get("attachments") or [])}
    n = Counter(m["channel_code"] for m in msgs)
    rows = []
    for f in manifest:
        image, att = f.get("image_id"), f.get("attachment_id")
        row = {"source_id": f["source_id"], "path": f["path"], "sha256": f["sha256"], "role": f["role"], "content_type": f["content_type"],
               "size_bytes": f["size_bytes"], "message": posting.get(att), "image_id": image, "duplicate_of": f.get("duplicate_of")}
        if image:
            c = charts[image]
            row |= {"period": "from December 2025" if image in later_images else "to November 2025", "batch": batch_of.get(image),
                    "processing_status": "read as a picture" if not f.get("duplicate_of") else "same content as another file, read once",
                    "visual_status": f"inspected ({c['inspection_method']})" if c.get("inspected") else "not inspected",
                    "derived_records": JOIN.join([f"chart record {image} ({c.get('category')})"] + sorted(by_image[image])),
                    "verification": JOIN.join(["record passes validate.py"] + second[image])}
        elif f["role"] == "attachment":
            d = documents[att]
            pages = f", {len(d['pages_viewed'])} of {d['pages']} pages viewed" if d.get("pages") else ""
            row |= {"period": "to November 2025", "batch": d.get("batch_id"),
                    "processing_status": f"read ({d.get('doc_type')}{pages})" if d.get("inspected") else "NOT READ: no speech recognition available (OQ-002)",
                    "visual_status": "not a picture", "derived_records": JOIN.join(sorted(by_document[f["path"]])), "verification": "record passes validate.py"}
        elif f["role"] == "discord_log":
            code = next(k for k, p in CHANNELS.items() if rel(p) == f["path"])
            row |= {"period": "both", "batch": "all text batches of this channel", "processing_status": f"all {n[code]:,} messages read",
                    "visual_status": "not a picture", "derived_records": "see COVERAGE_MESSAGES.csv", "verification": "every message belongs to one finished batch"}
        else:
            row |= {"period": "both", "batch": None, "processing_status": "not used as evidence; compared with the finished method in Phase 7"
                    if f["role"] != "processing_script" else "not run; read to learn how the summaries were made",
                    "visual_status": "not a picture", "derived_records": "06_Validation/Existing_Rulebook_Comparison.md" if f["role"] == "existing_rulebook" else None,
                    "verification": "origin checked (DECISIONS.md, D-008)"}
        rows.append(row)
    messages = []
    for m in msgs:
        c = cites[m["message_id"]]
        text = bool((m.get("text") or "").strip())
        messages.append({
            "message_id": m["message_id"], "source_file": m["source_path"], "line_start": m["line_start"], "line_end": m["line_end"],
            "posted_hkt": m["posted_hkt"], "author": m["author"], "period": "from December 2025" if m["message_id"] in later_msgs else "to November 2025",
            "batch": owner.get(m["message_id"]), "images": JOIN.join(m.get("image_ids") or []), "evidence": JOIN.join(sorted(c["evidence"])),
            "questions_and_answers": JOIN.join(sorted(c["qa"])), "trades": JOIN.join(sorted(c["trades"])),
            "status": "cited" if any(c.values()) else ("read, picture only" if m.get("image_ids") and not text else "read, nothing to record")})
    return rows, messages


CLAIM_COLUMNS = ["claim_id", "claim_type", "group", "claim", "classification", "confidence", "confidence_reason", "status", "source_document",
                 "supporting_evidence", "source_lines", "charts", "counterevidence", "exceptions", "first_date", "last_date", "later_months_verdict",
                 "later_months_evidence", "audits", "limitations", "how_to_check", "affected_deliverables"]


def to_csv(rows: list[dict], columns: list[str] | None = None) -> str:
    buffer = io.StringIO()
    w = csv.DictWriter(buffer, columns or list(rows[0]), lineterminator="\n", restval="")
    w.writeheader()
    w.writerows({k: "" if v is None else v for k, v in r.items()} for r in rows)
    return buffer.getvalue()


def main() -> int:
    files, messages = coverage()
    built = {"CLAIMS_REGISTER.csv": to_csv(claims_register(), CLAIM_COLUMNS), "COVERAGE_MATRIX.csv": to_csv(files), "COVERAGE_MESSAGES.csv": to_csv(messages)}
    unread = [r["batch"] for r in messages if not r["batch"]]
    if unread:
        print(f"{len(unread)} messages belong to no text batch")
    bad = bool(unread)
    for name, text in built.items():
        path = OUT / name
        if "--check" in sys.argv:
            same = path.exists() and path.read_text(encoding="utf-8") == text
            bad |= not same
            print(f"{'ok' if same else 'DIFFERS'}  {name}: {text.count(chr(10)) - 1:,} lines")
        else:
            OUT.mkdir(exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
            print(f"wrote {name}: {len(text.encode()):,} bytes")
    print(Counter(r["status"] for r in messages))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
