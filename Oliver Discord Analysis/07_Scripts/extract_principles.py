#!/usr/bin/env python3
"""Parse principle (KR-) and contradiction (CON-) blocks from the methodology documents.

Writes rebuildable working files to 08_Intermediate/Synthesis/ (git-ignored):
  principles.jsonl          one object per KR block (fields parsed from the block)
  principles_digest.md      compact list grouped by document, for synthesis agents
  contradictions.jsonl      one object per CON block, with its status
  contradictions_digest.md  compact register of all contradictions
Sources: 02_Methodology/*.md, 02_Methodology/Setups/*.md and 03_Visual_Library/**/*.md.
"""
import json
import re
from collections import Counter, defaultdict

from common import METHOD, OUTPUT_DIR, INTERMEDIATE

OUT = INTERMEDIATE / "Synthesis"
EV_RX = re.compile(r"\bEV-[RS]-\d{8}-\d{3}-[a-z]{1,2}\b")
IMG_RX = re.compile(r"\bIMG-[0-9a-f]{12}\b")
HEAD = re.compile(r"^(#{2,4}) ((KR|CON)-\d{3,4}) · (.+)$")
FIELD = re.compile(r"^- \*\*([^*:]+):\*\*\s*(.*)$")
STATUS_RX = re.compile(r"\b(OPEN|EXPLAINED|RESOLVED|UNRESOLVED|PARTLY EXPLAINED|PARTIALLY EXPLAINED)\b")


def sources():
    files = sorted(p for p in METHOD.glob("*.md"))
    files += sorted((METHOD / "Setups").glob("*.md"))
    files += sorted((OUTPUT_DIR / "03_Visual_Library").rglob("*.md"))
    return files


def blocks(path):
    lines = path.read_text(encoding="utf-8").split("\n")
    cur = None
    for line in lines:
        m = HEAD.match(line)
        if m or (cur and re.match(r"^#{1,3} ", line) and len(re.match(r"^(#+)", line).group(1)) <= len(cur["level"])):
            if cur:
                yield cur
            cur = None
        if m:
            cur = {"level": m.group(1), "id": m.group(2), "kind": m.group(3), "title": m.group(4).strip(),
                   "lines": []}
            continue
        if cur is not None:
            cur["lines"].append(line)
    if cur:
        yield cur


def fields(block_lines):
    out, key = {}, None
    for line in block_lines:
        m = FIELD.match(line)
        if m:
            key = m.group(1).strip().lower()
            out[key] = m.group(2).strip()
        elif key and line.strip():
            out[key] += " " + line.strip()
    return out


def main():
    principles, cons = [], []
    for path in sources():
        rel = path.relative_to(OUTPUT_DIR).as_posix()
        for b in blocks(path):
            body = "\n".join(b["lines"]).strip()
            if b["kind"] == "KR":
                f = fields(b["lines"])
                cls = f.get("classification", "")
                m = re.match(r"([A-Z_]+)(?:\s*\([^)]*\))?\s*·\s*\*\*Confidence:\*\*\s*([A-Z]+)\s*[—-]*\s*(.*)", cls)
                applies = f.get("applies when", "")
                limits = ""
                if "**Does not apply / limits:**" in applies:
                    applies, limits = [x.strip(" ;") for x in applies.split("**Does not apply / limits:**", 1)]
                timing = f.get("support timing", "")
                period = re.search(r"\*\*Period:\*\*\s*(\S+) to (\S+)", timing)
                principles.append({
                    "kr_id": b["id"], "doc": rel, "title": b["title"], "statement": f.get("statement", ""),
                    "type": f.get("type", ""), "classification": m.group(1) if m else cls,
                    "confidence": m.group(2) if m else "", "confidence_reason": m.group(3) if m else "",
                    "applies_when": applies, "limits": limits,
                    "evidence_ids": list(dict.fromkeys(EV_RX.findall(f.get("evidence", "")))),
                    "chart_ids": list(dict.fromkeys(IMG_RX.findall(f.get("evidence", "")))),
                    "counterexample_ids": list(dict.fromkeys(EV_RX.findall(f.get("counterexamples / exceptions", "")))),
                    "counterexamples_text": f.get("counterexamples / exceptions", ""),
                    "support_timing": timing.split("· **Period:**")[0].strip(),
                    "period": {"first": period.group(1), "last": period.group(2)} if period else None,
                    "later_evidence": f.get("later evidence", ""),
                })
            else:
                f = fields(b["lines"])
                status_src = f.get("status") or body
                found = STATUS_RX.findall(status_src.upper()) or STATUS_RX.findall(body.upper())
                status = found[0] if f.get("status") and found else (found[-1] if found else "UNSTATED")
                cons.append({"con_id": b["id"], "doc": rel, "title": b["title"], "status": status,
                             "evidence_ids": list(dict.fromkeys(EV_RX.findall(body))),
                             "later_evidence": f.get("later evidence", ""),
                             "text": " ".join(body.split())[:1200]})
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "principles.jsonl").open("w", encoding="utf-8", newline="\n") as fh:
        for p in principles:
            fh.write(json.dumps(p, ensure_ascii=False) + "\n")
    with (OUT / "contradictions.jsonl").open("w", encoding="utf-8", newline="\n") as fh:
        for c in cons:
            fh.write(json.dumps(c, ensure_ascii=False) + "\n")
    by_doc = defaultdict(list)
    for p in principles:
        by_doc[p["doc"]].append(p)
    L = ["# Principles digest (working file; cite EV IDs, not this file)", "",
         f"{len(principles)} principles from {len(by_doc)} documents. Format: ID · title — statement "
         "[type · classification/confidence · evidence count · period].", ""]
    for doc, items in by_doc.items():
        L += [f"## {doc}", ""]
        for p in items:
            per = f"{p['period']['first']}..{p['period']['last']}" if p["period"] else "-"
            L.append(f"- **{p['kr_id']}** · {p['title']} — {p['statement']} [{p['type']} · "
                     f"{p['classification']}/{p['confidence']} · {len(p['evidence_ids'])} EV · {per}]")
        L.append("")
    (OUT / "principles_digest.md").write_text("\n".join(L), encoding="utf-8", newline="\n")
    I = ["# Principles index (working file): ID · title [type · classification/confidence · EV count · period]", "",
         "Full statements: principles_digest.md (grep by ID) or principles.jsonl.", ""]
    for doc, items in by_doc.items():
        I += [f"## {doc}", ""]
        for p in items:
            per = f"{p['period']['first'][:7]}..{p['period']['last'][:7]}" if p["period"] else "-"
            I.append(f"- {p['kr_id']} · {p['title']} [{p['type'][:40]} · {p['classification']}/{p['confidence']} · "
                     f"{len(p['evidence_ids'])} · {per}]")
        I.append("")
    (OUT / "principles_index.md").write_text("\n".join(I), encoding="utf-8", newline="\n")
    C = ["# Contradictions digest (working file; cite the source documents and EV IDs)", "",
         f"{len(cons)} contradiction blocks. Status counts: "
         + ", ".join(f"{k} {v}" for k, v in Counter(c["status"] for c in cons).most_common()) + ".", "",
         "| ID | Document | Status | Title |", "|---|---|---|---|"]
    for c in sorted(cons, key=lambda x: x["con_id"]):
        C.append(f"| {c['con_id']} | {c['doc']} | {c['status']} | {c['title']} |")
    C += ["", "## Texts", ""]
    for c in sorted(cons, key=lambda x: x["con_id"]):
        C += [f"### {c['con_id']} · {c['title']} ({c['doc']}, {c['status']})", "", c["text"], ""]
    (OUT / "contradictions_digest.md").write_text("\n".join(C), encoding="utf-8", newline="\n")
    dup = [k for k, v in Counter(p["kr_id"] for p in principles).items() if v > 1]
    dupc = [k for k, v in Counter(c["con_id"] for c in cons).items() if v > 1]
    print(f"principles {len(principles)}; contradictions {len(cons)} "
          f"{dict(Counter(c['status'] for c in cons))}; duplicate KR {dup}; duplicate CON {dupc}")


if __name__ == "__main__":
    main()
