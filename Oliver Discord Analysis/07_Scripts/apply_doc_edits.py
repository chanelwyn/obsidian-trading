#!/usr/bin/env python3
"""Apply reviewed text edits from audit reports to the methodology documents.

Usage: python3 apply_doc_edits.py FILE_doc_edits.jsonl [...] [--skip TASK:INDEX ...] [--dry-run]

Each edit row is {"doc", "claim_id", "old", "new", "reason", "material"}; the final audit wrote "file" and "id" instead of
"doc" and "claim_id". Rows about data records (a file that is not Markdown) are counted and left to other scripts. An edit is
applied only when `old` occurs exactly once in the current document; anything else is reported and left alone. Every applied edit is appended to
08_Intermediate/Agent_Reports/doc_edits_applied.jsonl, so the history of a document can be traced to the audit row
that changed it. Rows already in that log are not applied again.
"""
import argparse
import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from common import INTERMEDIATE, OUTPUT_DIR

LOG = INTERMEDIATE / "Agent_Reports" / "doc_edits_applied.jsonl"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--skip", action="append", default=[], help="TASK:INDEX of a row to leave out, e.g. P6-AUD-A:12")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    done = set()
    if LOG.exists():
        done = {json.loads(x)["edit_id"] for x in LOG.read_text(encoding="utf-8").splitlines() if x.strip()}
    texts, log, bad, stats = {}, [], [], Counter()
    for name in a.files:
        path = Path(name)
        task = path.name.replace("_doc_edits.jsonl", "").replace("_edits.jsonl", "")
        for i, row in enumerate(json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()):
            edit_id = f"{task}:{i}"
            if edit_id in done:
                stats["already applied"] += 1
                continue
            if edit_id in a.skip:
                stats["skipped"] += 1
                continue
            row = {"doc": row.get("file"), "claim_id": row.get("id"), **row}
            if not row["doc"].endswith(".md"):
                stats["data rows, not a document"] += 1
                continue
            doc = OUTPUT_DIR / row["doc"]
            text = texts.get(doc) or doc.read_text(encoding="utf-8")
            n = text.count(row["old"])
            if n != 1 or row["old"] == row["new"]:
                bad.append((edit_id, row["doc"], n, row["old"][:80]))
                continue
            texts[doc] = text.replace(row["old"], row["new"])
            stats["applied"] += 1
            log.append({"edit_id": edit_id, "doc": row["doc"], "claim_id": row.get("claim_id"),
                        "material": bool(row.get("material")), "reason": row.get("reason"),
                        "applied_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")})
    for b in bad:
        print("NOT APPLIED", b)
    print(dict(stats), "documents changed:", len(texts), "| dry run" if a.dry_run else "")
    if a.dry_run:
        return 0
    for doc, text in texts.items():
        doc.write_text(text, encoding="utf-8", newline="\n")
    with LOG.open("a", encoding="utf-8", newline="\n") as fh:
        for r in log:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
