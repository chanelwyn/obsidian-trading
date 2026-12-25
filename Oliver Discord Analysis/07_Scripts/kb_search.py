#!/usr/bin/env python3
"""Keyword search (BM25) over the data files of 05_AI_Assistant. Standard library only, no database.

  python kb_search.py "bouncy ball day low" [filters]     # same as: kb_search.py search "..."
  python kb_search.py cases --side short --gap down --base yes [words]
  python kb_search.py show KR-0024 | SET-ANTI | SET-ANTI-M1 | TRD-... | CON-141 | CX-0001 | TERM-CAPI | EV-... | QA-...
                                                          # a setup is shown as a one-page card; --json gives all of it
  python kb_search.py quote "words he is said to have written"      # exact words in the recorded quotations

Trade records are shown with what was known before the decision only. --with-outcome adds execution,
outcome, hindsight and charts. Counterexamples always say how the case differed, so they reveal results.
Chinese text is matched by character bigrams. See 05_AI_Assistant/Retrieval_Protocol.md.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

DEFAULT_DIR = Path(__file__).resolve().parent.parent / "05_AI_Assistant"
STOP = set("a an and are as at be but by for from he his i if in into is it its of on or so that the then this to was "
           "were what when with which you your".split())
# general vocabulary only, to bridge Cantonese and English questions
SYNONYMS = {"突破": "breakout", "跌穿": "breakdown", "穿底": "breakdown", "反彈": "bounce", "追": "chase",
            "止蝕": "stop loss", "食糊": "take profit", "缺口": "gap", "裂口": "gap", "消息": "news", "新聞": "news",
            "業績": "earnings news", "支持": "support", "阻力": "resistance", "開市": "open", "日線": "daily",
            "成交量": "volume", "橫行": "consolidation base range", "抄底": "buy bounce support long", "等": "wait",
            "唔好": "avoid", "做空": "short", "沽空": "short", "高位": "top high", "低位": "low"}
NEWS_YES = r"news|offering|earnings|\bfda\b|filing|announce|catalyst|消息|業績|公布|新聞"
NEWS_NO = r"no news|without news|no catalyst|[無冇] ?news|[無冇]消息"
BASE_YES = r"\bbase\b|consolidat|bouncy ball|\bshelf\b|flat (top|bottom|range|line)|tight range|橫行"
BASE_NO = r"(no|without)( a| any)?( clear)? (base|consolidation|bouncy ball)"
GAP = {"down": r"gap(s|ped|ping)?[ -]?(it )?down|裂口低開", "up": r"gap(s|ped|ping)?[ -]?up|裂口高開",
       "any": r"\bgap|缺口|裂口", "none": r"no gap|without (a )?gap"}
STATUS = {"taken": "he traded it", "missed": "he wanted it or called it a miss, no trade", "rejected": "he looked at it and passed",
          "watched": "on his list, no trade recorded", "hypothetical": "his example, no trade",
          "unclear": "the record does not say whether he traded it", "student_trade": "a student's trade or idea"}
TIMES = {"premarket": (0, 569), "open": (570, 599), "morning": (600, 719), "midday": (720, 839), "afternoon": (840, 1439)}


def tokens(text, query=False):
    out = []
    for m in re.finditer(r"[a-z0-9]+(?:\.[0-9]+)?|[㐀-䶿一-鿿]+", text.lower()):
        w = m[0]
        if w[0] > "⺀":
            if not query or len(w) == 1:
                out += list(w)
            out += [w[i:i + 2] for i in range(len(w) - 1)]
        elif w not in STOP:
            out.append(re.sub(r"(?<=[a-z]{4})(ing|ed|es|s)$", "", w))
    return out


def load(folder):
    def jl(name):
        with open(folder / name, encoding="utf-8") as fh:
            return [json.loads(x) for x in fh if x.strip()]

    setups = json.loads((folder / "Setup_Definitions.json").read_text(encoding="utf-8"))["setups"]
    direction = {s["setup_id"]: s["direction"] for s in setups}
    parent = {s["setup_id"]: s["parent"] for s in setups}

    def sides(ids):
        found = {direction.get(re.sub(r"-M\d+$", "", i)) for i in ids} - {None}
        return {"long", "short"} if "either" in found else found

    docs = []

    def add(rec, rid, kind, text, setup_ids, side, stage=None, status=None, period=None, confidence=None, sub=None):
        docs.append({"id": rid, "type": kind, "sub": sub, "text": text, "rec": rec, "stage": stage, "status": status,
                     "period": period, "confidence": confidence, "side": side,
                     "setups": [re.sub(r"-M\d+$", "", i) for i in setup_ids]})

    for k in jl("Knowledge_Base.jsonl"):
        add(k, k["id"], k["record_type"], k["text_for_search"], k["related_setups"], sides(k["related_setups"]),
            k["decision_stage"], k["status"], "after_freeze" if k["holdout_status"] != "pre_freeze" else "before_freeze", k["confidence"])
    for s in setups:
        text = " ".join([s["name"], *s["aliases"], s["definition"], s["thesis"], *(c["text"] for c in s["mandatory_conditions"]),
                         *s["entry_triggers"], *s["disqualifiers"]])
        add(s, s["setup_id"], "setup", text, [s["setup_id"]], sides([s["setup_id"]]), "S5", confidence=s["confidence"])
    for e in jl("Historical_Examples.jsonl"):
        side = {"long", "short"} if e["side"] == "both" else {e["side"]}
        add(e, e["trade_id"], "example", e["text_for_search"], e["setup_ids"] + e["setup_ids_by_side"], side, status=e["status"],
            period=e["period"], confidence=e["confidence"])
    for c in jl("Counterexamples.jsonl"):
        ids = [i for i in c["limits"] if i.startswith("SET-")]
        dates = re.findall(r"\b(?:EV-[RS]|TRD)-(\d{8})", " ".join(c["evidence_ids"] + c["trade_ids"]))
        add(c, c["id"], "counterexample", c["text_for_search"], ids, sides(ids), sub=c["kind"],
            period=("after_freeze" if max(dates) >= "20251201" else "before_freeze") if dates else None)
    return docs, parent


def evidence(folder, rid):
    """The evidence record or question with this ID, from Evidence_Records.jsonl."""
    path = folder / "Evidence_Records.jsonl"
    if path.exists():
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                if f'"id": "{rid}"' in line[:80]:
                    return json.loads(line)
    return None


def plain(text):
    """Lower case, one space between words, no punctuation at the ends: for comparing quotations."""
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", str(text or "")).lower()).strip(" .,;:!?'\"‘’“”")


def quotation(folder, words, limit):
    """Records whose quotation holds the words, else the nearest ones and the glossary entries about them.
    Each part around '...' must be there, in order."""
    with open(folder / "Evidence_Records.jsonl", encoding="utf-8") as fh:
        records = [r for r in map(json.loads, fh) if r.get("quote")]
    parts = [plain(p) for p in re.split(r"\.{3}|…", words) if plain(p)]
    rx = re.compile(".*?".join(map(re.escape, parts)))
    found = [r for r in records if rx.search(plain(r["quote"]))]
    if found:
        print(f"{len(found)} record(s) hold these words:")
    else:
        print("No recorded quotation holds these words. The records quote selected posts, not every post, so say that you "
              "cannot confirm the quotation. Do not repair it. Nearest records:")
        want = set(tokens(words))
        near = sorted(records, key=lambda r: (-len(want & set(tokens(r["quote"]))) / (1 + len(want)), r["id"]))
        found = [r for r in near[:3] if want & set(tokens(r["quote"]))]
    for r in found[:limit]:
        print(f"{r['id']} [{r['author']} · posted {r['posted_et'][:16].replace('T', ' ')} ET · {r['period']}] \"{short(r['quote'], 400)}\"")
        print(f"  about: {short(r['summary'], 260)}")
    if not found or not rx.search(plain(found[0]["quote"])):
        terms = [d for d in load(folder)[0] if d["type"] == "term" and d["rec"]["limitations"]]
        notes = [Counter(tokens(" ".join(d["rec"]["limitations"]))) for d in terms]
        best = sorted(((sum(1 for w in want if n[w]), -i) for i, n in enumerate(notes)), reverse=True)[:1]
        if best and best[0][0] >= 4:
            d = terms[-best[0][1]]
            print(f"Glossary, may say whose use this is: {d['id']} {d['rec']['title']}\n  {short('; '.join(d['rec']['limitations']), 420)}")


def bm25(docs, query):
    weights = Counter()
    for t in tokens(query, query=True):
        weights[t] = 1.0
    for zh, en in SYNONYMS.items():
        if zh in query:
            for t in tokens(en, query=True):
                weights.setdefault(t, 0.5)
    bags = [Counter(tokens(d["text"] + " " + d["id"])) for d in docs]
    size = [sum(b.values()) for b in bags]
    mean = sum(size) / len(size) if size else 1
    df = {t: sum(t in b for b in bags) for t in weights}
    idf = {t: math.log(1 + (len(docs) - n + 0.5) / (n + 0.5)) for t, n in df.items()}
    scores = [sum(w * idf[t] * b[t] * 2.5 / (b[t] + 1.5 * (0.25 + 0.75 * n / mean)) for t, w in weights.items() if b[t])
              for b, n in zip(bags, size)]
    return sorted((x for x in zip(scores, range(len(docs))) if x[0] > 0), key=lambda x: (-x[0], x[1]))


def wanted(d, a, parent):
    if a.type and a.type not in (d["type"], d["sub"]):
        return False
    if a.setup:
        want = a.setup.upper() if a.setup.upper().startswith("SET-") else "SET-" + a.setup.upper()
        if not any(s == want or parent.get(s) == want for s in d["setups"]):
            return False
    if a.side and a.side not in d["side"]:
        return False
    for key in ("stage", "status", "period", "confidence"):
        value = getattr(a, key)
        if value and str(d[key]).lower() != value.lower():
            return False
    return True


def before_text(e, market=True):
    """What was known before the decision. market=False leaves out the state of the market, which may speak of the index."""
    k = e["known_before"]
    plan = k["plan"] if isinstance(k["plan"], dict) else {}
    parts = [k["selection_rationale"], k["thesis"], *plan.values(), *e["setup_labels_raw"]]
    return " | ".join(str(x) for x in ([k["market_context"], e["text_for_search"]] if market else []) + parts if x).lower()


def own_gap(e):
    """The part of the text that speaks of the stock's gap: clauses about the index or the market are dropped."""
    market = str(e["known_before"]["market_context"] or "").lower()
    clauses = [c for c in re.split(r"[;.|]\s", market) if not re.search(r"\b(spy|qqq|iwm|index|indices|futures|market|stocks|names)\b", c)]
    return " | ".join([before_text(e, market=False), *clauses])


def context(e, a):
    """True, False, or None when the record says nothing about one of the asked points."""
    text = before_text(e)
    has = lambda rx, where=None: re.search(rx, text if where is None else where) is not None
    results = []
    if a.time:
        m = re.search(r"(\d{1,2}):(\d{2})", str(e["time_et"] or ""))
        if a.time in TIMES:
            lo, hi = TIMES[a.time]
        else:
            x = [int(v) if v else None for v in re.fullmatch(r"(\d{1,2})(?::(\d\d))?(?:-(\d{1,2}):(\d\d))?|.*", a.time).groups()]
            if x[0] is None or (x[2] is not None and x[1] is None):
                sys.exit("--time: use premarket, open, morning, midday, afternoon, HH (that hour), HH:MM (15 minutes either "
                         "side) or HH:MM-HH:MM, all US Eastern")
            at = x[0] * 60 + (x[1] or 0)
            lo, hi = (at, x[2] * 60 + x[3]) if x[2] is not None else (at, at + 59) if x[1] is None else (at - 15, at + 15)
        results.append(None if not m else lo <= int(m[1]) * 60 + int(m[2]) <= hi)
    for value, yes, no in ((a.news, NEWS_YES, NEWS_NO), (a.base, BASE_YES, BASE_NO)):
        if value:
            said = "no" if has(no) else "yes" if has(yes) else None
            results.append(None if said is None else said == value)
    if a.gap:
        own = own_gap(e)
        results.append(True if has(GAP[a.gap], own) and (a.gap == "none" or not has(GAP["none"], own)) else
                       False if has(GAP["any"], own) else None)
    if a.daily:
        squash = re.sub(r"[- ]", "", text)
        results.append(None if "daily" not in text else all(w in squash for w in a.daily.lower().replace("-", "").split()))
    if False in results:
        return False
    return None if None in results else True


def public(d, with_outcome):
    """The record as it may be shown."""
    r = dict(d["rec"])
    r.pop("text_for_search", None)
    if d["type"] == "example" and not with_outcome:
        for k in ("execution", "management", "outcome", "hindsight", "status", "confidence_reason", "result_documented",
                  "chart_paths", "message_ids"):
            r.pop(k, None)
        r["charts_withheld"] = len(r.pop("chart_ids", []))
    return r


def short(s, n=300):
    """About n characters. A note on later evidence is kept: without it the line would show the old wording as valid."""
    s = re.sub(r"\s+", " ", s if isinstance(s, str) else json.dumps(s, ensure_ascii=False))
    if len(s) <= n:
        return s
    m = re.search(r"\[(?:Later evidence|State by June 2026):", s)
    if m and m.start() > n // 2:
        note = s[m.start():]
        return f"{s[:n // 2]}… {note if len(note) <= n // 2 + 20 else note[:n // 2 + 20] + '…]'}"
    return s[:n - 1] + "…"


def seen(verdict, strength):
    """Verdict of the later evidence, with the number of trading dates behind it."""
    return verdict + {"strong": ", three or more dates", "some": ", two dates", "thin": ", one date only"}.get(strength, "")


def card(r, parent=None):
    """One setup on one page: what an answer needs. Everything else is in the --json form."""
    def condition(c):
        return f"  {c['id']} (later evidence: {seen(c['later_verdict'], c['later_strength'])}): {short(c['text'], 260)}"

    rows = [condition(c) for c in r["mandatory_conditions"]]
    if not rows and parent:
        rows = [f"  none of its own. Those of the parent {parent['setup_id']} apply:"] + [condition(c) for c in parent["mandatory_conditions"]]
    lines = [f"{r['setup_id']} [setup · {r['direction']} · confidence {r['confidence']} · parent {r['parent'] or '-'}] {r['name']}",
             f"  {short(r['definition'], 420)}", f"  why it should work: {short(r['thesis'], 420)}", "conditions:"]
    lines += rows or ["  none"]
    if r["preferences"]:
        lines += ["preferences, they never fail the setup:"] + [f"  {short(c['id'] + ': ' if c.get('id') else '', 40)}{short(c['text'], 260)}" for c in r["preferences"][:6]]
    for head, key, n in (("trigger", "entry_triggers", 4), ("cancelled by", "invalidation", 4), ("stop", "stop", 3),
                         ("profit taking", "profit_taking", 3), ("ruled out by", "disqualifiers", 8)):
        lines += [f"{head}:"] + ([f"  - {short(x, 240)}" for x in r[key][:n]] or ["  - not documented"])
    lines += ["looks like it, but is not:"] + [f"  - {short(x['separating_feature'] if x['separating_feature'].startswith(x['case']) else x['case'] + ': ' + x['separating_feature'], 260)}"
                                             for x in r["look_alikes"][:4]]
    if r["open_conflicts"]:
        lines += ["open conflicts:"] + [f"  - {c['id']} ({c['status']}): {short(c['conflict'], 160)}" for c in r["open_conflicts"]]
    names = {"success": "worked", "failure": "failed (the setup or the trade; the money result may be unknown)", "missed": "missed"}
    lines += ["cases: " + "; ".join(f"{names[k]}: {', '.join(v[:4])}" for k, v in r["examples"].items() if v),
              f"counts: {short(r['counts'])}", f"page: {r['document']}. All fields: --json"]
    return "\n".join(lines)


def render(d, with_outcome):
    r = public(d, with_outcome)
    if d["type"] == "example":
        head = f"{d['id']} [example · {r['side']} · {r['time_et'] or 'time unknown'} ET · {r['timing_class']} · {r['period']} · {r['confidence']}]"
        guess = f" (by side: {', '.join(r['setup_ids_by_side'])})" if r["setup_ids_by_side"] else ""
        lines = [head, f"  setups: {', '.join(r['setup_ids']) or '-'}{guess} | labels: {', '.join(r['setup_labels_raw']) or '-'}"]
        for k, v in r["known_before"].items():
            v = {a: b for a, b in v.items() if b} if isinstance(v, dict) else v
            if v:
                lines.append(f"  before · {k}: {short(v)}")
        if with_outcome:
            lines += [f"  after · status: {r['status']} ({STATUS.get(r['status'], 'see the record')}) | outcome: {short(r['outcome'])}", f"  after · hindsight: {short(r['hindsight'])}",
                      f"  charts: {', '.join(r['chart_ids']) or '-'}"]
        lines.append(f"  evidence: {', '.join(r['evidence_ids'][:8]) or '-'}")
    elif d["type"] == "counterexample":
        lines = [f"{d['id']} [counterexample · {r['kind']} · recognisable before: {r['recognisable_before']}] limits {', '.join(r['limits']) or '-'}",
                 f"  looked like: {short(r['looked_like'])}", f"  what separated: {short(r['what_separated'])}",
                 f"  evidence: {', '.join((r['evidence_ids'] + r['trade_ids'])[:8]) or '-'} | {r['source_document']}"]
    elif d["type"] == "setup":
        lines = [f"{d['id']} [setup · {r['direction']} · {r['confidence']}] {r['name']}", f"  {short(r['definition'])}"]
        lines += [f"  {c['id']} ({seen(c['later_verdict'], c['later_strength'])}): {short(c['text'], 200)}" for c in r["mandatory_conditions"]]
        if r["open_conflicts"]:
            lines.append("  open conflicts: " + "; ".join(f"{c['id']} {short(c['conflict'], 90)}" for c in r["open_conflicts"]))
        lines.append(f"  {r['document']}")
    else:
        grade = r["status"] or r["confidence"]
        lines = [f"{d['id']} [{d['type']} · {grade} · stage {r['decision_stage']} · {r['holdout_status']}] {r['title']}",
                 f"  {short(r['principle'], 420)}",
                 f"  later: {seen(r['later_evidence']['verdict'], r['later_evidence']['strength'])}. {short(r['later_evidence']['note'], 220)}",
                 *([f"  limits: {short('; '.join(r['limitations']), 260)}"] if r["limitations"] and d["type"] != "contradiction" else []),
                 f"  evidence: {', '.join(r['supporting_evidence_ids'][:8]) or 'none cited'} | counter: {', '.join(r['counterexample_ids'][:5]) or '-'}"]
    return "\n".join(lines)


def main():
    argv = sys.argv[1:]
    if argv and argv[0] not in ("search", "cases", "show", "quote", "-h", "--help"):
        argv = ["search", *argv]
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=("search", "cases", "show", "quote"))
    ap.add_argument("words", nargs="*")
    ap.add_argument("--type", help="principle, setup_condition, contradiction, term, setup, example, counterexample or a counterexample kind")
    ap.add_argument("--setup")
    ap.add_argument("--side", choices=("long", "short"))
    ap.add_argument("--stage", help="S0 to S8, ALL or UNKNOWN")
    ap.add_argument("--status", help="trade status, or for contradictions OPEN, LEANS, SETTLED, EXPLAINED, RESOLVED")
    ap.add_argument("--period", choices=("before_freeze", "after_freeze"))
    ap.add_argument("--confidence", choices=("HIGH", "MEDIUM", "LOW"))
    ap.add_argument("--time")
    ap.add_argument("--news", choices=("yes", "no"))
    ap.add_argument("--daily", help="words that must appear with 'daily', e.g. downtrend, over-extended, support")
    ap.add_argument("--gap", choices=tuple(GAP))
    ap.add_argument("--base", choices=("yes", "no"))
    ap.add_argument("--limit", type=int, default=6)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--with-outcome", action="store_true")
    ap.add_argument("--dir", type=Path, default=DEFAULT_DIR, help="folder with the data files")
    a = ap.parse_intermixed_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if a.command == "quote":
        if not a.words:
            sys.exit("quote: give the words, in quotation marks")
        quotation(a.dir, " ".join(a.words), max(a.limit, 1))
        return 0
    docs, parent = load(a.dir)
    query, silent = " ".join(a.words), 0

    if a.command == "show":
        if not a.words:
            sys.exit("show: give an ID")
        hits = [d for d in docs if d["id"].lower() == a.words[0].lower()]
        if not hits:
            cite = [d["id"] for d in docs if a.words[0] in json.dumps(d["rec"], ensure_ascii=False)]
            found = evidence(a.dir, a.words[0]) if a.words[0].startswith(("EV-", "QA-")) else None
            print(json.dumps(found, ensure_ascii=False, indent=1) if found else f"No record with ID {a.words[0]}.")
            if cite:
                print(f"Cited by: {', '.join(cite[:40])}")
            return 0 if found or cite else 1
        if hits[0]["type"] == "setup" and not a.json:
            up = [d["rec"] for d in docs if d["type"] == "setup" and d["id"] == hits[0]["rec"]["parent"]]
            print(card(hits[0]["rec"], up[0] if up else None))
        elif a.json or a.words[0].upper().startswith(("SET-", "KR-", "CON-", "CX-", "TERM-")):
            for d in hits:
                print(json.dumps(public(d, a.with_outcome), ensure_ascii=False, indent=1))
        else:
            print("\n".join(render(d, a.with_outcome) for d in hits))
        return 0

    pool = [d for d in docs if wanted(d, a, parent)]
    if a.command == "cases":
        pool = [d for d in pool if d["type"] == "example" and not d["rec"]["is_student_trade"]]
        if any((a.time, a.news, a.daily, a.gap, a.base)):
            marks = [(d, context(d["rec"], a)) for d in pool]
            silent = sum(m is None for _, m in marks)
            pool = [d for d, m in marks if m]
    elif not query:
        sys.exit("search: give some words (use 'cases' for a search by context only)")
    if query:
        hits = [(s, pool[i]) for s, i in bm25(pool, query)]
    else:  # decision-time accounts first, then confidence, then newest
        rank = {"posted_live": 0, "told_later": 1, "after_the_fact": 2, "unknown": 3}
        conf = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
        pool.sort(key=lambda d: (d["rec"]["trading_date"] or ""), reverse=True)
        pool.sort(key=lambda d: (rank[d["rec"]["timing_class"]], conf.get(d["confidence"], 3)))
        hits = [(None, d) for d in pool]
    top = hits[:max(a.limit, 0)]
    if a.json:
        print(json.dumps([public(d, a.with_outcome) for _, d in top], ensure_ascii=False, indent=1))
        return 0
    for _, d in top:
        print(render(d, a.with_outcome))
    print(f"-- {len(top)} of {len(hits)} matching records shown.", end="")
    if silent:
        print(f" {silent} trades say nothing about an asked point and are left out (unknown, not 'no').", end="")
    print("" if hits else " No documented record matches: say so, do not fill the gap.")
    return 0


if __name__ == "__main__":
    try:
        code = main()
        sys.stdout.flush()
    except BrokenPipeError:  # the reader, for example `head`, has closed the pipe
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        code = 0
    sys.exit(code)
