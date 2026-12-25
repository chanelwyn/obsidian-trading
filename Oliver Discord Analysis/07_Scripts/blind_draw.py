"""Blind test, step 1: list the qualifying holdout decisions and draw the cases.

  python blind_draw.py            # write 06_Validation/Blind_Test/Frame.json and Draw.json
  python blind_draw.py --check    # confirm that the stored draw is what the seed gives

The table below was coded by hand from the holdout records before the draw: one line per decision with the chart and
the bar on which the moment of decision can be found. Everything after it is decided by the seed.
Rules: 06_Validation/Holdout_Protocol.md, sections 3 and 10. Standard library only.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, VALIDATION, read_jsonl, write_json  # noqa: E402

SEED = 20261225
SIZE = 36
OUT = VALIDATION / "Blind_Test"

# decision | group | side | documented action at that moment | chart | bar minutes | ET time of the decision bar | note
L, S, N = "taken_long", "taken_short", "not_taken"
CODED = """
20251202-ABTC-01|taken_long|long|act|IMG-1c8b91c7b500|2|09:44|reopening bar after the third halt; time read from the chart
20251203-PSTG-01|taken_long|long|act|IMG-23cf81453969|2|09:56|resting bid at daily support
20251203-TSLA-01|taken_long|long|act|IMG-4df8ab742504|2|08:26|swing entry before the open; the posted chart ends here
20251205-IRBT-01|taken_long|long|act|IMG-751281234e2c|2|09:32|first of two entries
20251216-IRBT-04|taken_long|long|act|IMG-79ff7062f96b|2|10:18|first of three entries
20251223-DVLT-01|taken_long|long|act|IMG-dc572ee25a27|2|09:32|fill stated, bar from the chart
20260112-DVLT-02|taken_long|long|act|IMG-f67cd4b14953|2|10:10|chart ends on the bar
20260114-ASST-01|taken_long|long|act|IMG-b3f57bf56b09|2|09:42|first of three separate entries
20260114-ASST-02|taken_long|long|act|IMG-b3f57bf56b09|2|09:48|second of three separate entries
20260114-ASST-03|taken_long|long|act|IMG-b3f57bf56b09|2|11:10|third of three separate entries
20260129-JOBY-02|taken_long|long|act|IMG-690dde0d3a40|2|09:32|price stated, bar from the chart
20260213-DCH-01|taken_long|long|act|IMG-cbc3b42829f6|2|10:42|price stated, bar from the chart
20260226-TTD-01|taken_long|long|act|IMG-e53c17585f84|2|09:32|chart ends on the bar
20260309-OLMA-01|taken_long|long|act|IMG-3cf6df056062|2|09:38|circled bar
20260309-OLMA-03|taken_long|long|act|IMG-76019b778150|2|10:02|first of four circled bars
20260310-ORBS-02|taken_long|long|act|IMG-25a7d9a5c994|2|10:26|chart ends on the bar
20260311-KITT-01|taken_long|long|act|IMG-9f988a568d85|2|10:04|chart ends on the bar
20260311-RERE-01|taken_long|long|act|IMG-d061a81fd8cc|2|09:44|price stated, bar from the chart
20260312-NTSK-01|taken_long|long|act|IMG-f451820d66e3|2|09:30|circled bar
20260320-HUMA-01|taken_long|long|act|IMG-7ea5eb4a8edd|2|10:02|line on the chart
20260324-IBRX-01|taken_long|long|act|IMG-b84909cab17f|2|09:34|the posted chart ends here; no fill time stated
20260324-IBRX-02|taken_long|long|act|IMG-430fa9f50632|2|09:44|first buy 09:45:56 in the log
20260409-SMPL-01|taken_long|long|act|IMG-0eb73511fd7f|1|09:33|price stated, bar from the chart
20260423-IBM-01|taken_long|long|act|IMG-adb7d5e6bd90|1|09:41|entry on the break of this bar's high
20251216-IRBT-01|taken_short|short|act|IMG-bbdc4e8bb4cc|2|09:30|break of the premarket low
20260112-DVLT-01|taken_short|short|act|IMG-df82de080e2c|2|09:30|short at the open
20260115-DVLT-01|taken_short|short|act|IMG-a82bd0f119c2|2|09:30|chart ends on the bar
20260129-GUTS-01|taken_short|short|act|IMG-624217c8cdac|2|09:30|break of the premarket range
20260130-GUTS-01|taken_short|short|act|IMG-1e554797c4ea|2|09:50|first of five marked entries
20260225-LUNR-01|taken_short|short|act|IMG-58999ea7f6d7|1440|09:30|daily chart only
20260317-TME-01|taken_short|short|act|IMG-0afc9e02e6c1|1440|09:30|daily chart only
20260319-DVLT-01|taken_short|short|act|IMG-78fe86788ce1|2|09:30|break of the premarket support
20251203-KITT-01|not_taken|long|act|IMG-2c0eb970f1b0|2|12:16|missed: too late at night for him; first of three circled bars
20251203-IRBT-01|not_taken|long|act|IMG-8fa91a2d3b59|1440|-|missed; daily chart only
20251208-WVE-01|not_taken|long|act|IMG-4a015faa4675|2|10:14|missed: had not prepared it; first of two marked spots
20251216-IRBT-05|not_taken|none|wait_or_avoid|IMG-407451d364a6|2|10:52|stopped trading on seeing a choppy range
20251217-IRBT-03|not_taken|short|act|IMG-d95b6e07d7ec|2|10:24|missed: no shares to borrow
20251222-DVLT-02|not_taken|short|act|IMG-35c6acea0854|2|11:52|missed: had stopped for the day
20260108-UAVS-01|not_taken|long|act|IMG-c12830bf4f82|2|09:32|missed
20260129-JOBY-01|not_taken|short|act|IMG-690dde0d3a40|2|09:30|missed: attention on another stock
20260305-MVIS-02|not_taken|short|act|IMG-58280f3cba37|2|12:38|marked 'miss' on the chart; first of two
20260309-OLMA-02|not_taken|both|wait_or_avoid|IMG-bfc79d425327|2|09:36|plan on both sides, neither triggered yet
20260310-ORBS-01|not_taken|short|wait_or_avoid|IMG-ee8c8561e393|2|10:24|declined to chase and waited
20260316-LAES-01|not_taken|short|act|IMG-91e0d380bd7d|2|13:52|missed: almost no shares to borrow
20260318-NFE-01|not_taken|short|wait_or_avoid|IMG-fce3881e8ebc|2|09:42|too over-extended, waited
20260417-LCID-01|not_taken|short|act|IMG-85d4a591cb83|2|13:20|missed: trading another stock
"""
# stated decisions that cannot be used, with the reason
EXCLUDED = {
    "20251201-MSTR-02": "option position, no marked moment", "20251201-MSTR-03": "option position, no marked moment",
    "20251201-WDC-01": "option position, no marked moment", "20251203-AVGO-01": "option position, no marked moment",
    "20251203-TSLA-02": "option position, no chart", "20251215-MIST-01": "no chart", "20251215-MIST-02": "no chart",
    "20260106-DVLT-01": "side not stated", "20260106-DVLT-02": "side and moment not stated",
    "20260112-DVLT-03": "several scalps, no moment stated", "20260213-DCH-02": "no single moment stated",
    "20260319-LAC-01": "side and moment not stated", "20260319-MOBX-01": "side and moment not stated",
}
STATUS_REASON = {"unclear": "chart or plan shown, but he does not say whether he took it",
                 "hypothetical": "a plan or an example, not a decision", "student_trade": "a student's trade"}


def frame() -> dict:
    trades = {t["trade_id"][4:]: t for t in read_jsonl(DATA / "Trades_Holdout.jsonl")}
    rows = []
    for line in CODED.strip().splitlines():
        k, group, side, action, chart, tf, et, note = line.split("|")
        t = trades[k]
        rows.append({"decision": f"TRD-{k}", "trading_date": t["trading_date"], "ticker": t["ticker"], "group": group,
                     "side": side, "documented_action": action, "chart": chart, "bar_minutes": int(tf),
                     "decision_bar_et": None if et == "-" else et, "daily_chart_only": tf == "1440", "note": note,
                     "evidence_ids": t["evidence_ids"]})
    used = {r["decision"][4:] for r in rows}
    out = {}
    for k, t in trades.items():
        if k in used:
            continue
        out[f"TRD-{k}"] = EXCLUDED.get(k) or STATUS_REASON.get(t["status"]) or "NOT CODED"
    return {"qualifying": rows, "excluded": dict(sorted(out.items())), "excluded_counts": dict(Counter(out.values()))}


def draw(rows: list[dict]) -> dict:
    rng = random.Random(SEED)
    groups = defaultdict(list)
    for r in rows:
        groups[r["group"]].append(r)
    for g in groups.values():
        g.sort(key=lambda r: r["decision"])
        rng.shuffle(g)
    order = sorted(groups, key=lambda g: (len(groups[g]), g))       # the scarcest group chooses first
    chosen, days, sessions, left = [], set(), Counter(), SIZE
    for i, g in enumerate(order):
        want = -(-left // (len(order) - i))                          # shortfalls move on to the later groups
        for r in groups[g]:
            if want == 0:
                break
            day = (r["trading_date"], r["ticker"])
            if day in days or sessions[r["trading_date"]] >= 2:
                continue
            days.add(day)
            sessions[r["trading_date"]] += 1
            chosen.append(dict(r))
            want -= 1
            left -= 1
    for r in sorted(chosen, key=lambda r: r["decision"]):
        r["moment"], r["bars_earlier"] = "trigger", 0
        coin, k = rng.random() < 0.5, rng.randint(4, 8)
        if r["group"] != N and not r["daily_chart_only"] and coin:
            r["moment"], r["bars_earlier"] = "before", k
        r["expected_action"] = "wait" if r["moment"] == "before" else r["documented_action"]
    rng.shuffle(chosen)
    for n, r in enumerate(chosen, 1):
        r["case"] = f"C{n:02d}"
    return {"seed": SEED, "cases": chosen,
            "counts": {"cases": len(chosen), "group": dict(Counter(r["group"] for r in chosen)),
                       "moment": dict(Counter(r["moment"] for r in chosen)),
                       "expected_action": dict(Counter(r["expected_action"] for r in chosen)),
                       "side": dict(Counter(r["side"] for r in chosen))}}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    fr = frame()
    missing = [k for k, v in fr["excluded"].items() if v == "NOT CODED"]
    if missing:
        print("not coded:", missing)
        return 1
    dr = draw(fr["qualifying"])
    if a.check:
        ok = json.loads((OUT / "Draw.json").read_text(encoding="utf-8")) == json.loads(json.dumps(dr))
        print("stored draw", "matches the seed" if ok else "DIFFERS from the seed")
        return 0 if ok else 1
    OUT.mkdir(parents=True, exist_ok=True)
    write_json(OUT / "Frame.json", fr)
    write_json(OUT / "Draw.json", dr)
    print("qualifying", len(fr["qualifying"]), dict(Counter(r["group"] for r in fr["qualifying"])))
    print("excluded", fr["excluded_counts"])
    print("draw", dr["counts"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
