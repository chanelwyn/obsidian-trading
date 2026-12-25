#!/usr/bin/env python3
"""Assemble 03_Visual_Library/Comparative_Cases/ from the contrastive-analyst drafts.

Input:  08_Intermediate/Synthesis/P5-CONTRAST/drafts/src_*.md, each holding one or more files separated by
        lines "=====FILE: <name>.md | <title>=====". Placeholders written by the agent:
        {{SET-<ID>}} setup entry link, {{IMG-<sha12>|label}} link to the original image (never a copy),
        {{DOC-<Name>}} methodology document link, and in README {{COUNTS}}, {{CATEGORY_INDEX}}, {{SUMMARY_TABLE}}.
Output: one Markdown file per category plus README.md in 03_Visual_Library/Comparative_Cases/, and
        08_Intermediate/Synthesis/P5-CONTRAST/comparative_cases.jsonl (one object per pair).
"""
import json
import re
from collections import Counter
from urllib.parse import quote

from check_quotes import honest_marks
from common import DATA, INTERMEDIATE, METHOD, RELEASE, REPO_ROOT, VISUAL
from integrate_later_evidence import MARKED, with_contradiction_lines

SRC_REV = "42f680f4f13a4145918362d4f4d87f0d69590d54"
TASK = INTERMEDIATE / "Synthesis" / "P5-CONTRAST"
DEST = VISUAL / "Comparative_Cases"
EV_RX = re.compile(r"\bEV-[RS]-\d{8}-\d{3}-[a-z]{1,2}\b")
TRD_RX = re.compile(r"\bTRD-\d{8}-[A-Z0-9.]+-\d{2}\b")
IMG_RX = re.compile(r"\bIMG-[0-9a-f]{12}\b")


def load_paths():
    paths = {}
    with (DATA / "Chart_Records.jsonl").open(encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                r = json.loads(line)
                paths[r["img_id"]] = r["path"]
    for crop in (VISUAL / "charts").glob("IMG-*.png"):  # the few charts shown without their bottom strip
        paths[crop.stem] = crop.relative_to(REPO_ROOT).as_posix()
    return paths


def split_drafts():
    files = []
    for src in sorted((TASK / "drafts").glob("src_*.md")):
        cur = None
        for line in src.read_text(encoding="utf-8").split("\n"):
            m = re.match(r"^=====FILE: (\S+\.md) \| (.+)=====$", line)
            if m:
                cur = {"name": m.group(1), "title": m.group(2).strip(), "lines": []}
                files.append(cur)
            elif cur is not None:
                cur["lines"].append(line)
    for f in files:
        f["text"] = "\n".join(f["lines"]).strip("\n") + "\n"
    return files


def fill_links(text, img_paths, problems):
    def img(m):
        iid, label = m.group(1), (m.group(2) or "").strip()
        p = img_paths.get(iid)
        if not p:
            problems.append(f"unknown image {iid}")
            return f"{label or iid} ({iid}, path unknown)"
        return f"[{label + ' · ' if label else ''}{iid}](../../../{quote(p, safe='/')})"

    def setup(m):
        sid = m.group(1)
        if not (METHOD / "Setups" / f"{sid}.md").exists():
            problems.append(f"unknown setup {sid}")
        return f"[{sid}](../../02_Methodology/Setups/{sid}.md)"

    def doc(m):
        name = m.group(1)
        if not (METHOD / f"{name}.md").exists():
            problems.append(f"unknown document {name}")
        return f"[{name}.md](../../02_Methodology/{name}.md)"

    text = re.sub(r"\{\{(IMG-[0-9a-f]{12})(?:\|([^}]*))?\}\}", img, text)
    text = re.sub(r"\{\{(SET-[A-Z0-9-]+)\}\}", setup, text)
    text = re.sub(r"\{\{DOC-([A-Za-z_]+)\}\}", doc, text)
    return text


def parse_pairs(f):
    pairs = []
    blocks = re.split(r"^(?=### CC-\d{3} · )", f["text"], flags=re.M)
    for b in blocks:
        m = re.match(r"### (CC-\d{3}) · (.+)", b)
        if not m:
            continue
        body = re.split(r"^## ", b, flags=re.M)[0]
        fields, key, cases = {}, None, {}
        for line in body.split("\n")[1:]:
            fm = re.match(r"^- \*\*(.+?):\*\*\s*(.*)$", line)
            if fm:
                key = fm.group(1).strip()
                fields[key] = fm.group(2).strip()
                continue
            if key and line.strip():
                fields[key] += "\n" + line.strip()
        for k, v in fields.items():
            cm = re.match(r"Case ([AB]) — (.+)", k)
            if not cm:
                continue
            sub = {}
            for part in re.findall(r"- \*(Decision-time|Afterwards):\*\s*(.+)", v):
                sub[part[0]] = part[1].strip()
            dm = re.search(r"trading date (\d{4}-\d{2}-\d{2})", cm.group(2))
            cases[cm.group(1)] = {
                "label": cm.group(2).strip(), "trading_date": dm.group(1) if dm else None,
                "trade_ids": list(dict.fromkeys(TRD_RX.findall(v.split("\n")[0]))),
                "evidence_ids": list(dict.fromkeys(EV_RX.findall(v))),
                "chart_ids": list(dict.fromkeys(IMG_RX.findall(v))),
                "decision_time": sub.get("Decision-time"), "afterwards": sub.get("Afterwards")}
        cls = fields.get("Classification", "")
        cm = re.match(r"([A-Z_]+)\s*·\s*\*\*Confidence:\*\*\s*([A-Z]+)\s*[—-]*\s*(.*)", cls, re.S)
        rec = fields.get("Recognisable beforehand", "")
        pairs.append({
            "cc_id": m.group(1), "title": m.group(2).strip(), "category_file": f["name"], "category": f["title"],
            "setup_ids": list(dict.fromkeys(re.findall(r"SET-[A-Z0-9-]+", fields.get("Setups", "")))),
            "case_a": cases.get("A"), "case_b": cases.get("B"),
            "what_changed": fields.get("What changed the decision"),
            "missing_condition": fields.get("Missing condition"),
            "separating_variables": fields.get("Separating variables"),
            "dominant_signal": fields.get("Dominant signal"),
            "invalidation": fields.get("What invalidated the thesis"),
            "recognisable_beforehand": rec.split("—")[0].strip() if rec else None,
            "recognisable_reason": rec.split("—", 1)[1].strip() if "—" in rec else None,
            "classification": cm.group(1) if cm else cls, "confidence": cm.group(2) if cm else None,
            "confidence_reason": cm.group(3).strip() if cm else None,
            "support_timing": fields.get("Support timing"),
            "source_revision": SRC_REV, "holdout_status": "pre_freeze"})
    return pairs


def front(title, status="pre_freeze"):
    return "\n".join(["---", f'title: "{title}"', "type: visual_library", "status: final", f"version: {RELEASE}", "phase: 5",
                      "task_id: P5-CONTRAST",
                      "generated_by: contrastive-analyst (content); 07_Scripts/build_comparative_cases.py (links, index tables)",
                      f"holdout_status: {status}", f"source_revision: {SRC_REV}",
                      "tags: [oliver-research, visual-library, comparative-cases]", "---", ""])


def main():
    img_paths = load_paths()
    files = split_drafts()
    problems, pairs = [], []
    for f in files:
        if f["name"] != "README.md":
            pairs += parse_pairs(f)
    cats = [f for f in files if f["name"] != "README.md"]
    rec = Counter(p["recognisable_beforehand"] for p in pairs)
    conf = Counter(p["confidence"] for p in pairs)
    counts = (f"{len(pairs)} pairs in {len(cats)} categories. Recognisable beforehand (decision-time information "
              f"only): " + ", ".join(f"{k} {v}" for k, v in rec.most_common()) + ". Confidence that the named "
              "variable separates the pair: " + ", ".join(f"{k} {v}" for k, v in conf.most_common()) + ".")
    idx = ["| Category | Pairs | IDs |", "|---|---|---|"]
    for f in cats:
        ids = [p["cc_id"] for p in pairs if p["category_file"] == f["name"]]
        idx.append(f"| [{f['title']}]({f['name']}) | {len(ids)} | {ids[0]} to {ids[-1]} |" if ids else
                   f"| [{f['title']}]({f['name']}) | 0 | - |")
    summ = ["| ID | Category | Pair | Dominant signal | Recognisable beforehand | Confidence |",
            "|---|---|---|---|---|---|"]
    for p in pairs:
        dom = " ".join((p["dominant_signal"] or "").split())
        summ.append(f"| [{p['cc_id']}]({p['category_file']}#{p['cc_id'].lower()}--"
                    f"{re.sub(r'[^a-z0-9 -]', '', p['title'].lower()).replace(' ', '-')}) | {p['category']} | "
                    f"{p['title']} | {dom[:160]}{'…' if len(dom) > 160 else ''} | {p['recognisable_beforehand']} | "
                    f"{p['confidence']} |")
    DEST.mkdir(parents=True, exist_ok=True)
    for f in files:
        text = fill_links(f["text"], img_paths, problems)
        if f["name"] == "README.md":
            text = (text.replace("{{COUNTS}}", counts).replace("{{CATEGORY_INDEX}}", "\n".join(idx))
                    .replace("{{SUMMARY_TABLE}}", "\n".join(summ)))
        left = re.findall(r"\{\{[^}]*\}\}", text)
        if left:
            problems.append(f"{f['name']}: unfilled {sorted(set(left))[:5]}")
        text = with_contradiction_lines(honest_marks(text))
        status = MARKED if "- **Later evidence:**" in text else "pre_freeze"
        (DEST / f["name"]).write_text(front(f["title"], status) + text, encoding="utf-8", newline="\n")
    with (TASK / "comparative_cases.jsonl").open("w", encoding="utf-8", newline="\n") as fh:
        for p in pairs:
            fh.write(json.dumps(p, ensure_ascii=False) + "\n")
    print(f"{len(files)} files, {len(pairs)} pairs; recognisable {dict(rec)}; confidence {dict(conf)}")
    for x in problems:
        print("PROBLEM", x)


if __name__ == "__main__":
    main()
