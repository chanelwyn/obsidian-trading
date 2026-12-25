#!/usr/bin/env python3
"""Draw the Phase 6 audit sample and write one evidence pack per auditor.

Usage: python3 build_audit_sample.py [--seed 20261224]

Inputs: principles.jsonl (run extract_principles.py first), the setup entries, and the merged training data.
Outputs:
- 06_Validation/Audit_Sample.json: every sampled claim, its stratum and the auditor who checks it (tracked).
- 08_Intermediate/_cache/audit/pack_<A|B|C|CHARTS>.md: the claim next to the ORIGINAL message text it cites
  (git-ignored, rebuildable). Packs never show agent summaries of the evidence or of the charts, so an auditor
  judges the claim against the source rather than against another agent's reading.

Auditor A: all master rules, the decision hierarchy and the reasoning principles (census).
Auditor B: setup entries. Per setup one mandatory-condition bullet, one trigger or stop bullet, and one success
  and one failure example row where they exist.
Auditor C: detailed principles from the other documents (all mandatory conditions and disqualifiers up to a cap,
  then a random draw across documents), numeric claims, contradiction verdicts, and Oliver messages that no
  evidence record cites.
CHARTS: random chart records, stratified by month, for the second chart reader.
"""
import argparse
import json
import random
import re
from collections import defaultdict

from common import DATA, INTERMEDIATE, METHOD, VALIDATION

PACK_DIR = INTERMEDIATE / "_cache" / "audit"
SYNTH = INTERMEDIATE / "Synthesis"
EV_RE = re.compile(r"EV-[RS]-\d{8}-\d{3}-[a-z]")
IMG_RE = re.compile(r"IMG-[0-9a-f]{12}")
NUM_RE = re.compile(r"\b\d+ of (?:the )?\d+\b|\b\d+(?:\.\d+)?%|\bon (?:at least |about )?\d+ (?:trading )?dates\b")
WEAK_CONS = ["CON-043", "CON-103", "CON-122", "CON-140", "CON-217", "CON-230", "CON-261"]
MAX_EV = 6  # evidence records printed per principle; the rest are listed by ID
CENSUS_DOCS = ("Master_Rulebook.md", "Decision_Hierarchy.md", "Discretionary_Reasoning.md")


def jl(path):
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]


class Source:
    """Original messages and record lookups, training split only."""

    def __init__(self):
        self.msg = {m["message_id"]: m for m in jl(DATA / "Messages.jsonl")}
        self.ev = {e["evidence_id"]: e for e in jl(DATA / "Evidence.jsonl")}
        self.img = {c["img_id"]: c for c in jl(DATA / "Chart_Records.jsonl")}

    def message(self, mid):
        m = self.msg.get(mid)
        if not m:
            return f"   [{mid}] NOT FOUND"
        text = (m.get("text") or "").replace("\n", " / ")
        imgs = " ".join(f"<{i}>" for i in m.get("image_ids") or [])
        return f"   [{mid}] {m['posted_hkt'][:16]} HKT (ET {m['posted_et'][:16]} {m['et_phase']}) {m['author']}: {text} {imgs}".rstrip()

    def evidence(self, eid):
        e = self.ev.get(eid)
        if not e:
            return [f"- {eid}: NOT FOUND in Evidence.jsonl"]
        head = (f"- {eid} | coded: trading date {e.get('trading_date')}, {e.get('temporal_class')}, "
                f"{e.get('classification')}/{e.get('confidence')}")
        mids = e.get("message_ids") or []
        more = [f"   (+{len(mids) - 6} more messages: show.py --msg {mids[6]} --context 5)"] if len(mids) > 6 else []
        return [head] + [self.message(m) for m in mids[:6]] + more


def principle_block(p, src):
    out = [f"## {p['kr_id']} · {p['title']}", f"Document: {p['doc']}", f"Statement: {p['statement']}",
           f"Type: {p['type']} | Classification: {p['classification']} | Confidence: {p['confidence']} "
           f"({p.get('confidence_reason')})",
           f"Applies when: {p.get('applies_when')} | Limits: {p.get('limits')}",
           f"Counterexamples text: {p.get('counterexamples_text')}",
           f"Support timing: {p.get('support_timing')} | Period: {p.get('period')}", "Original messages behind the cited evidence:"]
    eids = p.get("evidence_ids") or []
    for eid in eids[:MAX_EV]:
        out += src.evidence(eid)
    if len(eids) > MAX_EV:
        out.append(f"Also cited, not printed ({len(eids) - MAX_EV}): " + ", ".join(eids[MAX_EV:]))
    if p.get("chart_ids"):
        out.append("Charts cited: " + ", ".join(p["chart_ids"]))
    return "\n".join(out)


def setup_claims(rng):
    claims = []
    for f in sorted((METHOD / "Setups").glob("SET-*.md")):
        body = f.read_text(encoding="utf-8")
        sec = {int(m.group(1)): m.group(2) for m in
               re.finditer(r"^## (\d{1,2})\. [^\n]*\n(.*?)(?=^## |\Z)", body, re.M | re.S)}

        def bullets(*nums):
            return [(n, b.strip()) for n in nums for b in re.findall(r"^- .*$", sec.get(n, ""), re.M) if EV_RE.search(b)]

        def rows(n):
            return [(n, r.strip()) for r in re.findall(r"^\|.*\|$", sec.get(n, ""), re.M) if EV_RE.search(r)]

        for stratum, pool in (("mandatory", bullets(9)), ("trigger_or_stop", bullets(11, 13, 14, 18)),
                              ("success_example", rows(20)), ("failure_example", rows(21))):
            if pool:
                n, text = rng.choice(pool)
                claims.append({"claim_id": f"{f.stem}#{n}-{stratum}", "doc": f"02_Methodology/Setups/{f.name}",
                               "section": n, "stratum": stratum, "text": text})
    return claims


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=20261224)
    a = ap.parse_args()
    rng = random.Random(a.seed)
    src = Source()
    principles = jl(SYNTH / "principles.jsonl")
    PACK_DIR.mkdir(parents=True, exist_ok=True)

    # A: census of the documents a reader acts on
    pa = [p for p in principles if p["doc"].endswith(CENSUS_DOCS)]
    pa.sort(key=lambda p: p["kr_id"])

    # B: setup entries
    cb = setup_claims(rng)

    # C: detailed principles
    rest = sorted((p for p in principles if not p["doc"].endswith(CENSUS_DOCS)), key=lambda p: p["kr_id"])
    hard = [p for p in rest if re.match(r"(mandatory|disqualifier)", p["type"] or "", re.I)]
    hard = sorted(rng.sample(hard, min(30, len(hard))), key=lambda p: p["kr_id"])
    chosen = {p["kr_id"] for p in hard}
    by_doc = defaultdict(list)
    for p in rest:
        if p["kr_id"] not in chosen:
            by_doc[p["doc"]].append(p)
    drawn = []
    for doc in sorted(by_doc):
        drawn += rng.sample(by_doc[doc], min(3, len(by_doc[doc])))
    drawn.sort(key=lambda p: p["kr_id"])

    numeric = []
    for f in sorted(METHOD.glob("*.md")) + sorted((METHOD / "Setups").glob("*.md")):
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if NUM_RE.search(line) and not line.startswith("|---"):
                numeric.append({"doc": f"02_Methodology/{f.relative_to(METHOD).as_posix()}", "line": i, "text": line[:900]})
    numeric = sorted(rng.sample(numeric, min(20, len(numeric))), key=lambda n: (n["doc"], n["line"]))

    split_start = json.loads((VALIDATION / "Holdout_Manifest.json").read_text(encoding="utf-8"))["holdout_start_et_date"]
    cited = {m for e in src.ev.values() for m in e.get("message_ids") or []}
    sess = {s["session_id"]: s for s in jl(DATA / "Session_Skeleton.jsonl")}
    held = {m for s in sess.values() if s.get("split") == "holdout" for m in s.get("message_ids") or []}
    uncited = sorted(m["message_id"] for m in src.msg.values()
                     if m["author_role"] == "oliver" and m["message_id"] not in cited and m["message_id"] not in held
                     and m["et_date"] < split_start and len((m.get("text") or "").strip()) >= 12)
    uncited_s = sorted(rng.sample(uncited, min(80, len(uncited))))

    by_month = defaultdict(list)
    for c in src.img.values():
        if c.get("inspected") and not c.get("corrections_applied"):
            by_month[c["batch_id"][:12]].append(c["img_id"])
    charts = []
    months = sorted(by_month)
    while len(charts) < 30 and months:
        for m in list(months):
            pool = by_month[m]
            if not pool:
                months.remove(m)
                continue
            charts.append(pool.pop(rng.randrange(len(pool))))
            if len(charts) == 30:
                break

    sample = {
        "generated_by": "07_Scripts/build_audit_sample.py", "seed": a.seed,
        "population": {"principles": len(principles), "setup_entries": 22, "chart_records": len(src.img),
                       "uncited_oliver_messages_12plus_chars": len(uncited)},
        "A": {"method": "census of master rules, decision hierarchy and reasoning principles", "claims": [p["kr_id"] for p in pa]},
        "B": {"method": "per setup: one mandatory bullet, one trigger/invalidation/stop/disqualifier bullet, one success row, one failure row",
              "claims": [{k: c[k] for k in ("claim_id", "doc", "section", "stratum")} for c in cb]},
        "C": {"method": "up to 30 mandatory conditions and disqualifiers, then 3 random principles per document; 20 numeric lines; "
                        "7 contradiction verdicts flagged as weak; up to 80 uncited Oliver messages",
              "high_impact": [p["kr_id"] for p in hard], "random": [p["kr_id"] for p in drawn],
              "numeric": [{"doc": n["doc"], "line": n["line"]} for n in numeric], "contradictions": WEAK_CONS,
              "uncited_messages": uncited_s},
        "CHARTS": {"method": "round-robin over batch months, records without earlier corrections", "images": sorted(charts)},
    }
    (VALIDATION / "Audit_Sample.json").write_text(json.dumps(sample, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")

    (PACK_DIR / "pack_A.md").write_text("# Audit pack A\n\n" + "\n\n".join(principle_block(p, src) for p in pa) + "\n", encoding="utf-8", newline="\n")
    parts = []
    for c in cb:
        ids = list(dict.fromkeys(EV_RE.findall(c["text"])))
        lines = [f"## {c['claim_id']}", f"Document: {c['doc']} section {c['section']}", f"Claim: {c['text']}",
                 "Original messages behind the cited evidence:"]
        for eid in ids:
            lines += src.evidence(eid)
        for i in dict.fromkeys(IMG_RE.findall(c["text"])):
            lines.append(f"Image {i}: {src.img.get(i, {}).get('path', 'NOT FOUND')}")
        parts.append("\n".join(lines))
    (PACK_DIR / "pack_B.md").write_text("# Audit pack B\n\n" + "\n\n".join(parts) + "\n", encoding="utf-8", newline="\n")
    cons = {c["con_id"]: c for c in jl(SYNTH / "contradictions.jsonl")} if (SYNTH / "contradictions.jsonl").exists() else {}
    out = ["# Audit pack C", "", "# Part 1: high-impact principles", ""]
    out += [principle_block(p, src) + "\n" for p in hard]
    out += ["# Part 2: random principles", ""] + [principle_block(p, src) + "\n" for p in drawn]
    out += ["# Part 3: numeric claims", ""] + [f"- {n['doc']}:{n['line']}: {n['text']}" for n in numeric]
    out += ["", "# Part 4: contradiction verdicts to re-judge", ""]
    out += [json.dumps(cons.get(c, {"con_id": c, "note": "see the document"}), ensure_ascii=False)[:2500] + "\n" for c in WEAK_CONS]
    out += ["# Part 5: Oliver messages no evidence record cites", ""] + [src.message(m).strip() for m in uncited_s]
    (PACK_DIR / "pack_C.md").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    out = ["# Audit pack CHARTS", "", "Open each image before you read its record.", ""]
    for i in sorted(charts):
        c = src.img[i]
        out += [f"## {i}", f"Path: {c['path']}"] + [src.message(m) for m in (c.get("message_ids") or [])[:4]] + [""]
    (PACK_DIR / "pack_CHARTS.md").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print({"A": len(pa), "B": len(cb), "C_high": len(hard), "C_random": len(drawn), "C_numeric": len(numeric),
           "C_uncited": f"{len(uncited_s)} of {len(uncited)}", "charts": len(charts)})
    print({p.name: p.stat().st_size for p in sorted(PACK_DIR.glob("*.md"))})


if __name__ == "__main__":
    main()
