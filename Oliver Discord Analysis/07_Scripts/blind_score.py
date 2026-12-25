#!/usr/bin/env python3
"""Score the blind test.

  blind_score.py --judge-sheet DIR   write the anonymised sheet for the judges (reader labels shuffled per case)
  blind_score.py                     compute all measures and write 06_Validation/Blind_Test/Scores.json
                                     and Found_Later.json (the same marks without the cases doubted after the test)
  blind_score.py --check             recompute and compare with the committed files

Side and action are scored by rule from Answer_Key.json. Trigger, stop, reasoning and the family of
setups named in free words come from the judges' files (Judge_1.jsonl, Judge_2.jsonl).
Only the standard library is used.
"""
import argparse
import json
import math
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BT = ROOT / "06_Validation" / "Blind_Test"
READERS = ("E1", "E2", "E3")
SEED = 20261226
FAMILIES = ("reversal", "continuation_break", "multi_day", "continuation_pullback", "opening", "range")
EDGE = {"C09", "C10", "C15"}
CROSS = {"C16", "C25", "C29"}
RECOGNISED = {"C12", "C14", "C22", "C32"}
# Faults found after the scores were recorded, while the learning sets were built and audited (Holdout_Evaluation.md).
FOUND_LATER = {"the last bar shown already holds part of his move": {"C03", "C05", "C06", "C11", "C16"},
               "a statement in the packet or the key is in doubt": {"C24", "C26", "C27", "C34"},
               "the facts shown or his own words support the key only weakly":
                   {"C01", "C14", "C15", "C16", "C19", "C20", "C25", "C28", "C31"}}


def load():
    key = json.loads((BT / "Answer_Key.json").read_text(encoding="utf-8"))["cases"]
    ans = {}
    for r in READERS:
        rows = [json.loads(x) for x in (BT / "Answers" / f"{r}.jsonl").read_text(encoding="utf-8").splitlines() if x]
        ans[r] = {a["case"]: a for a in rows}
    tax = json.loads((ROOT / "02_Methodology" / "setup_taxonomy.json").read_text(encoding="utf-8"))
    setups = {s["setup_id"]: s for s in tax["setups"]}
    return key, ans, setups


def wilson(k, n, z=1.959964):
    if not n:
        return None
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return [round((c - h) / d, 3), round((c + h) / d, 3)]


def rate(marks):
    """marks: list of True / False / None (None = abstained)"""
    m = [x for x in marks if x is not None]
    k = sum(m)
    return {"agree": k, "answered": len(m), "of": len(marks), "share": round(k / len(m), 3) if m else None,
            "wilson95": wilson(k, len(m))}


def sign_test(a, b):
    """exact two-sided sign test on the pairs in which exactly one of the two readers agrees"""
    pos = sum(1 for x, y in zip(a, b) if x is True and y is False)
    neg = sum(1 for x, y in zip(a, b) if x is False and y is True)
    n = pos + neg
    p = 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(pos, neg) + 1)) / 2 ** n)
    return {"only_first_agrees": pos, "only_second_agrees": neg, "p_two_sided": round(p, 4)}


def ok_side(k, value):
    return value in ("long", "short") if k["side"] == "both" else value == k["side"]


def ok_action(k, value):
    return value in ("wait", "avoid") if k["expected_action"] == "wait_or_avoid" else value == k["expected_action"]


def abst(a, f):
    v = (a.get("abstain") or {}).get(f)
    return v is True or str(v).lower() in ("true", "yes")


def marks(key, ans, r):
    out = {"side": [], "action": [], "both": []}
    for c in sorted(key):
        a = ans[r][c]
        s = None if abst(a, "side") else ok_side(key[c], a["side"])
        t = None if abst(a, "action") else ok_action(key[c], a["action"])
        out["side"].append(s)
        out["action"].append(t)
        out["both"].append(None if s is None or t is None else (s and t))
    return out


def labels():
    """per case: which letter stands for which reader"""
    rnd = random.Random(SEED)
    res = {}
    for n in range(1, 35):
        order = list(READERS)
        rnd.shuffle(order)
        res[f"C{n:02d}"] = dict(zip("XYZ", order))
    return res


def scrub(text, setups):
    if text is None:
        return None
    t = str(text)
    t = re.sub(r"SET-[A-Z0-9-]+", lambda m: setups[m.group()]["name"].split(" (")[0].lower() if m.group() in setups else "a setup", t)
    t = re.sub(r"\(?\b(?:MR|DH|NT|EL|XL|TM|RM|SS|MC|PSY|EX|KR|CON|CC)-?\d+(?:\.\d+)*[a-z]?\b(?:\s*,\s*(?:MR|DH|NT|EL|XL|TM|RM|SS|MC|PSY|EX|KR|CON|CC)-?\d+(?:\.\d+)*[a-z]?)*\)?", "", t)
    t = re.sub(r"(?i)\b(the )?(framework|rulebook|master rule|rule)s?\b", "it", t)
    return re.sub(r"\s{2,}", " ", t).strip()


def judge_sheet(out):
    key, ans, setups = load()
    lab = labels()
    rows = []
    for c in sorted(key):
        k = key[c]
        row = {"case": c, "oliver": {x: k[x] for x in ("side", "expected_action", "setup_words", "trigger", "waiting_for", "stop", "reasons")}, "answers": {}}
        for letter, r in lab[c].items():
            a = ans[r][c]
            row["answers"][letter] = {x: scrub(a.get(x), setups) for x in
                                      ("side", "action", "waiting_for", "setup_1", "setup_2", "trigger", "stop", "reasoning")}
        rows.append(row)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "SHEET.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8", newline="\n")
    print("judge sheet:", len(rows), "cases,", 3 * len(rows), "answers ->", out / "SHEET.jsonl")


def compute():
    key, ans, setups = load()
    cases = sorted(key)
    res = {"cases": len(cases), "readers": {}, "baselines": {}, "comparisons": {}, "confidence": {}, "by_group": {}, "sensitivity": {}}
    mk = {r: marks(key, ans, r) for r in READERS}
    for r in READERS:
        res["readers"][r] = {m: rate(mk[r][m]) for m in ("side", "action", "both")}
    for name, f in (("always long", lambda k: ok_side(k, "long")), ("always short", lambda k: ok_side(k, "short"))):
        res["baselines"][name + " (side)"] = rate([f(key[c]) for c in cases])
    for name in ("act", "wait"):
        res["baselines"][f"always {name} (action)"] = rate([ok_action(key[c], name) for c in cases])
    # setups
    top = max((s for s in setups.values()), key=lambda s: s["trade_count"])
    res["baselines"]["most common training setup"] = {"setup": top["setup_id"], "family": top["family"], "trades": top["trade_count"],
        "strict": rate([key[c]["family_primary"] == top["family"] for c in cases]),
        "wide": rate([top["family"] in key[c]["families_accepted"] for c in cases])}
    judges = []
    lab = labels()
    for n in (1, 2):
        p = BT / f"Judge_{n}.jsonl"
        if p.exists():
            judges.append({x["case"]: x["scores"] for x in map(json.loads, filter(None, p.read_text(encoding="utf-8").splitlines()))})
    fam = {r: {} for r in READERS}
    for c in cases:
        for letter, r in lab[c].items():
            a = ans[r][c]
            f1 = []
            for i in ("setup_1", "setup_2"):
                v = a.get(i)
                if v in setups:
                    f1.append(setups[v]["family"])
                elif judges:
                    votes = [j[c][letter].get("family_" + i[-1]) for j in judges]
                    f1.append(votes[0] if len(set(votes)) == 1 else votes[0] + "|" + votes[1] if all(votes) else votes[0])
                else:
                    f1.append(None)
            fam[r][c] = f1
    if judges:
        def fam_ok(value, wanted):
            return any(v in wanted for v in str(value).split("|"))
        smk = {}
        for r in READERS:
            st, wd, sec, exact = [], [], [], []
            for c in cases:
                k = key[c]
                a = ans[r][c]
                if abst(a, "setup"):
                    st.append(None); wd.append(None); sec.append(None); exact.append(None)
                    continue
                st.append(fam_ok(fam[r][c][0], [k["family_primary"]]))
                wd.append(fam_ok(fam[r][c][0], k["families_accepted"]))
                sec.append(any(fam_ok(x, k["families_accepted"]) for x in fam[r][c]))
                exact.append(a["setup_1"] in k["setups_accepted"] if a["setup_1"] in setups else None)
            smk[r] = {"strict": st, "wide": wd}
            res["readers"][r]["setup_family_strict"] = rate(st)
            res["readers"][r]["setup_family_wide"] = rate(wd)
            res["readers"][r]["setup_family_first_or_second_wide"] = rate(sec)
            if r != "E3":
                res["readers"][r]["setup_exact_id"] = rate(exact)
        res["judged"] = {}
        for r in READERS:
            blk = {}
            for m, top_mark in (("trigger", 2), ("stop", 2), ("reasoning", 3)):
                per = []
                for j in judges:
                    v = [j[c][letter].get(m) for c in cases for letter, rr in lab[c].items() if rr == r]
                    v = [x for x in v if x is not None]
                    per.append({"n": len(v), "mean": round(sum(v) / len(v), 2) if v else None, "full_marks": sum(1 for x in v if x == top_mark)})
                blk[m] = {"scale": f"0-{top_mark}", "judges": per}
            res["judged"][r] = blk
        if len(judges) == 2:
            agr = {}
            for m in ("trigger", "stop", "reasoning"):
                pairs = [(judges[0][c][l].get(m), judges[1][c][l].get(m)) for c in cases for l in "XYZ"]
                pairs = [(x, y) for x, y in pairs if x is not None and y is not None]
                agr[m] = {"pairs": len(pairs), "same": sum(x == y for x, y in pairs), "within_1": sum(abs(x - y) <= 1 for x, y in pairs)}
            fm = [(judges[0][c][l].get("family_1"), judges[1][c][l].get("family_1")) for c in cases for l in "XYZ"]
            agr["family_1"] = {"pairs": len(fm), "same": sum(x == y for x, y in fm)}
            res["judge_agreement"] = agr
        res["comparisons"]["E2 vs E3 setup family (wide)"] = sign_test(smk["E2"]["wide"], smk["E3"]["wide"])
        # mean of the judges per case, compared case by case (ties drop out, as in every sign test)
        mean = {m: {r: {} for r in READERS} for m in ("trigger", "reasoning")}
        for c in cases:
            for letter, r in lab[c].items():
                for m in mean:
                    v = [j[c][letter].get(m) for j in judges]
                    v = [x for x in v if x is not None]
                    mean[m][r][c] = sum(v) / len(v) if v else None
        for m, by in mean.items():
            for a, b in (("E2", "E3"), ("E1", "E3")):
                both = [(by[a][c], by[b][c]) for c in cases if by[a][c] is not None and by[b][c] is not None]
                res["comparisons"][f"{a} vs {b} {m} mark"] = sign_test([x > y for x, y in both], [y > x for x, y in both])
        res["judged_where_side_agrees"] = {
            r: {m: {"n": len(v), "mean": round(sum(v) / len(v), 2)} for m in mean
                for v in [[mean[m][r][c] for i, c in enumerate(cases) if mk[r]["side"][i] and mean[m][r][c] is not None]]} for r in READERS}
    for a, b in (("E2", "E3"), ("E1", "E3"), ("E1", "E2")):
        for m in ("side", "action", "both"):
            res["comparisons"][f"{a} vs {b} {m}"] = sign_test(mk[a][m], mk[b][m])
    for r in READERS:
        blk = {}
        for m in ("side", "action"):
            hi, lo = [], []
            for c, x in zip(cases, mk[r][m]):
                if x is not None:
                    (hi if float(ans[r][c]["conf_" + m] or 0) >= 70 else lo).append(x)
            blk[m] = {"confidence 70 or more": rate(hi), "below 70": rate(lo)}
        res["confidence"][r] = blk
    groups = {"at the trigger": lambda k: k["moment"] == "trigger", "before the trigger": lambda k: k["moment"] != "trigger",
              "taken long": lambda k: k["group"] == "taken_long", "taken short": lambda k: k["group"] == "taken_short", "not taken": lambda k: k["group"] == "not_taken",
              "expected act": lambda k: k["expected_action"] == "act", "expected wait or avoid": lambda k: k["expected_action"] != "act"}
    for g, f in groups.items():
        idx = [i for i, c in enumerate(cases) if f(key[c])]
        res["by_group"][g] = {"cases": len(idx), **{r: {m: rate([mk[r][m][i] for i in idx]) for m in ("side", "action")} for r in READERS}}
    drops = {"without the edge traces": EDGE, "without the cross-case hints": CROSS, "without the recognised stocks": RECOGNISED, "without all of these": EDGE | CROSS | RECOGNISED}
    for g, d in drops.items():
        idx = [i for i, c in enumerate(cases) if c not in d]
        res["sensitivity"][g] = {"cases": len(idx), **{r: {m: rate([mk[r][m][i] for i in idx]) for m in ("side", "action")} for r in READERS},
                                 "E2 vs E3 side": sign_test([mk["E2"]["side"][i] for i in idx], [mk["E3"]["side"][i] for i in idx])}
    stated = [c for c in cases if key[c].get("grade")]
    res["grade"] = {"cases with a stated grade": {c: key[c]["grade"] for c in stated},
                    **{r: {c: ans[r][c].get("grade") for c in stated} for r in READERS}}
    res["per_case"] = {c: {"key_side": key[c]["side"], "key_action": key[c]["expected_action"], "key_family": key[c]["family_primary"],
                           **{r: {"side": ans[r][c]["side"], "side_ok": mk[r]["side"][i], "action": ans[r][c]["action"], "action_ok": mk[r]["action"][i],
                                  "setup": ans[r][c]["setup_1"], "family": fam[r][c][0]} for r in READERS}} for i, c in enumerate(cases)}
    return res


def found_later():
    """Side and action again without the cases in FOUND_LATER. Scores.json, the record of the test, stays as it was."""
    key, ans, _ = load()
    mk, cases = {r: marks(key, ans, r) for r in READERS}, sorted(key)
    out = {"note": "Added after the test. Answers, key and Scores.json are unchanged.", "without": {}}
    for name, drop in {**FOUND_LATER, "all of these": set().union(*FOUND_LATER.values())}.items():
        idx = [i for i, c in enumerate(cases) if c not in drop]
        out["without"][name] = {"left_out": sorted(drop), "cases": len(idx),
                                **{r: {m: rate([mk[r][m][i] for i in idx]) for m in ("side", "action")} for r in READERS}}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--judge-sheet")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.judge_sheet:
        return judge_sheet(a.judge_sheet)
    res = compute()
    files = {BT / name: json.dumps(data, ensure_ascii=False, indent=1) + "\n"
             for name, data in (("Scores.json", res), ("Found_Later.json", found_later()))}
    if a.check:
        same = {p.name: p.exists() and p.read_text(encoding="utf-8") == text for p, text in files.items()}
        for name, ok in same.items():
            print(name, "matches a fresh calculation" if ok else "DIFFERS from a fresh calculation")
        return 0 if all(same.values()) else 1
    for p, text in files.items():
        p.write_text(text, encoding="utf-8", newline="\n")
    for r in READERS:
        print(r, {m: (v["agree"], v["answered"], v["wilson95"]) for m, v in res["readers"][r].items()})
    print({k: (v.get("agree"), v.get("answered")) if "agree" in v else (v["strict"]["agree"], v["wide"]["agree"]) for k, v in res["baselines"].items()})
    for k, v in res["comparisons"].items():
        print(k, v)
    return 0


if __name__ == "__main__":
    sys.exit(main())
