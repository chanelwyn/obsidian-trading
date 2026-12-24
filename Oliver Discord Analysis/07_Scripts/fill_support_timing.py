#!/usr/bin/env python3
"""Write the "Support timing" line of every principle block from the evidence the block cites.

  python3 fill_support_timing.py            # rewrite all lines in 02_Methodology
  python3 fill_support_timing.py --check    # report lines that no longer match; exit code 1 if any
  python3 fill_support_timing.py file.md    # only these files

Line format:
  - **Support timing:** decision-time accounts A, after the fact B, posted live C, on D dates · **Period:** X to Y

decision-time accounts = cited records whose temporal class is PRE_DECISION or DURING_EXECUTION: they describe what
Oliver knew or did at the time, but most were WRITTEN after the session.
after the fact = RETROSPECTIVE or POST_OUTCOME.
posted live = the message itself was posted in the premarket or regular session (US Eastern) of the trading day.
dates = distinct US trading dates of the cited records (posting date in Hong Kong time when a record has none).
Blocks whose Evidence field cites no EV- record keep their line unchanged.
"""
import json
import re
import sys
from pathlib import Path

from common import DATA, METHOD, OUTPUT_DIR

EV_RX = re.compile(r"\bEV-[RS]-\d{8}-\d{3}-[a-z]{1,2}\b")
LINE = re.compile(r"^- \*\*Support timing:\*\*")
FIELD = re.compile(r"^- \*\*([^*:]+):\*\*")


def load():
    ev, live = {}, set()
    for name in ("Evidence.jsonl", "Evidence_Holdout.jsonl"):
        if (DATA / name).exists():
            for line in (DATA / name).open(encoding="utf-8"):
                if line.strip():
                    r = json.loads(line)
                    ev[r["evidence_id"]] = r
    for line in (DATA / "Messages.jsonl").open(encoding="utf-8"):
        if line.strip():
            m = json.loads(line)
            if m.get("et_phase") in ("PRE", "RTH"):
                live.add((m["message_id"], m["et_date"]))
    return ev, live


def timing(ids, ev, live):
    recs = [ev[x] for x in dict.fromkeys(ids) if x in ev]
    if not recs:
        return None
    acc = sum(r.get("temporal_class") in ("PRE_DECISION", "DURING_EXECUTION") for r in recs)
    posted = sum(any((m, r.get("trading_date")) in live for m in r.get("message_ids") or []) for r in recs)
    dates = sorted({d for d in ((r.get("trading_date") or (r.get("posted_hkt") or "")[:10]) for r in recs) if d})
    word = "date" if len(dates) == 1 else "dates"
    text = (f"- **Support timing:** decision-time accounts {acc}, after the fact {len(recs) - acc}, "
            f"posted live {posted}, on {len(dates)} {word}")
    return text + (f" · **Period:** {dates[0]} to {dates[-1]}" if dates else " · **Period:** UNKNOWN")


def main():
    args = [a for a in sys.argv[1:] if a != "--check"]
    check = "--check" in sys.argv
    paths = [Path(a) for a in args] or sorted(METHOD.rglob("*.md"))
    ev, live = load()
    stale = 0
    for path in paths:
        lines = path.read_text(encoding="utf-8").split("\n")
        changed = kept = 0
        start = 0
        for i, line in enumerate(lines):
            if re.match(r"^#{2,4} ", line):
                start = i
            if not LINE.match(line):
                continue
            field, ids = None, []
            for j in range(start, i):
                m = FIELD.match(lines[j])
                if m:
                    field = m.group(1).strip().lower()
                if field == "evidence":
                    ids += EV_RX.findall(lines[j].split("· **Charts", 1)[0])
            new = timing(ids, ev, live)
            if new is None:
                kept += 1
            elif new != line:
                changed += 1
                if not check:
                    lines[i] = new
        if changed or kept:
            stale += changed
            print(f"{path.resolve().relative_to(OUTPUT_DIR).as_posix()}: {changed} "
                  f"{'out of date' if check else 'rewritten'}, {kept} without cited evidence")
        if changed and not check:
            path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"support timing lines {'out of date' if check else 'rewritten'}: {stale}")
    return 1 if check and stale else 0


if __name__ == "__main__":
    sys.exit(main())
