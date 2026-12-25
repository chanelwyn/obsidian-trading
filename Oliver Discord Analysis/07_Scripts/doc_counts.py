"""Recompute the counts that the methodology documents quote, and check that the documents still agree.

  python doc_counts.py            # write 01_Data/Document_Counts.json and the count tables, print the main numbers
  python doc_counts.py --check    # compare the numbers quoted in 02_Methodology and README.md, and the count tables

The numbers in the text of the documents cover posts up to 30 November 2025. The count table between
<!-- counts:start --> and <!-- counts:end --> on the pages in TABLE_PAGES covers the whole archive. Counts describe what the archive documents, not Oliver's performance: results are
reported for a minority of trades and he chooses which ones to report, so no win rate may be derived.

"decision-time account" = evidence whose temporal_class is PRE_DECISION or DURING_EXECUTION (it describes what
was known at the time). "posted live" = the message itself was posted in the PRE or RTH phase of the trading date.
Standard library only.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ASSISTANT, CONTROL, DATA, MASTERY, METHOD, OUTPUT_DIR, read_json, read_jsonl, write_json  # noqa: E402

TABLE_PAGES = ("README.md", "EXECUTIVE_SUMMARY.md", "FINAL_REPORT.md", "06_Validation/Quality_Report.md", "09_External_Audit/AUDIT_HANDOFF.md")

LIVE = ("PRE", "RTH")
RESULTS = ("win", "loss", "mixed", "scratch")
# Capitulation trades by direction, without those the researcher read as something else: bounce or breakdown shorts after
# a fall, ANTI shorts and a student idea on the short side; a pullback in an up-trend ("dip buy") on the long side.
NOT_UPSIDE_CAPITULATION = {
    "TRD-20240828-FL-01", "TRD-20240916-REE-01", "TRD-20241106-CPNG-01", "TRD-20241120-ZETA-01", "TRD-20250121-RGTI-01",
    "TRD-20250121-WBA-01", "TRD-20250129-VFC-02", "TRD-20250130-UPS-01", "TRD-20250207-SMR-01", "TRD-20250228-ACHR-01",
    "TRD-20250721-OPEN-01", "TRD-20251028-CODX-01"}
NOT_DOWNSIDE_CAPITULATION = {"TRD-20250929-BYND-02"}


def is_num(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def legs(t: dict, side: str) -> list[dict]:
    return [x for x in ((t.get("execution") or {}).get(side) or []) if isinstance(x, dict)]


def result(t: dict) -> str:
    r = (t.get("outcome") or {}).get("result")
    return r if r in RESULTS else "unknown"


def stop_numeric(t: dict) -> bool:
    s = (t.get("execution") or {}).get("stop") or {}
    p = (t.get("plan") or {}).get("stop")
    return is_num(s.get("price") if isinstance(s, dict) else None) or is_num(p) or (
        isinstance(p, str) and re.search(r"\d+\.\d+", p) is not None)


def stop_stated(t: dict) -> bool:
    s = (t.get("execution") or {}).get("stop") or {}
    p = (t.get("plan") or {}).get("stop")
    txt = " ".join(str(x) for x in ((s.get("price"), s.get("logic")) if isinstance(s, dict) else ()) + (p,)
                   if x not in (None, ""))
    if not txt or re.match(r"\s*(not stated|none stated)", txt, re.I):
        return False
    vague = re.search(r"not stated|none stated|^none$|unknown", txt, re.I)
    useful = re.search(r"\d", re.sub(r"R-\d+-\d+", "", txt)) or re.search(r"bar|low|high|day|risk", txt, re.I)
    return bool(useful) if vague else True


def size_text(t: dict) -> str:
    return " ".join(str(x) for x in ((t.get("execution") or {}).get("size_note"),
                                     (t.get("plan") or {}).get("size")) if x)


def pnl_number(t: dict) -> bool:
    s = (t.get("outcome") or {}).get("pnl_note") or ""
    return bool(re.search(r"\d", s)) and not re.match(r"\s*(not stated|none)", s, re.I)


def minutes(t: str) -> int | None:
    m = re.search(r"(\d{1,2}):(\d{2})", t or "")
    return int(m.group(1)) * 60 + int(m.group(2)) if m else None


def quarter(d: str) -> str:
    return f"{d[:4]}-Q{(int(d[5:7]) - 1) // 3 + 1}"


def build() -> dict:
    msgs = {m["message_id"]: m for m in read_jsonl(DATA / "Messages.jsonl")}
    ev = read_jsonl(DATA / "Evidence.jsonl")
    trades = read_jsonl(DATA / "Trades.jsonl")
    sessions = read_jsonl(DATA / "Sessions.jsonl")
    taken = [t for t in trades if t["status"] == "taken"]
    n = len(taken)

    def first_entry(t):
        ms = [m for m in (minutes(str(x.get("time_et"))) for x in legs(t, "entries") if x.get("time_et"))
              if m is not None]
        return ms[0] if ms else None

    times = [m for m in map(first_entry, taken) if m is not None]
    bands = [("before 09:30", 0, 570), ("09:30-09:39", 570, 580), ("09:40-09:59", 580, 600),
             ("10:00-10:29", 600, 630), ("10:30-11:59", 630, 720), ("12:00 or later", 720, 1440)]

    def direction(rows):
        c = Counter(t.get("direction") for t in rows)
        return {"taken": len(rows), "long": c["long"], "short": c["short"],
                "other": len(rows) - c["long"] - c["short"]}

    dated = [t for t in taken if t.get("trading_date")]
    by_q = defaultdict(list)
    by_m = defaultdict(list)
    for t in dated:
        by_q[quarter(t["trading_date"])].append(t)
    for t in trades:
        by_m[(t.get("trading_date") or "undated")[:7]].append(t)

    ol = [e for e in ev if e.get("author_role") == "oliver"]

    def contemporaneous(e):
        return e.get("temporal_class") in ("PRE_DECISION", "DURING_EXECUTION")

    def posted_live(e):
        d = e.get("trading_date")
        return any(msgs[m]["et_phase"] in LIVE and msgs[m]["et_date"] == d
                   for m in e.get("message_ids") or [] if m in msgs)

    ol_c = [e for e in ol if contemporaneous(e)]
    months = {}
    ev_m = defaultdict(list)
    for e in ev:
        ev_m[(e.get("trading_date") or "undated")[:7]].append(e)
    ses_m = defaultdict(list)
    for s in sessions:
        ses_m[(s.get("trading_date") or "undated")[:7]].append(s)
    for m in sorted(set(ev_m) | set(by_m)):
        if m == "undated" or m < "2024-08":
            continue
        st = Counter(t["status"] for t in by_m[m])
        d = direction([t for t in by_m[m] if t["status"] == "taken"])
        months[m] = {
            "evidence_oliver": sum(e["author_role"] == "oliver" for e in ev_m[m]),
            "evidence_student": sum(e["author_role"] != "oliver" for e in ev_m[m]),
            "sessions": len(ses_m[m]), "sessions_with_review_block": sum(bool(s.get("block_ids")) for s in ses_m[m]),
            "trades": len(by_m[m]), "taken": st["taken"], "missed": st["missed"], "unclear": st["unclear"],
            "other_status": len(by_m[m]) - st["taken"] - st["missed"] - st["unclear"],
            "taken_long": d["long"], "taken_short": d["short"], "taken_other": d["other"],
            "decision_time_evidence": sum(contemporaneous(e) for e in ev_m[m]), "evidence": len(ev_m[m])}

    known_all = Counter(result(t) for t in trades)
    known_taken = Counter(result(t) for t in taken)
    out = {
        "note": "Training period. Generated by 07_Scripts/doc_counts.py. Reported results are selective; "
                "do not derive a win rate.",
        "trades_total": len(trades), "trades_by_status": dict(Counter(t["status"] for t in trades)),
        "results_all_trades": dict(known_all), "results_all_known": len(trades) - known_all["unknown"],
        "taken": n, "results_taken": dict(known_taken), "results_taken_known": n - known_taken["unknown"],
        "taken_fields": {
            "numeric_entry_price": sum(any(is_num(x.get("price")) for x in legs(t, "entries")) for t in taken),
            "numeric_exit_price": sum(any(is_num(x.get("price")) for x in legs(t, "exits")) for t in taken),
            "entry_record": sum(bool(legs(t, "entries")) for t in taken),
            "entries_2plus": sum(len(legs(t, "entries")) >= 2 for t in taken),
            "exit_record": sum(bool(legs(t, "exits")) for t in taken),
            "exits_2plus": sum(len(legs(t, "exits")) >= 2 for t in taken),
            "stop_stated_any_form": sum(map(stop_stated, taken)), "stop_numeric": sum(map(stop_numeric, taken)),
            "size_any_form": sum(bool(size_text(t)) for t in taken),
            "size_numeric": sum(bool(re.search(r"\d", size_text(t))) for t in taken),
            "pnl_note_with_number": sum(map(pnl_number, taken)),
            "r_multiple": sum((t.get("outcome") or {}).get("r_multiple") is not None for t in taken),
            "recorded_mistake": sum(bool(t.get("mistakes")) for t in taken),
            "management_note": sum(bool(t.get("management")) for t in taken),
            "first_entry_time": len(times)},
        "first_entry_time_bands": {k: sum(lo <= m < hi for m in times) for k, lo, hi in bands},
        "taken_by_direction": direction(taken),
        "taken_by_quarter": {q: direction(v) for q, v in sorted(by_q.items()) if q >= "2024-Q3"},
        "taken_undated_or_before_archive": n - sum(len(v) for q, v in by_q.items() if q >= "2024-Q3"),
        "months": months,
        "evidence": len(ev), "evidence_oliver": len(ol),
        "evidence_by_temporal_class": dict(Counter(e.get("temporal_class") for e in ev)),
        "evidence_oliver_by_temporal_class": dict(Counter(e.get("temporal_class") for e in ol)),
        "oliver_decision_time_accounts": len(ol_c),
        "oliver_decision_time_accounts_posted_live": sum(map(posted_live, ol_c)),
        "oliver_dated_evidence": sum(bool(e.get("trading_date")) for e in ol),
        "oliver_dated_evidence_posted_live": sum(posted_live(e) for e in ol if e.get("trading_date")),
        "sessions": len(sessions),
    }
    return out


def checks(c: dict) -> list[tuple[str, list[int]]]:
    """(regex with number groups, expected values). Every match in the documents must equal the expected values."""
    n, st = c["taken"], c["trades_by_status"]
    ra, rt, f = c["results_all_trades"], c["results_taken"], c["taken_fields"]
    oc = c["evidence_oliver_by_temporal_class"]
    num = r"([\d,]+)"
    return [
        # three digits or more: smaller denominators are subsets (e.g. "of the 33 taken trades with a time")
        (r"of (?:the )?\**(\d{3,})\** (?:recorded )?taken trades?", [n]),
        (rf"of (?:the )?{num} taken trade records", [n]),
        (rf"{num} trades with status `taken`", [n]),
        (rf"{num} of {num} trade records have no documented result", [ra["unknown"], c["trades_total"]]),
        (rf"{num} of {num} trades have result `unknown`", [ra["unknown"], c["trades_total"]]),
        (rf"Of the {num} with one, {num} are wins, {num} losses, {num} mixed and {num} scratch",
         [c["results_all_known"], ra["win"], ra["loss"], ra["mixed"], ra["scratch"]]),
        (rf"\({num} have a stated result: {num} win, {num} loss, {num} mixed, {num} scratch",
         [c["results_all_known"], ra["win"], ra["loss"], ra["mixed"], ra["scratch"]]),
        (rf"\bThe {num}:{num} win-to-loss ratio", [rt["win"], rt["loss"]]),
        (rf"Only {num} trade records are rejections and {num} are misses, against {num} taken trades",
         [st["rejected"], st["missed"], n]),
        (rf"{num} of (?:Oliver's|his) {num} evidence records are retrospective", [oc["RETROSPECTIVE"], c["evidence_oliver"]]),
        (rf"training period, n = {num}\)", [n]),
        (rf"numeric stops? appears? in only {num} of", [f["stop_numeric"]]),
        (rf"{num} of the {num} trade records (?:have|are) status `missed`", [st["missed"], c["trades_total"]]),
        (rf"45 of (?:the )?{num} (?:`missed`|missed-trade|missed) records", [st["missed"]]),
        (rf"Of {num} trade records, {num} are `missed`", [c["trades_total"], st["missed"]]),
        (rf"`rejected` \({num}\), `watched` \({num}\) and `missed` \({num}\) out of {num}",
         [st["rejected"], st["watched"], st["missed"], c["trades_total"]]),
        (rf"evidence records, {num} trades(?:,| and) {num} sessions", [c["trades_total"], c["sessions"]]),
        (rf"all {num} extracted trades", [c["trades_total"]]),
        (rf"{num} carry a management note", [f["management_note"]]),
        (rf"\*\*{num}\*\* of them carry a recorded mistake", [f["recorded_mistake"]]),
        (rf"{num}: {num} taken, {num} missed, {num} rejected, {num} watched, {num} hypothetical, {num} trades or ideas of students, "
         rf"{num} unclear", [c["trades_total"], n, st["missed"], st["rejected"], st["watched"], st["hypothetical"],
                             st["student_trade"], st["unclear"]]),
        (rf"Results are documented for {num}; {num} have no stated result", [c["results_all_known"], ra["unknown"]]),
    ]


# ------------------------------------------------------------ counts on the setup pages

def setup_sets() -> dict[str, dict[str, dict]]:
    """Page -> {name of a trade set quoted there -> its trades}. A trade belongs to a setup when one of its raw labels
    matches the setup's patterns in setup_taxonomy.json; a trade can belong to several."""
    trades = {t["trade_id"]: t for t in read_jsonl(DATA / "Trades.jsonl")}
    own = {}
    for s in read_json(METHOD / "setup_taxonomy.json")["setups"]:
        rx = [re.compile(p, re.I) for p in s["label_patterns"]]
        own[s["setup_id"]] = {i: t for i, t in trades.items()
                              if any(r.search(str(x)) for r in rx for x in t.get("setup_labels_raw") or [])}
    sets = {sid: {"own": rows} for sid, rows in own.items() if rows}
    sets["SET-BREAKOUT-LONG"] = {"own": own["SET-BREAKOUT-LONG"] | own["SET-RANGE-AT-TOP-BREAKOUT"]}
    family = own["SET-CAPITULATION"] | own["SET-CAPITULATION-LONG"] | own["SET-CAPITULATION-SHORT"]
    sets["SET-CAPITULATION"]["family"] = family
    for side, page, drop in (("long", "SET-CAPITULATION-LONG", NOT_DOWNSIDE_CAPITULATION),
                             ("short", "SET-CAPITULATION-SHORT", NOT_UPSIDE_CAPITULATION)):
        sets[page]["classified"] = {i: t for i, t in family.items() if t["direction"] == side and i not in drop}
    sets["SET-BOUNCY-BALL-SHORT"]["parent"] = {i: t for i, t in own["SET-BOUNCY-BALL"].items() if t["direction"] == "short"}
    sets["SET-SECOND-DAY-PLAY"]["oliver"] = {i: t for i, t in own["SET-SECOND-DAY-PLAY"].items()
                                             if t["status"] != "student_trade"}
    return sets


STATUS_ROWS = {  # page -> (where the status counts stand, which set they describe); one row for the page's own set elsewhere
    "SET-CAPITULATION": [(r"parent digest \d+: ([^.]*)\.", "own"), (r"Family union \d+: ([^|]*)\|", "family")],
    "SET-CAPITULATION-LONG": [(r"child digest \d+: ([^.]*)\.", "own"), (r"doc_counts\.py`\): \d+: ([^|]*)\|", "classified")],
    "SET-CAPITULATION-SHORT": [(r"child digest \d+: ([^.]*)\.", "own"), (r"doc_counts\.py`\): \d+: ([^|]*)\|", "classified")],
    "SET-BOUNCY-BALL-SHORT": [(r"(?m)^\| Trades \(label-matched\) \| (.*) \|$", "own"),
                              (r"(?m)^\| Short trades under the parent label \| ([^;]*);", "parent")]}
OWN_ROW = [(r"(?m)^\| Trades(?: by status)?(?: \(\d+\)| \(label-matched\))? \| (.*) \|$", "own")]
STATUS_RX = re.compile(r"\b(taken|missed|unclear|hypothetical|student(?:_trade)?|third-party|watched|rejected) (\d+)")
RESULT_RX = re.compile(r"\b(\d+) of (?:Oliver's )?(\d+)(?: of Oliver's)?(?P<what> (?:linked |classified |family )?trades)?(?P<tail>[^.;|]{0,60})")
NONE_RX = re.compile(r"(?<! of )\b(\d+) have no documented result")


def check_setups() -> tuple[int, int]:
    """Status and result counts quoted on the setup pages against the trade records."""
    seen = bad = 0

    def compare(page, what, got, want):
        nonlocal seen, bad
        seen += 1
        if got != want:
            bad += 1
            print(f"STALE Setups/{page}.md: {what}: page {got}, data {want}")

    for page, sets in setup_sets().items():
        text = (METHOD / "Setups" / f"{page}.md").read_text(encoding="utf-8").split("\n## 28.")[0]
        for rx, name in STATUS_ROWS.get(page, OWN_ROW):
            m = re.search(rx, text)
            if not m:
                compare(page, f"row with the status counts ({name})", "not found", "one")
                continue
            got = Counter()
            for word, n in STATUS_RX.findall(m[1].split("Direction:")[0]):
                got["student" if word[:5] in ("stude", "third") else word] += int(n)
            want = Counter(t["status"].replace("student_trade", "student") for t in sets[name].values())
            compare(page, f"trades by status ({name})", {k: v for k, v in sorted(got.items()) if v}, dict(sorted(want.items())))
        sizes = {len(rows): sum(result(t) != "unknown" for t in rows.values()) for rows in sets.values()}
        row = re.search(r"(?m)^\| Trades with a documented result[^|]*\| (.*) \|$", text)
        for part, inside in ((row[1] if row else "", True), (text, False)):
            for m in RESULT_RX.finditer(part):
                n, total, tail = int(m[1]), int(m[2]), m["tail"]
                lead = part[max(0, m.start() - 28):m.start()]
                if re.search(r"no documented result|without|have none", tail):
                    kind = "none"
                elif inside or re.search(r"have a documented result|with any documented result", tail) or "are documented for" in lead:
                    kind = "known"
                else:
                    continue
                if total not in sizes:
                    compare(page, f"'{m[0].strip()[:50]}'", total, f"one of the set sizes {sorted(sizes)}")
                    continue
                compare(page, f"'{m[0].strip()[:50]}'", n, sizes[total] if kind == "known" else total - sizes[total])
        for m in NONE_RX.finditer(text):
            rest = [total - known for total, known in sizes.items()]
            compare(page, f"'{m[0]}'", int(m[1]), int(m[1]) if int(m[1]) in rest else f"one of {rest}")
    return seen, bad


def check_docs(c: dict) -> int:
    bad = 0
    files = sorted(METHOD.rglob("*.md")) + [OUTPUT_DIR / "README.md"]
    seen = Counter()
    for p in files:
        text = p.read_text(encoding="utf-8")
        for rx, want in checks(c):
            for m in re.finditer(rx, text):
                got = [int(g.replace(",", "")) for g in m.groups()]
                seen[rx] += 1
                if got != want:
                    bad += 1
                    line = text.count("\n", 0, m.start()) + 1
                    print(f"STALE {p.relative_to(OUTPUT_DIR).as_posix()}:{line}: '{m.group(0)}' should be {want}")
    on_pages, stale = check_setups()
    print(f"quoted counts checked: {sum(seen.values())} in the documents, {on_pages} on the setup pages; stale: {bad + stale}")
    return bad + stale


def count_table() -> str:
    """What the whole archive holds and what was made from it."""
    both = lambda name: read_jsonl(DATA / f"{name}.jsonl") + read_jsonl(DATA / f"{name}_Holdout.jsonl")  # noqa: E731
    files = read_json(CONTROL / "SOURCE_MANIFEST.json")["files"]
    messages = read_jsonl(DATA / "Messages.jsonl")
    trades, evidence, escalations = both("Trades"), both("Evidence"), Counter(e["status"] for e in both("Escalations"))
    charts = {c["img_id"] for c in both("Chart_Records") if c.get("inspected") is True}
    images = {f["image_id"] for f in files if f.get("image_id")}
    documents = read_jsonl(DATA / "Documents.jsonl")
    status = Counter(t["status"] for t in trades)
    known = Counter(result(t) for t in trades if t["status"] == "taken")
    kb = read_jsonl(ASSISTANT / "Knowledge_Base.jsonl")
    kinds = Counter(r["record_type"] for r in kb)
    states = Counter(r["status"] for r in kb if r["record_type"] == "contradiction")
    setups = read_json(ASSISTANT / "Setup_Definitions.json")["setups"]
    lines = lambda name: sum(1 for _ in read_jsonl(ASSISTANT / name))  # noqa: E731
    contents = len({f["sha256"] for f in files})
    rows = [
        ("Files in the archive", f"{len(files):,}: {contents:,} different contents, {len(files) - contents} exact duplicates"),
        ("Messages read", f"{len(messages):,} of {len(messages):,}, by Oliver and {len({m['author'] for m in messages if m['author'].startswith('STU-')})} students"),
        ("Images looked at", f"{len(charts & images):,} of {len(images):,}"),
        ("Documents and recordings read", f"{sum(1 for d in documents if d.get('inspected'))} of {len(documents)}; one voice message of 91 seconds could not be transcribed"),
        ("Evidence records", f"{len(evidence):,}"),
        ("Trading sessions with a record", f"{len({x['session_id'] for x in both('Sessions')}):,}"),
        ("Trades and ideas", f"{len(trades):,}: {status['taken']} taken, {status['missed']} missed, {status['rejected']} rejected, {status['watched']} watched, "
                             f"{status['hypothetical']} hypothetical, {status['student_trade']} of students, {status['unclear']} unclear"),
        ("Trades he took with a stated result", f"{sum(known[k] for k in RESULTS)} of {status['taken']}. He chooses what he reports, so this gives no win rate"),
        ("Setups", f"{len(setups)}, with {kinds['setup_condition']} conditions"),
        ("Principles", f"{kinds['principle']}"),
        ("Contradictions", f"{kinds['contradiction']}: {states['EXPLAINED']} explained or corrected, {states['SETTLED']} settled, {states['LEANS']} lean to one side, {states['OPEN']} open"),
        ("Glossary terms", f"{kinds['term']}"),
        ("Examples and counterexamples for the assistant", f"{lines('Historical_Examples.jsonl')} and {lines('Counterexamples.jsonl')}"),
        ("Difficult points passed on for a second look", f"{sum(escalations.values())}: {escalations['RESOLVED']} resolved, {escalations['UNRESOLVED']} unresolved"),
    ]
    return "\n".join(["| Item | Count |", "|---|---|"] + [f"| {a} | {b} |" for a, b in rows])


def tables(check: bool) -> int:
    """Write the count table into its pages, or say which pages differ from it."""
    bad, table = 0, count_table()
    for name in TABLE_PAGES:
        path = OUTPUT_DIR / name
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        new, n = re.subn(r"(?s)(<!-- counts:start -->\n).*?(<!-- counts:end -->)", lambda m: f"{m[1]}\n{table}\n\n{m[2]}", text)
        if n != 1 or (check and new != text):
            print(f"STALE count table in {name}")
            bad += 1
        elif new != text:
            path.write_text(new, encoding="utf-8", newline="\n")
    # evidence and trades of each setup in the first table of the curriculum
    path, setups = MASTERY / "Curriculum.md", {s["setup_id"]: s for s in read_json(METHOD / "setup_taxonomy.json")["setups"]}
    text = path.read_text(encoding="utf-8")
    new = re.sub(r"(/(SET-[A-Z-]+)\.md\) \| )\d+ / \d+(?= \|)",
                 lambda m: f"{m[1]}{setups[m[2]]['oliver_evidence_count']} / {setups[m[2]]['trade_count']}", text)
    if check and new != text:
        print("STALE counts in the setup table of Curriculum.md")
        bad += 1
    elif new != text:
        path.write_text(new, encoding="utf-8", newline="\n")
    return bad


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    c = build()
    write_json(DATA / "Document_Counts.json", c)
    if a.check:
        return 1 if check_docs(c) + tables(check=True) else 0
    tables(check=False)
    for k, v in c.items():
        if k != "months":
            print(k, v)
    return 0


if __name__ == "__main__":
    sys.exit(main())
