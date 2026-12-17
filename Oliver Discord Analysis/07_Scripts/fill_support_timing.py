#!/usr/bin/env python3
"""Fill placeholder "Support timing" lines in methodology documents from each block's Evidence line.

Usage: python3 fill_support_timing.py <file.md> [...]
Only lines of the form `- **Support timing:** {{...}}` are replaced; lines an agent wrote are left alone.
Counts use the temporal class of the evidence records cited on the block's `- **Evidence:**` line:
contemporaneous = PRE_DECISION or DURING_EXECUTION; retrospective = RETROSPECTIVE or POST_OUTCOME.
The period uses trading dates (posting date when a record has none). "Posted live" counts cited records with a
message posted in the premarket or regular session (US Eastern) of the trading day itself.
"""
import json
import re
import sys
from pathlib import Path

from common import DATA

EV_RX = re.compile(r"\bEV-[RS]-\d{8}-\d{3}-[a-z]{1,2}\b")
PLACEHOLDER = re.compile(r"^- \*\*Support timing:\*\*\s*\{\{[^}]*\}\}\s*$")
NOTE = ("> Support timing lines in this document were computed by `07_Scripts/fill_support_timing.py` from each "
        "block's Evidence line (contemporaneous = PRE_DECISION or DURING_EXECUTION; retrospective = RETROSPECTIVE "
        "or POST_OUTCOME; posted live = posted in the premarket or regular session of the trading day; the period "
        "uses trading dates).")


def main():
    ev = {}
    with (DATA / "Evidence.jsonl").open(encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                r = json.loads(line)
                ev[r["evidence_id"]] = r
    live_msgs = set()
    with (DATA / "Messages.jsonl").open(encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                m = json.loads(line)
                if m.get("et_phase") in ("PRE", "RTH"):
                    live_msgs.add((m["message_id"], (m.get("posted_et") or "")[:10]))
    for name in sys.argv[1:]:
        path = Path(name)
        lines = path.read_text(encoding="utf-8").split("\n")
        filled, missing = 0, set()
        block_start = 0
        for i, line in enumerate(lines):
            if re.match(r"^#{2,4} ", line):
                block_start = i
            if not PLACEHOLDER.match(line):
                continue
            ids = []
            for j in range(block_start, i):
                if lines[j].startswith("- **Evidence:**"):
                    ids = EV_RX.findall(lines[j].split("· **Charts", 1)[0])
            recs = [ev[x] for x in dict.fromkeys(ids) if x in ev]
            missing.update(x for x in ids if x not in ev)
            cont = sum(r.get("temporal_class") in ("PRE_DECISION", "DURING_EXECUTION") for r in recs)
            retro = sum(r.get("temporal_class") in ("RETROSPECTIVE", "POST_OUTCOME") for r in recs)
            other = len(recs) - cont - retro
            live = sum(any((mid, r.get("trading_date")) in live_msgs for mid in r.get("message_ids") or [])
                       for r in recs)
            dates = sorted(d for d in ((r.get("trading_date") or (r.get("posted_hkt") or "")[:10]) for r in recs) if d)
            text = f"- **Support timing:** contemporaneous {cont}, retrospective {retro}"
            if other:
                text += f", unclassified {other}"
            text += f"; posted live {live}"
            text += f" · **Period:** {dates[0]} to {dates[-1]}" if dates else " · **Period:** UNKNOWN"
            lines[i] = text
            filled += 1
        if filled and NOTE not in lines:
            for k, line in enumerate(lines):
                if line.strip() == "## Principles":
                    lines[k + 1:k + 1] = ["", NOTE]
                    break
        path.write_text("\n".join(lines), encoding="utf-8")
        print(f"{path.name}: {filled} lines filled" + (f"; unknown EV IDs {sorted(missing)}" if missing else ""))


if __name__ == "__main__":
    main()
