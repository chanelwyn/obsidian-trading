#!/usr/bin/env python3
"""Draw the final audit sample (Phase 9) from everything written after the framework freeze.

Usage: python3 build_final_audit_sample.py [--seed 20261225]

Phase 6 audited the Phase 5 documents (build_audit_sample.py). This draw covers what came later. Both splits are
used, because the holdout has been opened and its evaluation is recorded.
Outputs:
- 06_Validation/Audit_Sample_Final.json: every sampled claim and the auditor who checks it (tracked).
- 08_Intermediate/_cache/audit/pack_<D|E|F|V>.md: the claim next to the ORIGINAL messages it cites (git-ignored).

Auditor D, method after the freeze: all later principles (KR-1300 on), all contradictions written or settled after
  the freeze, random leaning verdicts, random "Later evidence" lines, random rule-check verdicts "supported".
Auditor E, teaching material: random replay keys, drill keys and look-alike pairs, and random lines that cite a rule.
Auditor F, assistant data: random trades by status and result, counterexamples by kind, claims from the two
  comparisons by verdict, and setup conditions.
Reviewer V, pictures: random entries of the visual library by kind; the reviewer opens each picture.
"""
import argparse
import json
import random
import re
from collections import defaultdict

from build_audit_sample import EV_RE, IMG_RE, PACK_DIR, SYNTH, Source, jl, principle_block
from common import ASSISTANT, DATA, INTERMEDIATE, MASTERY, METHOD, VALIDATION

MSG_RE = re.compile(r"(?<![\w-])[RS]-\d{8}-\d{3}\b")
TRD_RE = re.compile(r"\bTRD-\d{8}-[A-Z0-9.]+-\d{2}\b")
RULE_RE = re.compile(r"\b(?:KR-\d{4}|SET-[A-Z][A-Z-]+[A-Z])\b")


class BothSplits(Source):
    def __init__(self):
        super().__init__()
        self.ev.update({e["evidence_id"]: e for e in jl(DATA / "Evidence_Holdout.jsonl")})
        self.img.update({c["img_id"]: c for c in jl(DATA / "Chart_Records_Holdout.jsonl")})

    def originals(self, text, limit=8):
        """The original messages behind every evidence and message ID in a text."""
        out = []
        for eid in list(dict.fromkeys(EV_RE.findall(text)))[:limit]:
            out += self.evidence(eid)
        plain = EV_RE.sub("", text)
        out += [self.message(m) for m in list(dict.fromkeys(MSG_RE.findall(plain)))[:limit]]
        return out or ["   (no message ID in the text: find the source with show.py or query.py)"]

    def pictures(self, text, limit=6):
        return [f"Image {i}: {self.img.get(i, {}).get('path', 'NOT FOUND')}"
                for i in list(dict.fromkeys(IMG_RE.findall(text)))[:limit]]


def spread(rng, items, key, total):
    """A random draw that goes round the groups, so that small groups are represented."""
    groups = defaultdict(list)
    for x in items:
        groups[key(x)].append(x)
    for g in groups.values():
        rng.shuffle(g)
    out = []
    while len(out) < total and any(groups.values()):
        for k in sorted(groups, key=str):
            if groups[k] and len(out) < total:
                out.append(groups[k].pop())
    return out


def dump(record, drop=()):
    return json.dumps({k: v for k, v in record.items() if k not in drop and v not in (None, "", [], {})}, ensure_ascii=False)


def lines_with_rules(folder, names, rng, total):
    pool = []
    for name in names:
        for i, line in enumerate((folder / name).read_text(encoding="utf-8").splitlines(), 1):
            if RULE_RE.search(line) and len(line) > 60 and not line.startswith(("#", "|---")):
                pool.append({"claim_id": f"{name}:{i}", "doc": name, "text": line})
    return spread(rng, pool, lambda x: x["doc"], total)


def pack_d(rng, src, principles):
    later = sorted((p for p in principles if p["kr_id"] >= "KR-1300"), key=lambda p: p["kr_id"])
    out = ["# Audit pack D: the method after the freeze", "", "# Part 1: later principles (all)", ""]
    out += [principle_block(p, src) + "\n" for p in later]
    cons = [r for r in jl(ASSISTANT / "Knowledge_Base.jsonl") if r["record_type"] == "contradiction"]
    new = [c for c in cons if c["id"] >= "CON-400" or c["status"] == "SETTLED"]
    leans = rng.sample(sorted((c for c in cons if c["status"] == "LEANS"), key=lambda c: c["id"]), 8)
    out += ["# Part 2: contradictions written or settled after the freeze (all), and 8 leaning verdicts", ""]
    for c in sorted(new, key=lambda c: c["id"]) + sorted(leans, key=lambda c: c["id"]):
        text = dump(c, ("text_for_search", "source_revision", "framework_commit"))
        out += [f"## {c['id']} · {c['status']} · {c['title']}", text[:2600]] + src.originals(text) + [""]
    pool = []
    for f in sorted(METHOD.glob("*.md")) + sorted((METHOD / "Setups").glob("*.md")):
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if "**Later evidence:**" in line and EV_RE.search(line):
                pool.append({"claim_id": f"{f.name}:{i}", "doc": f"02_Methodology/{f.relative_to(METHOD).as_posix()}", "text": line})
    lines = sorted(spread(rng, pool, lambda x: x["doc"], 18), key=lambda x: x["claim_id"])
    out += ["# Part 3: random ‘Later evidence’ lines", ""]
    for x in lines:
        out += [f"## {x['claim_id']}", f"Document: {x['doc']}", f"Claim: {x['text']}"] + src.originals(x["text"], 5) + [""]
    items = json.loads((VALIDATION / "Rule_Check" / "Items.json").read_text(encoding="utf-8"))
    checked = {a["item"] for a in jl(VALIDATION / "Rule_Check" / "Audit.jsonl")}
    rows = [r for n in "1234" for r in jl(VALIDATION / "Rule_Check" / f"RC{n}.jsonl")
            if r["verdict"] == "supported" and r["item"] not in checked]
    rows = sorted(rng.sample(rows, min(14, len(rows))), key=lambda r: r["item"])
    out += ["# Part 4: rule-check verdicts ‘supported’ that nobody has checked again", ""]
    for r in rows:
        text = dump(r)
        out += [f"## RC {r['item']}", "Rule: " + json.dumps(items.get(r["item"], {}), ensure_ascii=False)[:900], f"Verdict: {text}"]
        out += src.originals(text, 6) + [""]
    sample = {"principles": [p["kr_id"] for p in later], "contradictions": [c["id"] for c in new], "leaning": [c["id"] for c in leans],
              "later_lines": [x["claim_id"] for x in lines], "rule_check": [r["item"] for r in rows]}
    return out, sample


def pack_e(rng, src):
    drills = INTERMEDIATE / "Drills"
    key = json.loads((VALIDATION / "Blind_Test" / "Answer_Key.json").read_text(encoding="utf-8"))["cases"]
    notes = {x["id"]: x for f in ("P8-KEYS-1.jsonl", "P8-KEYS-2.jsonl") for x in jl(drills / f)}
    cases = sorted(rng.sample(sorted(notes), 11))
    out = ["# Audit pack E: teaching material", "", "# Part 1: replay keys", ""]
    for c in cases:
        text = dump(notes[c])
        out += [f"## {c}", "Key: " + dump(key[c]), "Notes: " + text] + src.originals(text, 14)
        out += src.pictures(" ".join(notes[c].get("chart_ids") or [])) + [""]
    cards = sorted(rng.sample(jl(drills / "P8-DRILL-1.jsonl"), 8), key=lambda d: d["id"])
    out += ["# Part 2: setup drill", ""]
    for d in cards:
        text = dump(d, ("masks", "crop"))
        out += [f"## {d['id']}", text] + src.originals(text) + src.pictures(d["img_id"]) + [""]
    pairs = sorted(rng.sample(jl(drills / "P8-DRILL-2.jsonl"), 5), key=lambda p: p["pair"])
    out += ["# Part 3: look-alike pairs", ""]
    for p in pairs:
        for s in "ab":
            p[s].pop("masks", None)
            p[s].pop("crop", None)
        text = dump(p)
        out += [f"## {p['pair']}", text] + src.originals(text, 10) + src.pictures(text) + [""]
    lines = lines_with_rules(MASTERY, ["Common_Mistakes.md", "Decision_Trees.md", "PreMarket_Checklist.md", "Live_Trading_Checklist.md",
                                       "Curriculum.md", "PostMarket_Review.md"], rng, 24)
    out += ["# Part 4: lines that cite a rule. Does the line say what the rule says, at the same strength?", ""]
    for x in sorted(lines, key=lambda x: x["claim_id"]):
        out += [f"- **{x['claim_id']}** {x['text']}"]
    return out, {"cases": cases, "drill": [d["id"] for d in cards], "pairs": [p["pair"] for p in pairs],
                 "lines": sorted(x["claim_id"] for x in lines)}


def pack_f(rng, src):
    trades = spread(rng, jl(ASSISTANT / "Historical_Examples.jsonl"), lambda t: (t["status"], t["outcome"]["result"]), 26)
    counter = spread(rng, [c for c in jl(ASSISTANT / "Counterexamples.jsonl") if c["kind"] != "compared_pair"], lambda c: c["kind"], 18)
    out = ["# Audit pack F: assistant data and comparisons", "", "# Part 1: trades (Historical_Examples.jsonl)", ""]
    drop = ("text_for_search", "chart_paths", "setup_ids_by_side", "period", "is_student_trade")
    for t in sorted(trades, key=lambda t: t["trade_id"]):
        out += [f"## {t['trade_id']}", dump(t, drop)]
        out += [src.message(m) for m in (t["message_ids"] or [])[:10]] + src.pictures(" ".join(t["chart_ids"] or []), 3) + [""]
    out += ["# Part 2: counterexamples. Does the case really limit the rule or resemble the setup?", ""]
    for c in sorted(counter, key=lambda c: c["id"]):
        text = dump(c, ("text_for_search",))
        out += [f"## {c['id']} · {c['kind']}", text] + src.originals(text, 5) + [""]
    claims = []
    for n in "12":
        claims += [dict(r, id=f"CMP-{n}#{r['n']}") for r in jl(INTERMEDIATE / "Comparison" / f"CMP-{n}.jsonl")]
    claims = spread(rng, claims, lambda r: (r["id"][:5], r["verdict"]), 24)
    out += ["# Part 3: comparison verdicts. Is the verdict on the other document fair?", ""]
    for r in sorted(claims, key=lambda r: r["id"]):
        text = dump(r, ("n",))
        out += [f"## {r['id']}", text] + src.originals(text, 5) + [""]
    conds = []
    setups = json.loads((ASSISTANT / "Setup_Definitions.json").read_text(encoding="utf-8"))["setups"]
    for s in setups:
        conds += [dict(c, setup=s["setup_id"]) for c in s["mandatory_conditions"]]
    conds = spread(rng, conds, lambda c: c["setup"], 16)
    out += ["# Part 4: setup conditions (Setup_Definitions.json) against the setup page", ""]
    for c in conds:
        out += [f"- **{c.get('id')}** ({c['setup']}): {dump(c, ('id', 'setup'))[:900]}"]
    return out, {"trades": sorted(t["trade_id"] for t in trades), "counterexamples": sorted(c["id"] for c in counter),
                 "comparison": sorted(r["id"] for r in claims), "conditions": [c.get("id") for c in conds]}


def pack_v(rng, src):
    picks = [p for n in "12" for p in jl(INTERMEDIATE / "Visual_Library" / f"P8-LIB-{n}_picks.jsonl")]
    picks = spread(rng, picks, lambda p: p["kind"], 36)
    out = ["# Audit pack V: the visual library", "", "Open each picture before you read its note. Paths are relative to the repository root.", ""]
    for n, p in enumerate(sorted(picks, key=lambda p: (p["img_id"], p["setup_id"])), 1):
        out += [f"## V{n:02d} · {p['img_id']} · {p['setup_id']} · {p['kind']}", f"Path: {src.img[p['img_id']]['path']}",
                "Note: " + dump(p, ("img_id", "setup_id", "kind", "inspected"))]
        out += src.originals(" ".join(p.get("evidence_ids") or []), 4) + [""]
    return out, [f"{p['img_id']}/{p['setup_id']}/{p['kind']}" for p in picks]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=20261225)
    a = ap.parse_args()
    src = BothSplits()
    PACK_DIR.mkdir(parents=True, exist_ok=True)
    sample = {"generated_by": "07_Scripts/build_final_audit_sample.py", "seed": a.seed}
    for name, make in (("D", lambda r: pack_d(r, src, jl(SYNTH / "principles.jsonl"))), ("E", lambda r: pack_e(r, src)),
                       ("F", lambda r: pack_f(r, src)), ("V", lambda r: pack_v(r, src))):
        out, sample[name] = make(random.Random(f"{a.seed}-{name}"))
        path = PACK_DIR / f"pack_{name}.md"
        path.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
        n = len(sample[name]) if isinstance(sample[name], list) else sum(len(v) for v in sample[name].values())
        print(f"pack {name}: {n} claims, {path.stat().st_size:,} bytes")
    (VALIDATION / "Audit_Sample_Final.json").write_text(json.dumps(sample, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
