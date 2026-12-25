"""Render messages compactly for agents (keeps context small; avoids loading whole logs).

Examples
  python show.py --batch VB-R-2025-01-a          # images + surrounding messages
  python show.py --batch TB-R-2025-01-a          # all messages of a text batch (+ chart summaries)
  python show.py --ids R-20250116-001 R-20250116-030   # inclusive range in one channel
  python show.py --msg R-20250116-002            # one message with neighbours
  python show.py --search "capitulation" --channel R --limit 40
  python show.py --img IMG-0123456789ab          # chart record(s) + messages for one image
Holdout material is refused unless --allow-holdout is passed (only after the freeze).
"""
from __future__ import annotations

import argparse
import glob
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import BATCH_DIR, DATA, INTERMEDIATE, VALIDATION, read_json, read_jsonl  # noqa: E402

FIELDS_SHORT = 220


def load():
    msgs = read_jsonl(DATA / "Messages.jsonl")
    hold = read_json(VALIDATION / "Holdout_Manifest.json")
    hset = set(hold["holdout_message_ids"]["R"]) | set(hold["holdout_message_ids"]["S"])
    himg = set(hold["holdout_image_ids"])
    return msgs, hset, himg


def chart_records(include_holdout: bool):
    recs = {}
    pats = [str(INTERMEDIATE / "Chart_Analysis" / "*.jsonl")]
    if include_holdout:
        pats.append(str(INTERMEDIATE / "Holdout" / "Chart_Analysis" / "*.jsonl"))
    for pat in pats:
        for f in sorted(glob.glob(pat)):
            for r in read_jsonl(Path(f)):
                recs[r.get("img_id")] = r
    return recs


def chart_line(r: dict) -> str:
    if not r:
        return "[no chart record yet]"
    tk = (r.get("ticker") or {}).get("value") if isinstance(r.get("ticker"), dict) else r.get("ticker")
    tf = ",".join(r.get("timeframe") or []) if isinstance(r.get("timeframe"), list) else r.get("timeframe")
    interp = r.get("interpretation") or {}
    gist = interp.get("summary") or interp.get("price_action") or ""
    return f"[{r.get('category')} | {tk or '?'} | {tf or '?'} | {gist[:FIELDS_SHORT]}]"


def fmt(m: dict, charts=None, full=True) -> str:
    t = m["text"] if full else m["text"][:FIELDS_SHORT]
    head = (f"[{m['message_id']}] {m['posted_hkt'][:16].replace('T', ' ')} HKT | ET {m['posted_et'][5:16].replace('T', ' ')}"
            f" {m['et_phase']} | {m['author']}")
    lines = [f"{head} | {t}" if t else head]
    for iid in m["image_ids"]:
        extra = f" {chart_line(charts.get(iid))}" if charts is not None else ""
        lines.append(f"    <{iid}>{extra}")
    for a in m["attachments"]:
        if not any(a[4:] in x for x in []):
            pass
    if m.get("reactions"):
        lines.append("    reactions: " + " ".join(f"{r['emoji']}x{r['count']}" for r in m["reactions"]))
    return "\n".join(lines)


def guard(ids, hset, allow):
    bad = [i for i in ids if i in hset]
    if bad and not allow:
        sys.exit(f"REFUSED: {len(bad)} holdout message(s) requested (e.g. {bad[0]}). Holdout is sealed until the freeze.")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch")
    ap.add_argument("--ids", nargs=2)
    ap.add_argument("--msg", nargs="+")
    ap.add_argument("--img")
    ap.add_argument("--search")
    ap.add_argument("--channel", choices=["R", "S"])
    ap.add_argument("--author", help="OLIVER or STU-###")
    ap.add_argument("--limit", type=int, default=50)
    ap.add_argument("--context", type=int, default=3)
    ap.add_argument("--no-charts", action="store_true")
    ap.add_argument("--allow-holdout", action="store_true")
    a = ap.parse_args()
    msgs, hset, himg = load()
    by_id = {m["message_id"]: m for m in msgs}
    order = {m["message_id"]: i for i, m in enumerate(msgs)}
    charts = None if a.no_charts else chart_records(a.allow_holdout)

    if a.batch:
        b = read_json(BATCH_DIR / f"{a.batch}.json")
        if b["split"] == "holdout" and not a.allow_holdout:
            sys.exit("REFUSED: holdout batch. Sealed until the framework freeze.")
        print(f"# {b['batch_id']} ({b['kind']}, {b['split']}, channel {b['channel']})")
        if b["kind"] == "visual":
            for k, it in enumerate(b["images"], 1):
                print(f"\n## {k}. {it['img_id']}  {it['width']}x{it['height']}\nPATH: {it['path']}")
                if it.get("view_path") and it["view_path"] != it["path"]:
                    print(f"OPEN THIS RENDER (original has no viewable extension): {it['view_path']}")
                print(f"first message: {it['first_message_id']}  all refs: {', '.join(it['message_ids'])}  block: {it['block_id']}")
                for mid in it["context_message_ids"]:
                    if mid in hset and not a.allow_holdout and mid not in it["message_ids"]:
                        print("   [holdout message withheld: sealed until the framework freeze]")
                        continue
                    m = by_id[mid]
                    mark = ">>" if mid in it["message_ids"] else "  "
                    print(mark + " " + fmt(m, None, full=True).replace("\n", "\n   "))
        elif b["kind"] == "text":
            if b["context_only_message_ids"]:
                print("\n--- CONTEXT ONLY (owned by previous batch; do not extract) ---")
                for mid in b["context_only_message_ids"]:
                    print(fmt(by_id[mid], charts, full=False))
                print("--- BATCH MESSAGES ---")
            for mid in b["message_ids"]:
                print(fmt(by_id[mid], charts))
        else:
            for d in b["documents"]:
                print(json.dumps(d, ensure_ascii=False))
                m = by_id[d["message_id"]]
                i = order[m["message_id"]]
                for x in msgs[max(0, i - 3): i + 6]:
                    if x["message_id"] in hset and not a.allow_holdout:
                        continue
                    if x["channel_code"] == m["channel_code"]:
                        print("   " + fmt(x, None).replace("\n", "\n   "))
        return

    unknown = [mid for mid in [*(a.ids or []), *(a.msg or [])] if mid not in order]
    if unknown:
        sys.exit("No such message: " + ", ".join(unknown))

    if a.ids:
        i, j = order[a.ids[0]], order[a.ids[1]]
        sel = [m for m in msgs[i:j + 1] if m["channel_code"] == by_id[a.ids[0]]["channel_code"]]
        guard([m["message_id"] for m in sel], hset, a.allow_holdout)
        for m in sel:
            print(fmt(m, charts))
        return

    if a.msg:
        for n, mid in enumerate(a.msg):
            i = order[mid]
            ch = by_id[mid]["channel_code"]
            sel = [m for m in msgs[max(0, i - a.context): i + a.context + 1] if m["channel_code"] == ch]
            guard([m["message_id"] for m in sel], hset, a.allow_holdout)
            if n:
                print("-----")
            for m in sel:
                print(("=> " if m["message_id"] == mid else "   ") + fmt(m, charts).replace("\n", "\n   "))
        return

    if a.img:
        if a.img in himg and not a.allow_holdout:
            sys.exit("REFUSED: holdout image.")
        r = (charts or chart_records(a.allow_holdout)).get(a.img)
        print(json.dumps(r, ensure_ascii=False, indent=1) if r else "[no chart record]")
        for m in msgs:
            if a.img in m["image_ids"]:
                print(fmt(m, None))
        return

    if a.search:
        rx = re.compile(a.search, re.I)
        n = 0
        for m in msgs:
            if a.channel and m["channel_code"] != a.channel:
                continue
            if a.author and (m["author"] != a.author or (a.author == "OLIVER" and m.get("student_text") == "whole")):
                continue
            if m["message_id"] in hset and not a.allow_holdout:
                continue
            if rx.search(m["text"]):
                print(fmt(m, None, full=True))
                n += 1
                if n >= a.limit:
                    print(f"... limit {a.limit} reached")
                    break
        return
    ap.print_help()


if __name__ == "__main__":
    main()
