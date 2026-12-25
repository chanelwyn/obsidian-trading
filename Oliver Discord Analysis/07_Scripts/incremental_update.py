#!/usr/bin/env python3
"""Report what a newer archive export changes, what depends on it and what to do next. Changes nothing.

  python incremental_update.py                      # compare Oliver Discord Achive/ with the recorded state
  python incremental_update.py --archive DIR        # compare another copy of the archive folder
  python incremental_update.py --json FILE          # also write the full report (ID maps, every dependant)
  python incremental_update.py --strict             # exit code 1 if anything changed

The recorded state is 00_Control/SOURCE_MANIFEST.json and 01_Data/Messages.jsonl. Run this BEFORE
build_manifest.py and parse_messages.py: both overwrite that state. Message text and student names are never
printed. The build graph and the next steps come from 00_Control/DEPENDENCIES.json. Standard library only.
Exit code 2 when the comparison cannot be made.
"""
from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_manifest  # noqa: E402
import parse_messages  # noqa: E402
from build_sessions import GAP_HOURS, parse_header  # noqa: E402
from common import (  # noqa: E402
    CHANNELS, CONTROL, DATA, EXCLUDE_DIRS, EXCLUDE_FILES, OUTPUT_DIR, SCRIPTS_DIR, SOURCE_DIR,
    SOURCE_DIRNAME, VALIDATION, attachment_id, image_id, read_json, read_jsonl, sha256_file,
)
from extract_principles import blocks as kr_blocks, sources as kr_sources  # noqa: E402

TOKEN_RX = re.compile(
    r"EV-[RS]-\d{8}-\d{3}-[a-z]{1,2}|QA-[RS]-\d{8}-\d{3}|TRD-\d{8}-[A-Z0-9.]+-\d\d|IMG-[0-9a-f]{12}|"
    r"ATT-[0-9a-f]{16}|(?<![A-Za-z0-9-])[RS]-\d{8}-\d{3}(?!\d)")
MENTION_RX = re.compile(r"@[A-Za-z0-9_.\-]+")
ID_KEYS = ("evidence_id", "trade_id", "qa_id", "escalation_id", "cc_id", "pair", "id", "img_id", "block_id",
           "session_id", "attachment_id", "batch_id", "setup_id", "case")
SKIP_DATA = {"Messages.jsonl", "Attachments.csv", "Authors.json", "Merge_Log.json"}
SHOW = 6  # IDs shown per line of the printed report


# ------------------------------------------------------------------ files

def scan_archive(root: Path) -> dict:
    """Every file of the archive copy, keyed by the path it would have in the repository."""
    out = {}
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames[:] = sorted(d for d in dirnames if d not in EXCLUDE_DIRS)
        for fn in sorted(filenames):
            if fn in EXCLUDE_FILES:
                continue
            p = Path(dirpath) / fn
            key = f"{SOURCE_DIRNAME}/{p.relative_to(root).as_posix()}"
            mime = build_manifest.sniff(p)
            entry = {"path": key, "sha256": sha256_file(p), "content_type": mime}
            if mime.startswith("image/"):
                entry["image_id"] = image_id(entry["sha256"])
            out[key] = entry
    return out


def compare_files(old: dict, new: dict) -> dict:
    """Split the two inventories into new, modified, renamed, deleted and unchanged."""
    gone = sorted(set(old) - set(new))
    fresh = sorted(set(new) - set(old))
    by_hash = defaultdict(list)
    for p in gone:
        by_hash[old[p]["sha256"]].append(p)
    renamed, added = [], []
    for p in fresh:
        same = by_hash.get(new[p]["sha256"])
        if same:
            renamed.append({"from": same.pop(0), "to": p})
        else:
            added.append(p)
    moved = {r["from"] for r in renamed}
    both = set(old) & set(new)
    return {
        "new": added,
        "modified": sorted(p for p in both if old[p]["sha256"] != new[p]["sha256"]),
        "renamed": renamed,
        "deleted": [p for p in gone if p not in moved],
        "unchanged": sum(1 for p in both if old[p]["sha256"] == new[p]["sha256"]),
    }


# ------------------------------------------------------------------ messages

def parse_archive(root: Path, inventory: dict) -> list[dict]:
    """Parse both logs of the archive copy with the project's own parser."""
    # the parser names its source relative to the repository; a copy elsewhere must be named the same way
    parse_messages.rel = lambda p: f"{SOURCE_DIRNAME}/{Path(p).name}"
    pseudonyms, first_seen, out = {}, [], []
    for code in ("S", "R"):
        log = root / CHANNELS[code].name
        if not log.is_file():
            raise ValueError(f"log missing: {log.name}")
        msgs, _ = parse_messages.parse_channel(code, log, inventory, pseudonyms, first_seen)
        out += msgs
    return out


def plain(text: str) -> str:
    """Text with @mentions blanked, so that masked and unmasked versions compare equal."""
    return MENTION_RX.sub("@", text)


def key_of(m: dict) -> tuple:
    return m["posted_hkt"], m["author_role"], plain(m["text"]), tuple(m["attachments"])


def pair_replaced(old: list, new: list) -> list[tuple]:
    """Within a replaced stretch, pair edited messages: same minute and role, closest text first."""
    scored = []
    for i, a in enumerate(old):
        for j, b in enumerate(new):
            if (a["posted_hkt"], a["author_role"]) == (b["posted_hkt"], b["author_role"]):
                ratio = difflib.SequenceMatcher(None, plain(a["text"]), plain(b["text"]), autojunk=False).ratio()
                if ratio >= 0.4 or set(a["attachments"]) & set(b["attachments"]):
                    scored.append((-ratio, abs(i - j), i, j))
    used_i, used_j, out = set(), set(), []
    for _, _, i, j in sorted(scored):
        if i not in used_i and j not in used_j:
            used_i.add(i)
            used_j.add(j)
            out.append((old[i], new[j]))
    return out


def align_day(old: list, new: list) -> tuple[list, list, list]:
    """Return (pairs, removed, added) for one channel and posting day."""
    sm = difflib.SequenceMatcher(None, [key_of(m) for m in old], [key_of(m) for m in new], autojunk=False)
    pairs, removed, added = [], [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            pairs += list(zip(old[i1:i2], new[j1:j2]))
            continue
        found = pair_replaced(old[i1:i2], new[j1:j2])
        pairs += found
        paired_old = {a["message_id"] for a, _ in found}
        paired_new = {b["message_id"] for _, b in found}
        removed += [m for m in old[i1:i2] if m["message_id"] not in paired_old]
        added += [m for m in new[j1:j2] if m["message_id"] not in paired_new]
    return pairs, removed, added


def compare_messages(old: list, new: list) -> dict:
    """Added, edited, removed and shifted messages, and pseudonym changes."""
    days = defaultdict(lambda: ([], []))
    for side, msgs in enumerate((old, new)):
        for m in msgs:
            days[m["message_id"][:10]][side].append(m)
    out = {"added": [], "removed": [], "edited": [], "cosmetic": [], "id_map": {}, "lines_moved": [],
           "pseudonyms": {}, "pairs": []}
    removed_msgs, added_msgs = [], []
    for day in sorted(days):
        pairs, removed, added = align_day(*days[day])
        removed_msgs += removed
        added_msgs += added
        for a, b in pairs:
            out["pairs"].append((a, b))
            old_id, new_id = a["message_id"], b["message_id"]
            if old_id != new_id:
                out["id_map"][old_id] = new_id
            what = []
            if plain(a["text"]) != plain(b["text"]):
                what.append("text")
            if a["attachments"] != b["attachments"]:
                what.append("attachments")
            elif a["image_ids"] != b["image_ids"]:
                what.append("image")
            if what:
                out["edited"].append({"message_id": old_id, "new_id": new_id, "what": what})
            elif a["content_sha1"] != b["content_sha1"]:
                out["cosmetic"].append(old_id)
            if (a["line_start"], a["line_end"]) != (b["line_start"], b["line_end"]):
                out["lines_moved"].append(old_id)
            if a["author"] != b["author"]:
                out["pseudonyms"][a["author"]] = b["author"]
    out["removed"] = [m["message_id"] for m in removed_msgs]
    out["added"] = added_msgs
    lost = Counter(m["content_sha1"] for m in removed_msgs)
    out["same_text_other_time"] = sum((Counter(m["content_sha1"] for m in added_msgs) & lost).values())
    return out


def describe_added(diff: dict, old: list) -> dict:
    """Where the added messages go: dates, months, split, batches and new authors."""
    hold_from = read_json(VALIDATION / "Holdout_Manifest.json")["holdout_start_et_date"]
    added_ids = {m["message_id"] for m in diff["added"]}
    dates, header, prev = {}, None, None
    new_review = sorted([b for _, b in diff["pairs"] if b["channel_code"] == "R"]
                        + [m for m in diff["added"] if m["channel_code"] == "R"],
                        key=lambda m: (m["posted_hkt"], m["message_id"]))
    for m in new_review:  # estimate of the review block's trading date (preambles and overrides not applied)
        t = datetime.fromisoformat(m["posted_hkt"])
        found = parse_header(m["text"], t.date()) if m["author_role"] == "oliver" else None
        if found:
            header = found[0].isoformat()
        elif prev is None or (t - prev).total_seconds() > GAP_HOURS * 3600:
            header = None
        prev = t
        dates[m["message_id"]] = header or m["et_date"]
    batches = [read_json(p) for p in sorted((CONTROL / "batches").glob("*.json"))]
    groups = defaultdict(list)
    for m in diff["added"]:
        day = dates.get(m["message_id"], m["et_date"]) if m["channel_code"] == "R" else m["et_date"]
        split = "holdout" if day >= hold_from else "training"
        groups[(m["channel_code"], day[:7], split)].append((day, m["message_id"]))
    months = []
    for (code, month, split), rows in sorted(groups.items()):
        have = [b["batch_id"] for b in batches
                if b["kind"] == "text" and (b["channel"], b.get("month"), b["split"]) == (code, month, split)]
        months.append({"channel": code, "month": month, "split": split, "messages": len(rows),
                       "trading_dates": sorted({d for d, _ in rows}), "first": rows[0][1],
                       "existing_text_batches": have})
    known = {a["author"] for a in old} | set(diff["pseudonyms"].values())
    for a, b in diff["pairs"]:
        known.add(b["author"])
    authors = {}
    for m in diff["added"]:
        if m["author"] not in known:
            authors.setdefault(m["author"], m["message_id"])
    return {"ids": sorted(added_ids), "months": months, "new_authors": authors}


# ------------------------------------------------------------------ dependants

def category(path: str) -> str | None:
    """Kind of record a research file holds; None for files that are not scanned."""
    parts, name = path.split("/"), path.rsplit("/", 1)[-1]
    top = parts[0]
    if "_cache" in parts or name in SKIP_DATA or not name.endswith((".md", ".json", ".jsonl", ".py")):
        return None
    if top == "01_Data":
        for prefix, label in (("Evidence", "evidence"), ("Trade", "trades"), ("Chart_Records", "chart records"),
                              ("QA_Pairs", "Q&A"), ("Session", "sessions"), ("Review_Blocks", "review blocks"),
                              ("Blocks", "review blocks")):
            if name.startswith(prefix):
                return label
        return "other data"
    if top == "00_Control":
        if "batches" in parts:
            return "review batches"
        return "hand overrides" if name.endswith("_overrides.json") else None
    if "Comparative_Cases" in parts or name == "comparative_cases.jsonl":
        return "compared pairs"
    if top == "02_Methodology":
        return "setup pages" if "Setups" in parts else "other documents"
    if top == "05_AI_Assistant":
        return "assistant records" if name.endswith((".json", ".jsonl")) else "other documents"
    if "Drills" in parts or "Visual_Library" in parts or "Replay_Exercises" in parts or "Answer_Keys" in parts \
            or "Blind_Test" in parts:
        return "drills and replays"
    if top == "08_Intermediate":
        if "Monthly_Analysis" in parts or "Chart_Analysis" in parts or name.endswith("_corrections.jsonl"):
            return "agent outputs (source of 01_Data)"
        return None
    if top in ("07_Scripts",):
        return None
    return "other documents"


def records(path: Path, rel_path: str):
    """(label, text) for each record of a file: JSON Lines rows, otherwise the whole file."""
    text = path.read_text(encoding="utf-8")
    if path.suffix != ".jsonl":
        yield rel_path, text
        return
    for n, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        row = json.loads(line)
        label = next((str(row[k]) for k in ID_KEYS if row.get(k)), f"{rel_path}:{n}")
        yield label, line


def load_corpus() -> list[tuple]:
    """Every record that may cite the archive: (category, label, text)."""
    out = []
    for p in sorted(OUTPUT_DIR.rglob("*")):
        if not p.is_file():
            continue
        rel_path = p.relative_to(OUTPUT_DIR).as_posix()
        cat = category(rel_path)
        if cat:
            out += [(cat, label, text) for label, text in records(p, rel_path)]
    return out


def method_blocks() -> list[tuple]:
    """KR and CON blocks of the methodology and visual library documents."""
    return [(f"{b['kind']} blocks", b["id"], b["title"] + "\n" + "\n".join(b["lines"]))
            for p in kr_sources() for b in kr_blocks(p)]


def anchor(token: str) -> str | None:
    """Message ID that a token is, or is built from."""
    if token.startswith("EV-"):
        return token[3:].rsplit("-", 1)[0]
    if token.startswith("QA-"):
        return token[3:]
    return token if token[1] == "-" else None


def find_dependants(corpus: list, messages: set, others: set, paths: list) -> tuple[dict, list]:
    """Records that cite an affected message or image, directly or through evidence, trades or Q&A."""
    def hit(token):
        return token in others or anchor(token) in messages

    derived = set()
    for cats in (("evidence", "Q&A"), ("trades",)):
        for cat, label, text in corpus:
            if cat in cats and label.startswith(("EV-", "QA-", "TRD-")):
                if any(hit(t) or t in derived for t in TOKEN_RX.findall(text)):
                    derived.add(label)
    needles = []
    for p in paths:
        name = p.rsplit("/", 1)[-1]
        needles += [name, quote(name)]
    found = defaultdict(set)
    for cat, label, text in corpus:
        tokens = set(TOKEN_RX.findall(text))
        if label in derived or any(hit(t) or t in derived for t in tokens) or any(n in text for n in needles):
            found[cat].add(label)
    return {c: sorted(v) for c, v in sorted(found.items())}, sorted(derived)


def risk_by_day(corpus: list, at_risk: list, diff: dict) -> list[dict]:
    """Days on which an existing ID now means another message or none, with the references to them."""
    refs = Counter()
    for _, _, text in corpus:
        for t in TOKEN_RX.findall(text):
            mid = anchor(t) if not t.startswith(("IMG-", "ATT-", "TRD-")) else None
            if mid:
                refs[mid] += 1
    days = defaultdict(list)
    for mid in at_risk:
        days[mid[:10]].append(mid)
    out = []
    for day, ids in sorted(days.items()):
        out.append({"day": day, "ids": len(ids), "first": min(ids), "references": sum(refs[i] for i in ids),
                    "shifted": sum(i in diff["id_map"] for i in ids),
                    "removed": sum(i in diff["removed"] for i in ids)})
    return out


# ------------------------------------------------------------------ report

def next_steps(triggers: set) -> list[dict]:
    """Steps of DEPENDENCIES.json that the detected changes call for, in order."""
    plan = read_json(CONTROL / "DEPENDENCIES.json")["steps"]
    out = []
    for s in plan:
        if not triggers & set(s["when"]):
            continue
        step = dict(s)
        if s.get("script") and not (SCRIPTS_DIR / s["script"]).exists():
            step["missing"] = True
        out.append(step)
    return out


def analyse(root: Path) -> dict:
    manifest = read_json(CONTROL / "SOURCE_MANIFEST.json")
    old_files = {f["path"]: f for f in manifest["files"]}
    new_files = scan_archive(root)
    files = compare_files(old_files, new_files)
    old_msgs = read_jsonl(DATA / "Messages.jsonl")
    warnings = []
    for path, sha in sorted({(m["source_path"], m["source_sha256"]) for m in old_msgs}):
        if old_files.get(path, {}).get("sha256") != sha:
            warnings.append(f"Messages.jsonl and the manifest disagree on {path.rsplit('/', 1)[-1]}: "
                            "one of them was rebuilt already. Restore both from git before trusting this report.")
    diff = compare_messages(old_msgs, parse_archive(root, new_files))
    if diff["same_text_other_time"] >= 10:
        warnings.append(f"{diff['same_text_other_time']} messages have the same text at another time. "
                        "Check the export's time zone (HKT expected, DECISIONS.md D-003) before anything else.")

    old_img = {f["image_id"] for f in old_files.values() if f.get("image_id")}
    new_img = {f["image_id"] for f in new_files.values() if f.get("image_id")}
    gone_img, fresh_img = old_img - new_img, new_img - old_img
    old_att = {attachment_id(p.rsplit("/", 1)[-1]) for p in files["deleted"] + files["modified"]} - {None}
    stale_paths = [r["from"] for r in files["renamed"]]

    edited = {e["message_id"] for e in diff["edited"]}
    at_risk = sorted(set(diff["id_map"]) | set(diff["removed"]))
    affected = edited | set(at_risk)
    corpus = load_corpus() + method_blocks()
    dependants, derived = find_dependants(corpus, affected, gone_img | old_att, stale_paths)

    new_msg_images = defaultdict(list)
    for m in diff["added"] + [b for _, b in diff["pairs"]]:
        for iid in m["image_ids"]:
            if iid in fresh_img:
                new_msg_images[iid].append(m["message_id"])
    new_docs = [p for p in files["new"] + files["modified"]
                if "_Files/" in p and not new_files[p]["content_type"].startswith("image/")]
    logs = {f"{SOURCE_DIRNAME}/{p.name}" for p in CHANNELS.values()}
    broken = sum(len(b["image_ids"]) < len(a["image_ids"]) for a, b in diff["pairs"])

    changed = bool(files["new"] or files["modified"] or files["renamed"] or files["deleted"]
                   or diff["added"] or diff["removed"] or diff["edited"] or diff["id_map"])
    added = describe_added(diff, old_msgs)
    triggers = {name for name, on in {
        "any": changed, "messages": diff["added"] or affected, "added": diff["added"], "shifted": diff["id_map"],
        "removed": diff["removed"], "edited": edited, "lines": diff["lines_moved"], "pseudonyms": diff["pseudonyms"],
        "new_authors": added["new_authors"], "images_new": fresh_img, "images_gone": gone_img,
        "renamed": stale_paths, "documents": new_docs, "dependants": dependants,
        "method": {"KR blocks", "CON blocks", "setup pages", "compared pairs", "other documents"} & set(dependants),
        "drills": "drills and replays" in dependants,
        "other_files": set(files["new"] + files["modified"] + files["deleted"]) - logs,
    }.items() if on}
    return {
        "changed": changed, "warnings": warnings, "files": files,
        "messages": {
            "added": added, "removed": diff["removed"], "edited": diff["edited"], "id_map": diff["id_map"],
            "reaction_or_layout_only": diff["cosmetic"], "line_numbers_moved": diff["lines_moved"],
            "pseudonym_changes": diff["pseudonyms"], "days_at_risk": risk_by_day(corpus, at_risk, diff),
        },
        "images": {"new": {i: new_msg_images.get(i, []) for i in sorted(fresh_img)}, "gone": sorted(gone_img),
                   "attachments_with_no_file": broken},
        "documents_new_or_changed": new_docs,
        "dependants": dependants, "derived_ids_affected": derived,
        "next_steps": next_steps(triggers) if changed else [],
    }


def some(items: list) -> str:
    items = [str(i) for i in items]
    return ", ".join(items[:SHOW]) + (f" (+{len(items) - SHOW} more)" if len(items) > SHOW else "")


def print_risk(msg: dict) -> None:
    days = msg["days_at_risk"]
    if not days:
        return
    total = sum(d["references"] for d in days)
    print(f"\n!!! MESSAGE IDS NO LONGER MEAN WHAT THEY MEANT: {len(days)} day(s), "
          f"{sum(d['ids'] for d in days)} ID(s), {total} reference(s) at risk")
    print("!!! Do not run parse_messages.py until these references have been remapped (--json gives id_map).")
    for d in days:
        print(f"!!!   {d['day']}: from {d['first']}, shifted {d['shifted']}, removed {d['removed']}, "
              f"references {d['references']}")


def print_report(r: dict) -> None:
    for w in r["warnings"]:
        print("WARNING:", w)
    if not r["changed"]:
        print(f"No change. {r['files']['unchanged']} files unchanged; messages match 01_Data/Messages.jsonl.")
        return
    msg, files, img = r["messages"], r["files"], r["images"]
    print_risk(msg)
    print("\nFiles:", ", ".join(f"{k} {len(files[k])}" for k in ("new", "modified", "renamed", "deleted")),
          f"unchanged {files['unchanged']}")
    for k in ("new", "modified", "renamed", "deleted"):
        rows = [f"{x['from']} -> {x['to']}" if k == "renamed" else x for x in files[k]]
        for x in rows[:SHOW]:
            print(f"  {k}: {x}")
        if len(rows) > SHOW:
            print(f"  {k}: ... {len(rows) - SHOW} more")

    added = msg["added"]
    print(f"\nMessages: added {len(added['ids'])}, text/attachment changed {len(msg['edited'])}, "
          f"removed {len(msg['removed'])}, ID shifted {len(msg['id_map'])}")
    print(f"  reactions or layout only: {len(msg['reaction_or_layout_only'])}; "
          f"line numbers moved: {len(msg['line_numbers_moved'])} (stored line_range values go stale)")
    if added["ids"]:
        print("  added (new-export IDs):", some(added["ids"]))
    if msg["edited"]:
        print("  changed:", some([f"{e['message_id']} [{'+'.join(e['what'])}]" for e in msg["edited"]]))
    if msg["removed"]:
        print("  removed:", some(msg["removed"]))
    for m in added["months"]:
        batch = (f"batches exist ({some(m['existing_text_batches'])}): reset the changed one"
                 if m["existing_text_batches"] else "needs a new batch")
        print(f"  {m['channel']} {m['month']} {m['split']}: {m['messages']} message(s), trading date(s) "
              f"{some(m['trading_dates'])}; {batch}")
    if added["new_authors"]:
        print(f"  new authors without a pseudonym: {len(added['new_authors'])}, first at "
              f"{some(sorted(added['new_authors'].values()))}")
    if msg["pseudonym_changes"]:
        print(f"  !!! {len(msg['pseudonym_changes'])} pseudonym(s) would be renumbered (STU-### follows first "
              "appearance); see pseudonym_changes in --json")

    if img["new"] or img["gone"] or img["attachments_with_no_file"]:
        unlinked = sum(1 for v in img["new"].values() if not v)
        print(f"\nImages: new {len(img['new'])} ({unlinked} not linked from any message), "
              f"no longer in the archive {len(img['gone'])}, messages that lost an image "
              f"{img['attachments_with_no_file']}")
        for k, v in list(img["new"].items())[:SHOW]:
            print(f"  new: {k} <- {some(v) or 'no message'}")
        if img["gone"]:
            print("  gone:", some(img["gone"]))
    if r["documents_new_or_changed"]:
        print(f"Documents or media new or changed: {len(r['documents_new_or_changed'])}")

    print("\nDepends on the changed, shifted or deleted items:")
    for cat, ids in r["dependants"].items():
        print(f"  {cat}: {len(ids)}: {some(ids)}")
    if not r["dependants"]:
        print("  nothing")

    print("\nNext steps:")
    for n, s in enumerate(r["next_steps"], 1):
        do = s.get("command") or f"[{s['role']}] {s['task']}"
        mark = " (planned script, not written yet)" if s.get("missing") else ""
        note = f"  # {s['note']}" if s.get("note") else ""
        print(f"  {n}. {do}{mark}{note}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--archive", type=Path, default=SOURCE_DIR, help="archive folder to compare")
    ap.add_argument("--json", type=Path, help="write the full report here")
    ap.add_argument("--strict", action="store_true", help="exit code 1 if anything changed")
    a = ap.parse_args()
    if not a.archive.is_dir():
        print(f"not a folder: {a.archive}", file=sys.stderr)
        return 2
    if a.json and any(a.json.resolve().is_relative_to(d.resolve()) for d in (SOURCE_DIR, a.archive)):
        print("--json must not point into an archive folder", file=sys.stderr)
        return 2
    try:
        report = analyse(a.archive.resolve())
    except ValueError as e:
        print(f"cannot compare: {e}", file=sys.stderr)
        return 2
    print_report(report)
    if a.json:
        a.json.parent.mkdir(parents=True, exist_ok=True)
        a.json.write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"\nfull report: {a.json}")
    return 1 if a.strict and report["changed"] else 0


if __name__ == "__main__":
    sys.exit(main())
