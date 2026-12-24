#!/usr/bin/env python3
"""Read-only lookups over the merged training data in 01_Data (Phase 5+ helper).

Examples (run from the repository root or anywhere):
  python3 "Oliver Discord Analysis/07_Scripts/query.py" ev EV-R-20240820-004-a
  python3 .../query.py find --label "bouncy" --topic entry,exit --author oliver --limit 40
  python3 .../query.py find --text "stop loss|止蝕" --from 2025-01-01 --to 2025-03-31
  python3 .../query.py trades --label "capi" --direction long
  python3 .../query.py trade TRD-20240819-ASTS-01
  python3 .../query.py chart IMG-0e668da862ce
  python3 .../query.py session SES-20240819
  python3 .../query.py stats --label "capitulation|capi"
  python3 .../query.py labels "bouncy"

  python3 .../query.py --allow-holdout find --text "offering price" --from 2025-12-01

By default only the training data is searched (ET trading date < 2025-12-01). --allow-holdout, written
before the command, adds the holdout files; it is meant for work after the blind test (Phase 7 on).
Matching is case-insensitive Python regex. Output is compact text for agents; use show.py for message context.
"""
import argparse
import json
import re
import sys
from collections import Counter

from common import DATA

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


WITH_HOLDOUT = False


def load(name):
    paths = [DATA / name]
    if WITH_HOLDOUT:
        paths.append(DATA / name.replace(".jsonl", "_Holdout.jsonl"))
    rows = []
    for path in paths:
        if path.exists():
            with path.open(encoding="utf-8") as fh:
                rows += [json.loads(x) for x in fh if x.strip()]
    return rows


def clip(v, n=220):
    if v in (None, "", [], {}):
        return "-"
    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    s = " ".join((s or "").split())
    return s if len(s) <= n else s[: n - 1] + "…"


def rx(p):
    return re.compile(p, re.I) if p else None


def labels_of(rec):
    return [str(x) for x in (rec.get("setup_labels_raw") or [])]


def ev_text(r):
    return " ".join(str(r.get(k) or "") for k in ("quote", "translation", "summary", "context"))


def cmd_ev(a):
    idx = {r["evidence_id"]: r for r in load("Evidence.jsonl")}
    keep = ["evidence_id", "type", "message_ids", "author", "posted_hkt", "trading_date", "session_id",
            "tickers", "chart_ids", "setup_labels_raw", "topics", "temporal_class", "retrospective_account",
            "classification", "confidence", "confidence_reason", "quote", "translation", "summary", "context",
            "counter_evidence_ids"]
    for i in a.ids:
        r = idx.get(i)
        if not r:
            print(f"{i}: not found (superseded IDs are in Evidence_Superseded.jsonl)")
            continue
        print(json.dumps({k: r.get(k) for k in keep if r.get(k) not in (None, "", [])}, ensure_ascii=False, indent=1))


def cmd_find(a):
    topics = set(t.strip() for t in a.topic.split(",")) if a.topic else None
    t_rx, l_rx, k_rx = rx(a.text), rx(a.label), rx(a.ticker)
    n = 0
    for r in load("Evidence.jsonl"):
        d = r.get("trading_date") or ""
        if a.author and (r.get("author_role") or "").lower() != a.author.lower():
            continue
        if topics and not topics & set(r.get("topics") or []):
            continue
        if a.temporal and r.get("temporal_class") != a.temporal:
            continue
        if a.cls and r.get("classification") != a.cls:
            continue
        if a.date_from and (not d or d < a.date_from):
            continue
        if a.date_to and (not d or d > a.date_to):
            continue
        if l_rx and not any(l_rx.search(x) for x in labels_of(r)):
            continue
        if k_rx and not any(k_rx.fullmatch(str(x)) for x in (r.get("tickers") or [])):
            continue
        if t_rx and not t_rx.search(ev_text(r)):
            continue
        n += 1
        if n > a.limit:
            continue
        if a.full:
            print(json.dumps(r, ensure_ascii=False))
        else:
            print(" | ".join([r["evidence_id"], d or "-", f"{r.get('classification')}/{r.get('confidence')}",
                              r.get("temporal_class") or "-", ",".join(r.get("tickers") or []) or "-",
                              ";".join(labels_of(r)) or "-", clip(r.get("summary") or r.get("quote"), a.width),
                              ",".join(r.get("chart_ids") or [])]))
    print(f"# {n} matching evidence records" + (f" (showing {a.limit})" if n > a.limit else ""))


def trade_line(r, width):
    o = r.get("outcome") or {}
    return " | ".join([r["trade_id"], r.get("direction") or "-", r.get("status") or "-", str(o.get("result") or "-"),
                       ";".join(labels_of(r)) or "-", clip(r.get("thesis") or r.get("selection_rationale"), width),
                       ",".join((r.get("evidence_ids") or [])[:6])])


def cmd_trades(a):
    l_rx, t_rx, k_rx = rx(a.label), rx(a.text), rx(a.ticker)
    n = 0
    for r in load("Trades.jsonl"):
        o = r.get("outcome") or {}
        if a.direction and r.get("direction") != a.direction:
            continue
        if a.status and r.get("status") != a.status:
            continue
        if a.result and str(o.get("result")) != a.result:
            continue
        if l_rx and not any(l_rx.search(x) for x in labels_of(r)):
            continue
        if k_rx and not k_rx.fullmatch(r.get("ticker") or ""):
            continue
        if t_rx and not t_rx.search(json.dumps(r, ensure_ascii=False)):
            continue
        n += 1
        if n <= a.limit:
            print(trade_line(r, a.width))
    print(f"# {n} matching trades" + (f" (showing {a.limit})" if n > a.limit else ""))


def show_records(name, key, ids):
    idx = {r[key]: r for r in load(name)}
    for i in ids:
        r = idx.get(i)
        print(json.dumps(r, ensure_ascii=False, indent=1) if r else f"{i}: not found")


def cmd_stats(a):
    l_rx = rx(a.label)
    ev = [r for r in load("Evidence.jsonl") if any(l_rx.search(x) for x in labels_of(r))]
    tr = [r for r in load("Trades.jsonl") if any(l_rx.search(x) for x in labels_of(r))]
    ch = [r for r in load("Chart_Records.jsonl")
          if any(l_rx.search(str(x)) for x in ((r.get("interpretation") or {}).get("setup_candidates") or []))]
    dates = sorted(r["trading_date"] for r in ev if r.get("trading_date"))
    print(f"evidence: {len(ev)}  dates {dates[0] if dates else '-'} .. {dates[-1] if dates else '-'}  "
          f"distinct trading dates {len(set(dates))}")
    for f in ("author_role", "classification", "confidence", "temporal_class"):
        print(f"  {f}: {dict(Counter(r.get(f) for r in ev).most_common())}")
    print(f"trades: {len(tr)}  direction {dict(Counter(r.get('direction') for r in tr))}  "
          f"status {dict(Counter(r.get('status') for r in tr))}  "
          f"result {dict(Counter(str((r.get('outcome') or {}).get('result')) for r in tr))}")
    print(f"charts with matching setup_candidates: {len(ch)}  "
          f"shows_outcome {dict(Counter(str(r.get('shows_outcome')) for r in ch))}")


def cmd_labels(a):
    l_rx = rx(a.pattern)
    c = Counter()
    for name in ("Evidence.jsonl", "Trades.jsonl"):
        for r in load(name):
            for x in labels_of(r):
                if l_rx.search(x):
                    c[x.strip().lower()] += 1
    for k, v in c.most_common(a.limit):
        print(f"{v:5d}  {k}")


def main():
    global WITH_HOLDOUT
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--allow-holdout", action="store_true", help="also search the holdout files (after the blind test)")
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("ev"); p.add_argument("ids", nargs="+"); p.set_defaults(fn=cmd_ev)
    p = sp.add_parser("find")
    p.add_argument("--text"); p.add_argument("--label"); p.add_argument("--topic"); p.add_argument("--ticker")
    p.add_argument("--author", choices=["oliver", "student"]); p.add_argument("--temporal")
    p.add_argument("--cls", help="classification, e.g. EXPLICIT")
    p.add_argument("--from", dest="date_from"); p.add_argument("--to", dest="date_to")
    p.add_argument("--limit", type=int, default=60); p.add_argument("--width", type=int, default=220)
    p.add_argument("--full", action="store_true"); p.set_defaults(fn=cmd_find)
    p = sp.add_parser("trades")
    p.add_argument("--label"); p.add_argument("--text"); p.add_argument("--ticker")
    p.add_argument("--direction"); p.add_argument("--status"); p.add_argument("--result")
    p.add_argument("--limit", type=int, default=60); p.add_argument("--width", type=int, default=160)
    p.set_defaults(fn=cmd_trades)
    p = sp.add_parser("trade"); p.add_argument("ids", nargs="+")
    p.set_defaults(fn=lambda a: show_records("Trades.jsonl", "trade_id", a.ids))
    p = sp.add_parser("chart"); p.add_argument("ids", nargs="+")
    p.set_defaults(fn=lambda a: show_records("Chart_Records.jsonl", "img_id", a.ids))
    p = sp.add_parser("session"); p.add_argument("ids", nargs="+")
    p.set_defaults(fn=lambda a: show_records("Sessions.jsonl", "session_id", a.ids))
    p = sp.add_parser("stats"); p.add_argument("--label", required=True); p.set_defaults(fn=cmd_stats)
    p = sp.add_parser("labels"); p.add_argument("pattern"); p.add_argument("--limit", type=int, default=80)
    p.set_defaults(fn=cmd_labels)
    a = ap.parse_args()
    WITH_HOLDOUT = a.allow_holdout
    a.fn(a)


if __name__ == "__main__":
    main()
