"""Build compact, grep-friendly digests of the merged training data for synthesis agents (Phase 5).

Synthesis agents cannot hold 2,500+ evidence items in context, so they read these one-line-per-record
digests (tab-separated) and open full records only when needed (show.py --msg / --img, or the SQLite index).

Output folder: 08_Intermediate/Synthesis/
  evidence_digest.tsv   one line per evidence item (training only)
  trades_digest.tsv     one line per trade
  charts_digest.tsv     one line per chart record
  label_frequency.tsv   raw setup labels with counts, dates and example IDs
  topic_<group>.tsv     evidence slices for risk, psychology, selection, execution, no_trade, teaching
  setup_<SLUG>.tsv      evidence/trades/charts per canonical setup, once 02_Methodology/setup_taxonomy.json exists
"""
from __future__ import annotations

import json
import re
from collections import defaultdict

from common import DATA, METHOD, INTERMEDIATE

OUT = INTERMEDIATE / "Synthesis"
TOPIC_GROUPS = {  # one slice per Phase 5 document family; a record can appear in several slices
    "context": {"market_regime", "market_context", "daily_context", "intraday_context", "multi_timeframe"},
    "selection": {"stock_selection", "catalyst", "float_liquidity", "relative_strength", "premarket",
                  "watchlist", "scanner"},
    "entry": {"entry", "confirmation", "timing"},
    "exit": {"exit", "partial_exit", "trade_management", "invalidation"},
    "reading": {"key_levels", "price_action", "volume", "tape_reading", "level2_or_tape"},
    "risk": {"risk", "position_sizing", "stop", "scaling", "partial_exit", "invalidation"},
    "psychology": {"psychology", "discipline", "mistake", "overtrading", "fomo"},
    "no_trade": {"no_trade", "waiting", "missed", "avoid", "patience"},
    "review": {"teaching", "review_process", "student_question", "tools_platform", "lesson", "hindsight"},
}


def jl(p):
    with p.open(encoding="utf-8") as fh:
        return [json.loads(x) for x in fh if x.strip()]


def clip(v, n):
    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False) if v is not None else ""
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def ev_line(e):
    return "\t".join([
        e["evidence_id"], str(e.get("trading_date") or ""), e.get("author_role") or "",
        f"{e.get('classification')}/{e.get('confidence')}", e.get("temporal_class") or "",
        ",".join(e.get("topics") or []), ",".join(e.get("tickers") or []),
        clip(" | ".join(e.get("setup_labels_raw") or []), 80), clip(e.get("quote"), 200),
        clip(e.get("translation"), 160), clip(e.get("summary"), 240),
        ",".join(e.get("chart_ids") or []), ",".join(e.get("counter_evidence_ids") or [])])


EV_HEAD = "evidence_id\ttrading_date\tauthor_role\tclass/conf\ttemporal\ttopics\ttickers\tlabels\tquote\ttranslation\tsummary\tchart_ids\tcounter_ids"


def tr_line(t):
    ex = t.get("execution") or {}
    ent = [x.get("price") for x in ex.get("entries") or [] if isinstance(x, dict)]
    exi = [x.get("price") for x in ex.get("exits") or [] if isinstance(x, dict)]
    stop = (ex.get("stop") or {}).get("price") if isinstance(ex.get("stop"), dict) else None
    out = t.get("outcome") if isinstance(t.get("outcome"), dict) else {}
    evs = sorted({i for x in (ex.get("entries") or []) + (ex.get("exits") or []) if isinstance(x, dict)
                  for i in x.get("evidence_ids") or []} | set(t.get("evidence_ids") or []))
    return "\t".join([t["trade_id"], str(t.get("trading_date") or ""), t.get("ticker") or "", t.get("direction") or "",
                      t.get("status") or "", clip(" | ".join(t.get("setup_labels_raw") or []), 80),
                      clip(t.get("thesis"), 160), clip(ent, 40), clip(exi, 40), clip(stop, 12),
                      str(out.get("result") or ""), clip(out.get("pnl_note"), 120), clip(t.get("management"), 160),
                      ",".join(evs[:8]), ",".join(t.get("chart_ids") or [])])


TR_HEAD = "trade_id\ttrading_date\tticker\tdirection\tstatus\tlabels\tthesis\tentries\texits\tstop\tresult\tpnl_note\tmanagement\tevidence_ids\tchart_ids"


def ch_line(c):
    it = c.get("interpretation") if isinstance(c.get("interpretation"), dict) else {}
    tick = c.get("ticker")
    tick = tick.get("value") if isinstance(tick, dict) else tick
    cd = c.get("chart_date")
    cd = cd.get("value") if isinstance(cd, dict) else cd
    return "\t".join([c["img_id"], str(cd or ""), str(tick or ""), c.get("platform") or "", c.get("category") or "",
                      clip(c.get("timeframe"), 20), str(c.get("shows_outcome") or ""), c.get("session_id") or "",
                      clip(it.get("setup_candidates"), 160), clip(it.get("summary"), 260),
                      ",".join(c.get("message_ids") or [])])


CH_HEAD = "img_id\tchart_date\tticker\tplatform\tcategory\ttimeframe\tshows_outcome\tsession_id\tsetup_candidates\tsummary\tmessage_ids"


def write(name, head, lines):
    (OUT / name).write_text(head + "\n" + "\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    ev = jl(DATA / "Evidence.jsonl")
    tr = jl(DATA / "Trades.jsonl")
    ch = jl(DATA / "Chart_Records.jsonl")
    ev.sort(key=lambda e: (str(e.get("trading_date") or ""), e["evidence_id"]))
    write("evidence_digest.tsv", EV_HEAD, [ev_line(e) for e in ev])
    write("trades_digest.tsv", TR_HEAD, [tr_line(t) for t in sorted(tr, key=lambda t: (str(t.get("trading_date")), t["trade_id"]))])
    write("charts_digest.tsv", CH_HEAD, [ch_line(c) for c in ch])
    for g, tops in TOPIC_GROUPS.items():
        write(f"topic_{g}.tsv", EV_HEAD, [ev_line(e) for e in ev if tops & set(e.get("topics") or [])])

    lab = defaultdict(lambda: {"n": 0, "dates": set(), "ids": []})
    for e in ev:
        for s in e.get("setup_labels_raw") or []:
            k = s.strip().lower()
            lab[k]["n"] += 1
            lab[k]["dates"].add(str(e.get("trading_date") or ""))
            lab[k]["ids"].append(e["evidence_id"])
    for t in tr:
        for s in t.get("setup_labels_raw") or []:
            k = s.strip().lower()
            lab[k]["n"] += 1
            lab[k]["dates"].add(str(t.get("trading_date") or ""))
            lab[k]["ids"].append(t["trade_id"])
    rows = []
    for k, v in sorted(lab.items(), key=lambda kv: -kv[1]["n"]):
        d = sorted(x for x in v["dates"] if x and x != "None")
        rows.append("\t".join([k, str(v["n"]), str(len(d)), d[0] if d else "", d[-1] if d else "", ",".join(v["ids"][:4])]))
    write("label_frequency.tsv", "label\tcount\tn_dates\tfirst\tlast\texample_ids", rows)

    tax = METHOD / "setup_taxonomy.json"
    if tax.exists():
        t = json.loads(tax.read_text(encoding="utf-8"))
        for s in t["setups"]:
            pats = [re.compile(p, re.I) for p in s.get("label_patterns", [])]
            hit = lambda labels: any(p.search(x) for p in pats for x in labels or [])
            e_l = [ev_line(e) for e in ev if hit(e.get("setup_labels_raw")) or s["setup_id"] in (e.get("setup_ids") or [])]
            t_l = [tr_line(x) for x in tr if hit(x.get("setup_labels_raw"))]
            c_l = [ch_line(c) for c in ch if hit([json.dumps((c.get("interpretation") or {}).get("setup_candidates"), ensure_ascii=False)])]
            body = (EV_HEAD + "\n" + "\n".join(e_l) + "\n\n# TRADES\n" + TR_HEAD + "\n" + "\n".join(t_l) +
                    "\n\n# CHARTS\n" + CH_HEAD + "\n" + "\n".join(c_l) + "\n")
            (OUT / f"setup_{s['setup_id'].replace('SET-', '')}.tsv").write_text(body, encoding="utf-8", newline="\n")
            print(s["setup_id"], len(e_l), len(t_l), len(c_l))
    print({p.name: p.stat().st_size for p in sorted(OUT.glob("*.tsv"))})


if __name__ == "__main__":
    main()
