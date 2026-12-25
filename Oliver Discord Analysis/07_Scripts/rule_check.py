#!/usr/bin/env python3
"""Check the frozen rules against the holdout evidence (Holdout_Protocol.md, section 7).

  rule_check.py --prepare DIR   write the working files for the checking agents:
                                EVIDENCE.md (all holdout evidence, by trading date) and RULES_RC1.md to RULES_RC4.md
  rule_check.py                 merge 06_Validation/Rule_Check/RC*.jsonl (and the audit files) into Holdout_Rule_Check.md
  rule_check.py --check         validate the result files and compare the page with a fresh build
  rule_check.py --audit-sample  print the items for the auditor: every 'contradicted' and 'not seen', plus a seeded random draw
  rule_check.py --save-items    write Rule_Check/Items.json (names of all items at the freeze) from the frozen commit

Items are the master rules (KR-0001 ...) and each setup's mandatory conditions (SET-ANTI-M1 ...) as they stood at the
framework freeze. Later edits of the documents do not change them: the texts are read from the frozen Git commit, the
names from Items.json. Only the standard library is used.
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from common import DATA, OUTPUT_DIRNAME, VALIDATION, git, read_json, write_json

RC = VALIDATION / "Rule_Check"
PAGE = VALIDATION / "Holdout_Rule_Check.md"
AUDITS = ("Audit.jsonl", "Audit_Final.jsonl")  # Phase 6 and the final audit (Phase 9)
ITEMS = RC / "Items.json"
VERDICTS = ("supported", "extended", "contradicted", "not_seen")
STRENGTH = ("strong", "some", "thin", "none")
AUDIT_SEED = 20261227
# which agent checks what
RULE_GROUPS = {"RC1": ("KR-0001", "KR-0031"), "RC2": ("KR-0035", "KR-0063"), "RC3": ("KR-0070", "KR-0089")}
RC3_SETUPS = ("SET-DAILY-OVEREXTENDED-TURN", "SET-MULTIDAY-BREAKOUT", "SET-SECOND-DAY-PLAY", "SET-OPENING-DRIVE",
              "SET-OPENING-DRIVE-FAILED", "SET-OPENING-RANGE-BREAK", "SET-RANGE-SCALP")
TIMING = {"PRE_DECISION": "before", "DURING_EXECUTION": "during", "DURING": "during", "POST_OUTCOME": "after",
          "RETROSPECTIVE": "review", "HINDSIGHT": "review"}


INTRO = """---
title: Holdout Rule Check
type: validation
status: final
version: 1.0
phase: 6
date: 2026-12-24
holdout_status: includes_holdout
tags: [oliver-research, validation, holdout]
---
# Holdout Rule Check

The rules were frozen on posts up to 30 November 2025; the last trading day they review is 24 November 2025. This page compares each of them with what Oliver posted from 1 December 2025 to June 2026. The result of the whole evaluation is in [Holdout_Evaluation.md](Holdout_Evaluation.md).

- **Not blind.** The checkers knew the rule before they looked. They were told to ask whether an item would look different if the rule were false.
- **Supported:** he says or does what the rule claims, and nothing goes against its core. **Extended:** the core holds and something new is added. **Contradicted:** the core cannot stand as worded. **Not seen:** nothing bears on it, which is no refutation.
- **Strength** counts US trading dates: strong = three or more, some = two, thin = one.
- Double quotes are his words. IDs lead to `01_Data/Evidence_Holdout.jsonl` and `01_Data/Trades_Holdout.jsonl`.
- Built by `python3 07_Scripts/rule_check.py` from the files in `Rule_Check/`."""


def jl(p):
    with open(p, encoding="utf-8") as fh:
        return [json.loads(x) for x in fh if x.strip()]


def clip(v, n=400):
    if v in (None, "", [], {}):
        return ""
    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 1] + "…"


# ---------------------------------------------------------------- items

def frozen(name):
    """A file of 02_Methodology as it stood at the framework freeze."""
    commit = read_json(VALIDATION / "Framework_Freeze.json")["git_commit"]
    text = git("show", f"{commit}:{OUTPUT_DIRNAME}/02_Methodology/{name}")
    if not text:
        sys.exit(f"rule_check: git cannot show {name} at the frozen commit {commit[:7]} (full clone needed)")
    return text + "\n"


def master_rules():
    t = frozen("Master_Rulebook.md")
    body = t[t.index("## Master rules"):t.index("## Setup map")]
    out = []
    for m in re.finditer(r"(?ms)^### (KR-\d{4}) · (.*?)\n(.*?)(?=^#{2,3} |\Z)", body):
        keep = []
        for part in re.split(r"(?m)^(?=- \*\*)", m[3]):
            h = re.match(r"- \*\*([^:*]+)", part)
            if h and h[1].strip() in ("Statement", "Applies when", "Counterexamples / exceptions"):
                keep.append(part.strip())
        out.append({"item": m[1], "title": m[2].strip(), "text": "\n".join(keep)})
    return out


def setup_conditions():
    tax = json.loads(frozen("setup_taxonomy.json"))
    out = []
    for s in tax["setups"]:
        d = frozen(f"Setups/{s['setup_id']}.md")
        m = re.search(r"(?ms)^## 9\. [^\n]*\n(.*?)(?=^## )", d)
        bullets = [re.sub(r"\s+", " ", b).strip() for b in re.split(r"(?m)^- ", m[1])[1:]] if m else []
        out.append({"setup": s["setup_id"], "name": s["name"], "definition": s["working_definition"],
                    "conditions": [{"item": f"{s['setup_id']}-M{i}", "text": b} for i, b in enumerate(bullets, 1)]})
    return out


def groups():
    rules, sets = master_rules(), setup_conditions()
    res = {g: {"rules": [r for r in rules if a <= r["item"] <= b], "setups": []} for g, (a, b) in RULE_GROUPS.items()}
    res["RC3"]["setups"] = [s for s in sets if s["setup"] in RC3_SETUPS]
    res["RC4"] = {"rules": [], "setups": [s for s in sets if s["setup"] not in RC3_SETUPS]}
    return res


def items(fresh=False):
    if ITEMS.exists() and not fresh:
        return read_json(ITEMS)
    out = {}
    for g, blk in groups().items():
        for r in blk["rules"]:
            out[r["item"]] = {"group": g, "title": r["title"]}
        for s in blk["setups"]:
            for c in s["conditions"]:
                plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", c["text"])
                plain = re.sub(r"\s*\[(?:EXPLICIT|OBSERVED|INFERRED|CONTEXT_DEPENDENT|CONTRADICTED|UNVERIFIED)[^\]]*\].*$", "", plain)
                out[c["item"]] = {"group": g, "title": plain, "setup": s["setup"]}
    return out


# ---------------------------------------------------------------- working files

def evidence_page():
    ev, tr = jl(DATA / "Evidence_Holdout.jsonl"), jl(DATA / "Trades_Holdout.jsonl")
    qa, se = jl(DATA / "QA_Pairs_Holdout.jsonl"), jl(DATA / "Sessions_Holdout.jsonl")
    by = defaultdict(lambda: {"s": [], "t": [], "e": [], "q": []})
    for s in se:
        by[s["trading_date"]]["s"].append(s)
    for t in tr:
        by[t.get("trading_date") or "undated"]["t"].append(t)
    for e in ev:
        by[e.get("trading_date") or "undated"]["e"].append(e)
    for q in qa:
        d = re.search(r"\d{8}", q["qa_id"]).group()
        by[f"room {d[:4]}-{d[4:6]}-{d[6:]} (HKT)"]["q"].append(q)
    out = ["# Holdout evidence, by US trading date", "",
           "Line types: `S` session, `T` trade record, `E` evidence item, `Q` question and answer in the student room. "
           "Evidence IDs are printed without the leading `EV-`. \"Double quotes\" = his exact words, (…) = translation, after the dash = summary. "
           "[before, told later] = something he knew before the trade but wrote down after the session.", ""]
    for d in sorted(by, key=lambda x: (x == "undated", x.startswith("room"), x)):
        b = by[d]
        out.append(f"## {d}")
        for s in b["s"]:
            nt = s.get("no_trade") or {}
            parts = [s["session_id"], "env: " + clip(s.get("market_environment"), 250) if s.get("market_environment") else "",
                     "no trade: " + clip(nt.get("reason"), 200) if nt.get("occurred") else "",
                     "lessons: " + clip("; ".join(map(str, s.get("lessons") or [])), 300) if s.get("lessons") else "",
                     "mistakes: " + clip("; ".join(map(str, s.get("mistakes") or [])), 300) if s.get("mistakes") else ""]
            out.append("S " + " | ".join(p for p in parts if p))
        for t in sorted(b["t"], key=lambda t: t["trade_id"]):
            ex, pl = t.get("execution") or {}, t.get("plan") or {}
            o = t.get("outcome") if isinstance(t.get("outcome"), dict) else {}
            ent = "; ".join(f"{x.get('price')}" + (f" @{x['time_et']}" if x.get("time_et") else "") + (f" ({clip(x.get('reason'), 110)})" if x.get("reason") else "")
                            for x in ex.get("entries") or [] if isinstance(x, dict))
            exi = "; ".join(f"{x.get('price')}" + (f" ({clip(x.get('reason'), 90)})" if x.get("reason") else "") for x in ex.get("exits") or [] if isinstance(x, dict))
            st = ex.get("stop") if isinstance(ex.get("stop"), dict) else {}
            labelled = [("setup", clip(" | ".join(t.get("setup_labels_raw") or []), 120)), ("grade", clip(t.get("grade_raw"), 40)),
                        ("context", clip(t.get("market_context"), 160)), ("why", clip(t.get("selection_rationale"), 180)), ("thesis", clip(t.get("thesis"), 220)),
                        ("plan", clip({k: v for k, v in pl.items() if v}, 240)), ("entry", ent), ("exit", exi), ("stop", clip({k: v for k, v in st.items() if v}, 160)),
                        ("size", clip(ex.get("size_note"), 120)), ("managed", clip(t.get("management"), 200)),
                        ("result", (clip(o.get("result"), 20) + " " + clip(o.get("pnl_note"), 100)).strip() if o.get("result") not in (None, "unknown") else ""),
                        ("mistakes", clip("; ".join(map(str, t.get("mistakes") or [])), 200)), ("lessons", clip("; ".join(map(str, t.get("lessons") or [])), 200))]
            out.append("T " + " | ".join([t["trade_id"], f"{t.get('direction')} {t.get('status')}"] + [f"{k}: {v}" for k, v in labelled if v]))
        for e in sorted(b["e"], key=lambda e: e["evidence_id"]):
            who = "" if e["author_role"] == "oliver" else f"[{e['author_role']}] "
            tag = TIMING.get(e.get("temporal_class"), str(e.get("temporal_class")).lower())
            if e.get("retrospective_account") and tag in ("before", "during"):
                tag += ", told later"
            lab = " {" + clip(", ".join(e["setup_labels_raw"]), 80) + "}" if e.get("setup_labels_raw") else ""
            q = f"\"{clip(e.get('quote'), 320)}\"" if e.get("quote") else ""
            tl = f" ({clip(e.get('translation'), 260)})" if e.get("translation") else ""
            out.append(f"E {e['evidence_id'][3:]} {who}[{tag}; {e.get('classification')}/{e.get('confidence')}] {','.join(e.get('tickers') or [])}{lab}: {q}{tl} — {clip(e.get('summary'), 260)}")
        for q in b["q"]:
            out.append(f"Q {q['qa_id']} answered in {','.join(q['answer_message_ids'])}: asked: {clip(q['question_summary'], 200)} | answered: {clip(q['answer_summary'], 260)}"
                       + (f" | \"{clip(q.get('answer_quote'), 200)}\"" if q.get("answer_quote") else ""))
        out.append("")
    return "\n".join(out)


def prepare(folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    text = evidence_page()
    (folder / "EVIDENCE.md").write_text(text, encoding="utf-8", newline="\n")
    print("EVIDENCE.md:", text.count("\n") + 1, "lines,", len(text), "characters")
    for g, blk in groups().items():
        out = [f"# Items for {g}", ""]
        for r in blk["rules"]:
            out += [f"## {r['item']} · {r['title']}", r["text"], ""]
        for s in blk["setups"]:
            out += [f"## {s['setup']} · {s['name']}", f"Definition: {s['definition']}", ""]
            out += [f"- **{c['item']}**: {c['text']}" for c in s["conditions"]] or ["(no mandatory condition is listed for this setup)"]
            out.append("")
        n = len(blk["rules"]) + sum(len(s["conditions"]) for s in blk["setups"])
        (folder / f"RULES_{g}.md").write_text("\n".join(out), encoding="utf-8", newline="\n")
        print(f"RULES_{g}.md:", len(blk["rules"]), "master rules,", len(blk["setups"]), "setups,", n, "items")


# ---------------------------------------------------------------- merge

def known_ids():
    ids = {e["evidence_id"] for e in jl(DATA / "Evidence_Holdout.jsonl")}
    ids |= {t["trade_id"] for t in jl(DATA / "Trades_Holdout.jsonl")}
    ids |= {q["qa_id"] for q in jl(DATA / "QA_Pairs_Holdout.jsonl")}
    ids |= {c["img_id"] for c in jl(DATA / "Chart_Records_Holdout.jsonl")}
    ids |= {m for m in re.findall(r"\b[RS]-\d{8}-\d{3}\b", (DATA / "Evidence_Holdout.jsonl").read_text(encoding="utf-8"))}
    return ids


def load():
    want, ids, rows, bad = items(), known_ids(), {}, []
    for p in sorted(RC.glob("RC?.jsonl")):
        for r in jl(p):
            it = r.get("item")
            if it not in want:
                bad.append(f"{p.name}: unknown item {it}")
                continue
            if it in rows:
                bad.append(f"{p.name}: {it} twice")
            if r.get("verdict") not in VERDICTS or r.get("strength") not in STRENGTH:
                bad.append(f"{it}: verdict or strength not valid")
            for x in (r.get("support") or []) + (r.get("against") or []):
                if x not in ids:
                    bad.append(f"{it}: {x} is not a holdout record")
            if r.get("verdict") in ("supported", "extended") and not r.get("support"):
                bad.append(f"{it}: {r['verdict']} without support")
            if r.get("verdict") == "contradicted" and not r.get("against"):
                bad.append(f"{it}: contradicted without a counter item")
            rows[it] = r
    bad += [f"{it}: no verdict" for it in want if it not in rows]
    audit = {}
    for name in AUDITS:  # an auditor's verdict and corrected fields replace the first result; the later audit wins
        for a in jl(RC / name) if (RC / name).exists() else []:
            it = a["item"]
            audit[it] = a
            if it not in rows or a.get("verdict") not in VERDICTS or a.get("agree"):
                continue
            first = rows[it].get("first_verdict") or rows[it]["verdict"]
            r = {**rows[it], "verdict": a["verdict"], "corrected": True, **{k: a[k] for k in ("support", "against", "new", "finding", "strength") if a.get(k) is not None}}
            r.pop("first_verdict", None)
            if a["verdict"] != first:
                r["first_verdict"] = first
            rows[it] = r
            bad += [f"{it} (audit): {x} is not a holdout record" for x in (r.get("support") or []) + (r.get("against") or []) if x not in ids]
    return want, rows, audit, bad


def audit_sample():
    """all contradicted and not-seen items, 12 other master rules and 11 other setup conditions"""
    first = {}
    for p in sorted(RC.glob("RC?.jsonl")):
        first.update({r["item"]: r["verdict"] for r in jl(p)})
    rnd = random.Random(AUDIT_SEED)
    out = [i for i, v in first.items() if v in ("contradicted", "not_seen")]
    for prefix, n in (("KR-", 12), ("SET-", 11)):
        out += rnd.sample([i for i, v in first.items() if i.startswith(prefix) and i not in out], n)
    return sorted(out)


def build(want, rows, audit):
    def line(it):
        r = rows[it]
        title = clip(want[it]["title"].replace("|", "/"), 170)
        txt = r["finding"].strip()
        if r.get("new"):
            txt += " **New:** " + r["new"].strip()
        mark = "" if it not in audit else " ✓" + (f" (first: {r['first_verdict'].replace('_', ' ')})" if r.get("first_verdict") else " (corrected)" if r.get("corrected") else "")
        cite = lambda xs: ", ".join(xs) if xs else "–"
        return f"| {it} | {title} | {r['verdict'].replace('_', ' ')}{mark} | {r['strength']} | {txt.replace('|', '/')} | {cite(r.get('support'))} | {cite(r.get('against'))} |"

    head = "| Item | Rule | Verdict | Strength | What the holdout shows | Support | Against |\n|---|---|---|---|---|---|---|"
    mr = [i for i in want if i.startswith("KR-")]
    sc = [i for i in want if i.startswith("SET-")]
    cnt = {n: Counter(rows[i]["verdict"] for i in lst if i in rows) for n, lst in (("Master rules", mr), ("Setup conditions", sc))}
    return head, mr, sc, cnt, line


def page():
    want, rows, audit, bad = load()
    head, mr, sc, cnt, line = build(want, rows, audit)
    out = [INTRO, "", "## Counts", "", "| | Items | Supported | Extended | Contradicted | Not seen |", "|---|---|---|---|---|---|"]
    for n, lst in (("Master rules", mr), ("Setup conditions", sc)):
        out.append(f"| {n} | {len(lst)} | " + " | ".join(str(cnt[n][v]) for v in VERDICTS) + " |")
    changed = [i for i in audit if rows.get(i, {}).get("first_verdict")]
    fixed = [i for i in audit if rows.get(i, {}).get("corrected") and i not in changed]
    each = [len(jl(RC / n)) if (RC / n).exists() else 0 for n in AUDITS]
    out += ["", f"Independent auditors re-checked {len(audit)} items (marked ✓) against the original messages: {each[0]} in Phase 6 and {each[1]} in the final audit, some of them twice. "
            f"The final verdict differs from the first one in {len(changed)} items, and details were corrected in {len(fixed)} more." if audit else
            "No auditor re-check has been recorded yet.", "", "## Master rules", "", head] + [line(i) for i in mr if i in rows]
    out += ["", "## Mandatory conditions of the setups", ""]
    for s in dict.fromkeys(want[i]["setup"] for i in sc):
        lst = [i for i in sc if want[i]["setup"] == s and i in rows]
        out += [f"### [{s}](../02_Methodology/Setups/{s}.md)", "", head] + [line(i) for i in lst] + [""]
    news = [n for p in sorted(RC.glob("RC?_new.jsonl")) for n in jl(p)]
    if news:
        out += ["## Seen in the holdout, not covered by the rules", "", "| What | Closest rule | Evidence |", "|---|---|---|"]
        out += [f"| {n['what'].replace('|', '/')} | {n.get('closest_rule') or '–'} | {', '.join(n['ids'])} |" for n in news] + [""]
    return "\n".join(out).rstrip() + "\n", bad, cnt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prepare")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--audit-sample", action="store_true")
    ap.add_argument("--save-items", action="store_true")
    a = ap.parse_args()
    if a.save_items:
        write_json(ITEMS, items(fresh=True))
        return 0
    if a.audit_sample:
        print("\n".join(audit_sample()))
        return 0
    if a.prepare:
        prepare(a.prepare)
        return 0
    text, bad, cnt = page()
    for b in bad:
        print("PROBLEM", b)
    print({k: dict(v) for k, v in cnt.items()})
    if a.check:
        same = PAGE.exists() and PAGE.read_text(encoding="utf-8") == text
        print("Holdout_Rule_Check.md", "matches a fresh build" if same else "DIFFERS from a fresh build")
        return 0 if same and not bad else 1
    PAGE.write_text(text, encoding="utf-8", newline="\n")
    print("wrote", PAGE.name, "| problems:", len(bad))
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
