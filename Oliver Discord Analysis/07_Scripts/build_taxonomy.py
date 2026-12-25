#!/usr/bin/env python3
"""Build the canonical setup taxonomy from the P5-TAX working files.

Inputs (written by the methodology-researcher task P5-TAX):
  08_Intermediate/Synthesis/P5-TAX/tax_patterns.py   SETUPS and MODIFIERS with label regexes
  08_Intermediate/Synthesis/P5-TAX/tax_meta.py       definitions, features, key evidence, confidence
  08_Intermediate/Synthesis/P5-TAX/notes.md          taxonomy-level contradictions (CON-001..)
  08_Intermediate/Synthesis/P7-NEW/taxonomy_entry.json  the setup added after the framework freeze
Outputs:
  02_Methodology/setup_taxonomy.json   machine-readable taxonomy (counts computed here)
  02_Methodology/Setup_Taxonomy.md     human-readable rendering
Patterns are applied with re.search (IGNORECASE) to each raw label in Evidence.jsonl and Trades.jsonl
and to the JSON dump of each chart record's interpretation.setup_candidates. The counts of each setup rest on the
training data; `later` holds the same counts for the holdout (trading dates from 2025-12-01).
"""
import importlib.util
import json
import re
from collections import Counter, defaultdict

from common import DATA, INTERMEDIATE, METHOD, RELEASE, read_json
from check_quotes import honest_marks
from integrate_later_evidence import with_contradiction_lines

SRC_REV = "42f680f4f13a4145918362d4f4d87f0d69590d54"
TAX_DIR = INTERMEDIATE / "Synthesis" / "P5-TAX"
ADDED = INTERMEDIATE / "Synthesis" / "P7-NEW" / "taxonomy_entry.json"


def load_module(name):
    spec = importlib.util.spec_from_file_location(name, TAX_DIR / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def jl(name):
    with (DATA / name).open(encoding="utf-8") as fh:
        return [json.loads(x) for x in fh if x.strip()]


def date_of(r):
    return r.get("trading_date") or (r.get("posted_hkt") or "")[:10] or None


def matcher(pats):
    cps = [re.compile(p, re.I) for p in pats]
    return lambda s: any(c.search(s) for c in cps)


def usage(hit, ev, tr, ch):
    """How often the labels of one setup occur in evidence, trades and chart records."""
    E = [e for e in ev if any(hit(str(x)) for x in e.get("setup_labels_raw") or [])]
    T = [t for t in tr if any(hit(str(x)) for x in t.get("setup_labels_raw") or [])]
    C = [c for c in ch if hit(json.dumps((c.get("interpretation") or {}).get("setup_candidates") or [], ensure_ascii=False))]
    dates = sorted({d for d in (date_of(r) for r in E + T) if d})
    tf = Counter(str(x) for c in C for x in c.get("timeframe") or [])
    return {"evidence_count": len(E), "oliver_evidence_count": sum(e.get("author_role") == "oliver" for e in E),
            "trade_count": len(T), "chart_count": len(C), "distinct_dates": len(dates),
            "first_seen": dates[0] if dates else None, "last_seen": dates[-1] if dates else None,
            "trade_status": dict(Counter(t.get("status") for t in T)),
            "trade_direction": dict(Counter(t.get("direction") for t in T))}, [k for k, _ in tf.most_common(4)]


def main():
    tp, tm = load_module("tax_patterns"), load_module("tax_meta")
    data = [jl(f"{n}.jsonl") for n in ("Evidence", "Trades", "Chart_Records")]
    later = [jl(f"{n}_Holdout.jsonl") for n in ("Evidence", "Trades", "Chart_Records")]
    ev, tr, _ = data
    label_occ = Counter()
    for r in ev + tr:
        for x in r.get("setup_labels_raw") or []:
            label_occ[str(x)] += 1

    setups, mapped_setup, mapped_any = [], Counter(), Counter()
    for s in tp.SETUPS + [read_json(ADDED)]:
        hit = matcher(s["label_patterns"])
        for lab in label_occ:
            if hit(lab):
                mapped_setup[lab] = label_occ[lab]
        counts, frames = usage(hit, *data)
        meta = tm.SETUP_META.get(s["setup_id"], s)
        entry = {"setup_id": s["setup_id"], "name": s["name"], "direction": s["direction"], "family": s["family"],
                 "parent": s.get("parent"), "aliases": meta["aliases"], "label_patterns": s["label_patterns"],
                 "working_definition": meta["working_definition"],
                 "distinguishing_features": meta["distinguishing_features"], "typical_timeframes": frames,
                 "related_setups": meta["related_setups"], **counts, "later": usage(hit, *later)[0],
                 "key_evidence_ids": meta["key_evidence_ids"], "confidence": meta["confidence"],
                 "confidence_reason": meta["confidence_reason"], "notes": meta.get("notes", "")}
        if s.get("added_in"):
            entry["added_in"] = s["added_in"]
        setups.append(entry)
    modifiers = []
    for m in tp.MODIFIERS:
        hit = matcher(m["label_patterns"])
        n = 0
        for lab in label_occ:
            if hit(lab):
                mapped_any[lab] = label_occ[lab]
                n += label_occ[lab]
        meaning, keys = tm.MOD_META[m["modifier_id"]]
        modifiers.append({"modifier_id": m["modifier_id"], "name": m["name"], "kind": m["kind"],
                          "label_patterns": m["label_patterns"], "meaning": meaning,
                          "key_evidence_ids": keys or [], "label_occurrences": n})
    for lab, n in mapped_setup.items():
        mapped_any[lab] = n
    reasons = dict(tm.UNMAPPED_REASONS)
    for _, (labels, why) in tm.UNMAPPED_GROUPS.items():
        for lab in labels:
            reasons.setdefault(lab, why)
    unmapped = [{"label": lab, "count": n, "reason": reasons.get(lab.strip().lower(), reasons.get(lab, ""))}
                for lab, n in label_occ.most_common() if lab not in mapped_any]
    total = sum(label_occ.values())
    coverage = {
        "labels_total": len(label_occ), "occurrences_total": total,
        "occurrences_mapped_to_setups": sum(mapped_setup.values()),
        "occurrences_mapped_to_any": sum(mapped_any.values()),
        "share_mapped_to_setups": round(sum(mapped_setup.values()) / total, 3) if total else 0,
        "share_mapped_to_any": round(sum(mapped_any.values()) / total, 3) if total else 0,
        "labels_ge3_unmapped": sum(1 for u in unmapped if u["count"] >= 3),
        "unmapped_without_reason": sum(1 for u in unmapped if not u["reason"]),
    }
    out = {"version": RELEASE, "task_id": "P5-TAX", "source_revision": SRC_REV,
           "generated_by": "07_Scripts/build_taxonomy.py from 08_Intermediate/Synthesis/P5-TAX (methodology-researcher)",
           "label_matching": "Python re.search with re.IGNORECASE on each raw label; chart records matched on the "
                             "JSON dump of interpretation.setup_candidates; a label can match several setups and modifiers",
           "setups": setups, "modifiers": modifiers, "unmapped_labels": unmapped, "coverage": coverage}
    (METHOD / "setup_taxonomy.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    (METHOD / "Setup_Taxonomy.md").write_text(
        with_contradiction_lines(honest_marks(render_md(out))), encoding="utf-8", newline="\n")
    print(json.dumps(coverage), len(setups), "setups", len(modifiers), "modifiers")


def contradictions_from_notes():
    text = (TAX_DIR / "notes.md").read_text(encoding="utf-8")
    sec = text.split("### Contradictions", 1)
    if len(sec) < 2:
        return []
    items = []
    for line in sec[1].splitlines()[1:]:
        if line.startswith("### "):
            break
        m = re.match(r"- (CON-\d{3}) (.+)", line)
        if m:
            items.append((m.group(1), m.group(2)))
    return items


def render_md(t):
    S = t["setups"]
    cov = t["coverage"]
    L = ["---", "title: Setup Taxonomy", "type: methodology", "status: final", f"version: {RELEASE}", "phase: 5",
         "task_id: P5-TAX", "generated_by: methodology-researcher (content); 07_Scripts/build_taxonomy.py (rendering)",
         "holdout_status: later_evidence_marked", f"source_revision: {SRC_REV}",
         "tags: [oliver-research, methodology, setups, taxonomy]", "---", "# Setup Taxonomy", "",
         "## Purpose and scope", "",
         "This document names the trading setups that recur in Oliver's training-period material (US Eastern trading "
         "dates up to 2025-11-30) and maps his raw labels onto them. One setup, the trapped gap, was added after the "
         "framework freeze. It is the reference list for the "
         f"[Setup Encyclopedia](Setup_Encyclopedia.md) and every other methodology document. The machine-readable "
         f"version is [setup_taxonomy.json](setup_taxonomy.json).", "",
         "- A **setup** is a repeatable pattern with a thesis and an entry. A **modifier** qualifies a setup: context "
         "(daily over-extension, gaps, news), quality grade (A+), volume, day count, level or execution tactic.",
         "- Raw labels were recorded verbatim during extraction. Each canonical entry lists the regular expressions that "
         "map labels to it; one label can belong to several setups and modifiers (for example \"bouncy ball "
         "breakdown short\").",
         "- Counts are computed by script from `01_Data`. They cover the training period; the column ‘Later trades’ and the "
         "lines ‘Later evidence’ give December 2025 to June 2026. Evidence counts include student "
         "statements; `oliver_evidence_count` in the JSON gives Oliver's share. Counts measure how often a name was "
         "used, not how good or reliable the setup is.", "",
         "## Summary", "",
         f"- {len(S)} setups in {len({s['family'] for s in S})} families and {len(t['modifiers'])} modifiers.",
         f"- {cov['labels_total']} distinct raw labels ({cov['occurrences_total']:,} occurrences): "
         f"{cov['share_mapped_to_setups']:.1%} of occurrences map to a setup and {cov['share_mapped_to_any']:.1%} to a "
         f"setup or modifier; {cov['labels_ge3_unmapped']} labels used three or more times are unmapped.",
         "- Most used: " + ", ".join(f"{s['name'].split(' (')[0]} ({s['evidence_count']})" for s in
                                     sorted(S, key=lambda x: -x["evidence_count"])[:6]) + ".",
         "- Confidence: " + ", ".join(f"{k} {v}" for k, v in Counter(s["confidence"] for s in S).most_common()) + ".",
         "", "## Family tree", ""]
    fam = defaultdict(list)
    for s in S:
        fam[s["family"]].append(s)
    for f, items in fam.items():
        L.append(f"- **{f}**")
        for s in items:
            if s["parent"]:
                continue
            L.append(f"  - `{s['setup_id']}` {s['name']} ({s['direction']})")
            for c in items:
                if c["parent"] == s["setup_id"]:
                    L.append(f"    - `{c['setup_id']}` {c['name']} ({c['direction']})")
        for s in items:
            if s["parent"] and s["parent"] not in {x["setup_id"] for x in items}:
                L.append(f"  - `{s['setup_id']}` {s['name']} (child of `{s['parent']}`)")
    L += ["", "## Setups at a glance", "",
          "| ID | Name | Direction | Main aliases | Evidence | Trades | Charts | Dates | Period | Later trades | Confidence |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for s in S:
        al = ", ".join(f"\"{a}\"" for a in s["aliases"][:4])
        L.append(f"| `{s['setup_id']}` | {s['name']} | {s['direction']} | {al} | {s['evidence_count']} | "
                 f"{s['trade_count']} | {s['chart_count']} | {s['distinct_dates']} | "
                 f"{s['first_seen'] or '-'} to {s['last_seen'] or '-'} | {s['later']['trade_count']} | {s['confidence']} |")
    L += ["", "## Setup definitions", ""]
    for s in S:
        if s.get("added_in"):
            L += [f"<!-- later-evidence:start {s['setup_id']} -->"]
        L += [f"### {s['setup_id']} · {s['name']}", "",
              f"- **Direction:** {s['direction']} · **Family:** {s['family']}" +
              (f" · **Parent:** `{s['parent']}`" if s["parent"] else ""),
              f"- **Working definition:** {s['working_definition']}",
              "- **How to tell it apart:**"] + [f"  - {x}" for x in s["distinguishing_features"]] + [
              "- **Aliases:** " + ", ".join(f"\"{a}\"" for a in s["aliases"]),
              "- **Related setups:** " + (", ".join(f"`{r}`" for r in s["related_setups"]) or "none"),
              f"- **Usage:** {s['evidence_count']} evidence records ({s['oliver_evidence_count']} Oliver), "
              f"{s['trade_count']} trades, {s['chart_count']} chart records, {s['distinct_dates']} dates "
              f"({s['first_seen'] or '-'} to {s['last_seen'] or '-'}). Typical chart timeframes: "
              f"{', '.join(s['typical_timeframes']) or 'UNKNOWN'}.",
              "- **Key evidence:** " + ", ".join(s["key_evidence_ids"]),
              f"- **Confidence:** {s['confidence']} — {s['confidence_reason']}"]
        if s["notes"]:
            L.append(f"- **Notes:** {s['notes']}")
        x = s["later"]
        L += [f"- **Later evidence:** {x['evidence_count']} evidence records and {x['trade_count']} trades carry a label of "
              f"this setup" + (f" ({x['first_seen']} to {x['last_seen']})." if x["first_seen"] else ".")]
        L += [f"<!-- later-evidence:end {s['setup_id']} -->"] if s.get("added_in") else []
        L.append("")
    L += ["## Modifiers", "", "Modifiers are not setups. They describe the context, quality or execution of a setup "
          "and are kept so that later documents can ask, for example, how a daily over-extended context changes a "
          "capitulation trade.", ""]
    kinds = defaultdict(list)
    for m in t["modifiers"]:
        kinds[m["kind"]].append(m)
    for k, items in kinds.items():
        L += [f"### {k.replace('_', ' ').capitalize()}", "", "| ID | Name | Meaning | Label uses | Key evidence |",
              "|---|---|---|---|---|"]
        for m in items:
            L.append(f"| `{m['modifier_id']}` | {m['name']} | {m['meaning']} | {m['label_occurrences']} | "
                     f"{', '.join(m['key_evidence_ids']) or '-'} |")
        L.append("")
    cons = contradictions_from_notes()
    if cons:
        L += ["## Contradictions", "", "Taxonomy-level conflicts: the same name used for different things, or "
              "different names for the same thing. Status in capitals at the end of each entry.", ""]
        for cid, body in cons:
            title = body.split(":", 1)[0].strip().strip('"')
            L += [f"### {cid} · {title}", "", body, ""]
    un = [u for u in t["unmapped_labels"] if u["count"] >= 2 or u["reason"]]
    L += ["## Unmapped labels", "",
          f"{len(t['unmapped_labels'])} raw labels match no setup or modifier "
          f"({t['coverage']['occurrences_total'] - t['coverage']['occurrences_mapped_to_any']} occurrences). "
          "Labels used twice or more, or with a recorded reason, are listed; the full list is in the JSON.", "",
          "| Label | Uses | Reason |", "|---|---|---|"]
    for u in un:
        L.append(f"| {u['label']} | {u['count']} | {u['reason'] or 'used rarely; no setup content'} |")
    L += ["", "## Open questions and evidence gaps", "",
          "- Contradictions marked OPEN above need the setup encyclopedia and the contrastive analysis to settle.",
          "- Outcome data are sparse: most trades carry no documented result, so counts here say nothing about "
          "how well a setup works.",
          "- Labels were recorded by several extraction agents; the same idea can appear under slightly different "
          "wording, which the patterns try to absorb. See "
          "[pattern_check.tsv](../08_Intermediate/Synthesis/P5-TAX/pattern_check.tsv) for every label each "
          "pattern captures.", "",
          "## Related documents", "",
          "- [Setup_Encyclopedia.md](Setup_Encyclopedia.md): full 27-field entries per setup.",
          "- [Market_Context.md](Market_Context.md), [Stock_Selection.md](Stock_Selection.md), "
          "[Risk_Management.md](Risk_Management.md), [Psychology.md](Psychology.md).",
          "- [Working notes for this task](../08_Intermediate/Synthesis/P5-TAX/notes.md).", ""]
    return "\n".join(L)


if __name__ == "__main__":
    main()
