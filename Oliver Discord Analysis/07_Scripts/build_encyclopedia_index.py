#!/usr/bin/env python3
"""Render 02_Methodology/Setup_Encyclopedia.md, the index of the per-setup entries in 02_Methodology/Setups/.

Reads setup_taxonomy.json (families, parents, counts) and each Setups/<SETUP_ID>.md (front matter, title,
summary paragraph, the 27 numbered sections and contradiction headings). Section 28 of an entry holds the later
evidence and is not a field. Re-run after any entry changes.
"""
import json
import re
from collections import defaultdict

from common import DATA, METHOD, RELEASE

SRC_REV = "42f680f4f13a4145918362d4f4d87f0d69590d54"
FIELDS = ["Setup name", "Alternative terminology", "Underlying trading thesis", "Suitable market environment",
          "Stock selection requirements", "Higher-timeframe context", "Intraday structure",
          "Visual recognition characteristics", "Mandatory conditions", "Optional confirmation", "Entry triggers",
          "Entry timing", "Invalidation conditions", "Stop placement", "Risk considerations", "Profit-taking logic",
          "Trade management", "Disqualifying conditions", "Common execution mistakes",
          "Successful historical examples", "Failed historical examples", "Similar-looking counterexamples",
          "Missed opportunities", "Exceptions and discretionary variations", "Evolution over time",
          "Supporting evidence references", "Confidence and limitations"]


def relink(text, sid):
    """Rewrite links in text copied from Setups/<sid>.md so they resolve from 02_Methodology/."""
    def fix(m):
        label, target = m.group(1), m.group(2)
        if re.match(r"^[a-z]+:", target):
            return m.group(0)
        if target.startswith("#"):
            target = f"Setups/{sid}.md{target}"
        elif target.startswith("../"):
            target = target[3:]
        else:
            target = "Setups/" + target
        return f"[{label}]({target})"
    return re.sub(r"\[([^\]]*)\]\(([^)\s]+)\)", fix, text)


def parse(path):
    text = path.read_text(encoding="utf-8")
    fm = {}
    if text.startswith("---"):
        head, _, body = text[3:].partition("\n---")
        for line in head.splitlines():
            k, _, v = line.partition(":")
            if v:
                fm[k.strip()] = v.strip()
    else:
        body = text
    title = re.search(r"^# (.+)$", body, re.M)
    after = body[title.end():] if title else body
    summary = ""
    for para in re.split(r"\n\s*\n", after):
        p = para.strip()
        if p and not p.startswith(("|", "#", ">", "-", "<")):
            summary = " ".join(p.split())
            break
        if p.startswith(">"):
            summary = " ".join(p.lstrip("> ").split())
            break
    sections = {}
    for m in re.finditer(r"^## (\d{1,2})\. [^\n]*\n(.*?)(?=^## |\Z)", body, re.M | re.S):
        sections[int(m.group(1))] = m.group(2).strip()
    unknown = sorted(n for n, s in sections.items()
                     if n <= len(FIELDS) and re.match(r"^(-\s*)?\**UNKNOWN", s)
                     or n <= len(FIELDS) and len(s) < 400 and "UNKNOWN" in s and "EV-" not in s)
    cons = re.findall(r"^### (CON-\d{3}) · (.+)$", body, re.M)
    return {"fm": fm, "title": title.group(1).strip() if title else path.stem, "summary": summary,
            "sections": sections, "unknown": unknown, "cons": cons, "size": len(text)}


def main():
    tax = json.loads((METHOD / "setup_taxonomy.json").read_text(encoding="utf-8"))
    entries = {}
    for s in tax["setups"]:
        p = METHOD / "Setups" / f"{s['setup_id']}.md"
        if p.exists():
            entries[s["setup_id"]] = parse(p)
    fam = defaultdict(list)
    for s in tax["setups"]:
        fam[s["family"]].append(s)
    added = [s["setup_id"] for s in tax["setups"] if s.get("added_in")]
    n_unknown = sum(len(e["unknown"]) for e in entries.values())
    L = ["---", "title: Setup Encyclopedia", "type: methodology", "status: final", f"version: {RELEASE}", "phase: 5",
         "generated_by: 07_Scripts/build_encyclopedia_index.py (index); methodology-researcher (entries)",
         "holdout_status: later_evidence_marked", f"source_revision: {SRC_REV}", "tags: [oliver-research, methodology, setups]",
         "---", "# Setup Encyclopedia", "",
         "## Purpose and scope", "",
         f"Index of the {len(entries)} setup entries. {len(entries) - len(added)} were reconstructed from Oliver's "
         f"training-period material (US Eastern trading dates up to 2025-11-30); {len(added)} was added after the framework "
         "freeze. Each entry is a separate page in [Setups/](Setups/) with the "
         "same 27 numbered sections, so the same question can be compared across setups. Section 28 of the frozen entries "
         "adds what December 2025 to June 2026 showed. Names, aliases and label "
         "mapping come from the [Setup Taxonomy](Setup_Taxonomy.md).", "",
         "How to read an entry:", "",
         "- Every statement ends with a tag such as `[EXPLICIT · HIGH]` (classification and confidence of that "
         "statement) and the evidence IDs behind it. Look evidence up in `01_Data/Evidence.jsonl` or with "
         "`07_Scripts/query.py ev <ID>`.",
         "- `UNKNOWN` means the training material does not document the field; it is not filled from general "
         "trading knowledge.",
         "- Parent entries hold the shared logic; child entries (for example the short and long forms) describe "
         "what differs.",
         "- Examples separate what was known before the decision from what happened afterwards, and a trade "
         "counts as a success or failure example only when its result is documented. Most trades have no "
         "documented result, so the entries say little about how often a setup works.",
         "- Reported results are selective. Across all setups, wins outnumber losses by about four to one among the "
         "trades with a stated result, while Oliver puts his own win rate at \"3x%\" in May 2025 and \"40-50%\" for "
         "one month in September 2025 (EV-R-20250507-045-a, EV-S-20250927-005-a). An entry with wins and no "
         "documented loss (bouncy ball, second-day play, opening-range break, support long, failed opening drive, "
         "range scalp) says nothing about its real success rate.",
         "- This is a reconstruction of a documented discretionary method for study, not trading advice.", "",
         "## Setups at a glance", "",
         "| Setup | Direction | Confidence | Evidence (Oliver) | Trades | Period | Later trades | Fields UNKNOWN | Contradictions |",
         "|---|---|---|---|---|---|---|---|---|"]
    for f, items in fam.items():
        L.append(f"| **{f.replace('_', ' ')}** | | | | | | | | |")
        for s in items:
            e = entries.get(s["setup_id"])
            if not e:
                L.append(f"| {s['name']} (`{s['setup_id']}`) — entry not written | | | | | | | | |")
                continue
            indent = "↳ " if s.get("parent") else ""
            use = (f"{s['evidence_count']} ({s['oliver_evidence_count']}) | {s['trade_count']} | "
                   f"{s['first_seen']} to {s['last_seen']}" if s["setup_id"] not in added else
                   f"by hand, see the page | 0 | {s['later']['first_seen']} to {s['later']['last_seen']}")
            L.append(f"| {indent}[{e['title']}](Setups/{s['setup_id']}.md) | {s['direction']} | "
                     f"{e['fm'].get('confidence', '-')} | {use} | {s['later']['trade_count']} | {len(e['unknown'])} | "
                     f"{len(e['cons'])} |")
    early_tr = [t for t in map(json.loads, (DATA / "Trades.jsonl").read_text(encoding="utf-8").splitlines())
                if (t.get("trading_date") or "9") < "2024-08-19"]
    early = sorted(t["trade_id"] for t in early_tr)
    early_msgs = ", ".join(sorted({m for t in early_tr for m in t.get("message_ids") or []}))
    L += ["", f"Counts come from the taxonomy's label matching (a parent's counts include its children) and cover the "
          f"training period; ‘Later trades’ counts December 2025 to June 2026. "
          f"{n_unknown} of {27 * len(entries)} entry fields are UNKNOWN.", "",
          f"Period runs from the first to the last trading date of the matched evidence and trades. The Discord "
          f"messages start on 2024-08-19; earlier dates are {len(early)} historical example trades from slides "
          f"Oliver shared ({early_msgs}: his own May 2024 examples and 2019 examples he credits to another "
          f"trader; {early[0]} to {early[-1]}), not sessions in the archive." if early else
          "Period runs from the first to the last trading date of the matched evidence and trades.",
          "", "## Summaries", ""]
    for f, items in fam.items():
        L += [f"### {f.replace('_', ' ').capitalize()}", ""]
        for s in items:
            e = entries.get(s["setup_id"])
            if e:
                L += [f"- **[{e['title']}](Setups/{s['setup_id']}.md)** — {relink(e['summary'], s['setup_id'])}", ""]
    L += ["## Field coverage", "",
          "Which of the 27 fields each entry documents (✓) or marks UNKNOWN (U). Gaps show where the archive is "
          "silent, which matters for the learning material and for the AI assistant's abstention rules.", "",
          "| Setup | " + " | ".join(str(i) for i in range(1, 28)) + " |",
          "|---|" + "---|" * 27]
    for s in tax["setups"]:
        e = entries.get(s["setup_id"])
        if e:
            cells = ["U" if i in e["unknown"] else ("✓" if i in e["sections"] else "–") for i in range(1, 28)]
            L.append(f"| `{s['setup_id']}` | " + " | ".join(cells) + " |")
    L += ["", "Field numbers: " + "; ".join(f"{i} {n}" for i, n in enumerate(FIELDS, 1)) + ".", "",
          "## Contradictions recorded in the entries", "",
          "| ID | Entry | Title |", "|---|---|---|"]
    for sid, e in entries.items():
        for cid, title in e["cons"]:
            L.append(f"| {cid} | [{sid}](Setups/{sid}.md) | {title} |")
    L += ["", "## Related documents", "",
          "- [Setup_Taxonomy.md](Setup_Taxonomy.md) and [setup_taxonomy.json](setup_taxonomy.json): names, aliases, "
          "label patterns, modifiers.",
          "- [Market_Context.md](Market_Context.md), [Stock_Selection.md](Stock_Selection.md), "
          "[Risk_Management.md](Risk_Management.md), [Psychology.md](Psychology.md), "
          "[No_Trade_Conditions.md](No_Trade_Conditions.md).", ""]
    (METHOD / "Setup_Encyclopedia.md").write_text("\n".join(L), encoding="utf-8", newline="\n")
    print(len(entries), "entries;", n_unknown, "UNKNOWN fields")


if __name__ == "__main__":
    main()
