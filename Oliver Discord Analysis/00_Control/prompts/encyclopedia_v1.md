---
title: Setup encyclopedia prompt
type: prompt
version: 1.0
phase: 5
tags: [oliver-research, prompt, setups]
---
# Setup encyclopedia prompt (Phase 5)

Read `Oliver Discord Analysis/00_Control/RESEARCH_SCHEMA.md` and `00_Control/prompts/synthesis_v1.md` first. Sections 1-3 and 5 of the synthesis prompt apply (boundaries, inputs, evidence rules, notes, usage budget, resume rule). This file replaces its section 4 output format. `OUT` = `Oliver Discord Analysis/`.

## Inputs for your setups
- `OUT/02_Methodology/setup_taxonomy.json`: your setups' working definitions, distinguishing features, aliases, label patterns, related setups, key evidence and counts. In `Setup_Taxonomy.md` read only the sections for your setups and the contradictions CON-001 to CON-006 (use `grep -n` to find them).
- `OUT/08_Intermediate/Synthesis/setup_<SLUG>.tsv` (SLUG = setup ID without `SET-`): three sections, EVIDENCE, `# TRADES`, `# CHARTS`, every record whose labels match the setup. A parent setup's digest includes its children's records. Read Oliver's evidence rows first (`author_role` oliver), then trades, then charts as needed.
- Finished methodology documents: `Risk_Management.md`, `Psychology.md`, `Market_Context.md`, `Stock_Selection.md` in `OUT/02_Methodology/`. Do not read them whole: `grep` them for your setup IDs, names and aliases, and cite their KR IDs (for example "see KR-0608 in Risk_Management.md") instead of repeating their content.
- Look at the chart images yourself for at least two clear examples per setup (`query.py chart <IMG>` gives the path) so that field 8 rests on what you saw as well as on the chart records.

## Output: one file per setup
Path: `OUT/02_Methodology/Setups/<SETUP_ID>.md` (for example `Setups/SET-CAPITULATION-SHORT.md`). Write each file as soon as that setup is finished. A parent setup holds the shared logic; a child entry covers what differs and links to the parent for the rest ("As in the parent entry, plus ...") rather than repeating it.

Front matter:
```yaml
---
title: <setup name>
type: setup
setup_id: SET-...
direction: long | short | either
family: <family>
task_id: <TASK_ID>
generated_by: methodology-researcher
status: draft
version: 0.1
phase: 5
holdout_status: pre_freeze
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
confidence: HIGH | MEDIUM | LOW
tags: [oliver-research, setup]
---
```

Body:
1. `# <Setup name> (SET-...)`, a three-to-five sentence summary (what it is, the thesis, when Oliver uses it), and a facts table: direction, family, parent and children, period seen, Oliver evidence / all evidence, trades by status (taken, missed, rejected, unclear), trades with a documented result, chart records, overall confidence. Compute counts with a script.
2. Twenty-seven numbered sections with exactly these headings: `## 1. Setup name`, `## 2. Alternative terminology`, `## 3. Underlying trading thesis`, `## 4. Suitable market environment`, `## 5. Stock selection requirements`, `## 6. Higher-timeframe context`, `## 7. Intraday structure`, `## 8. Visual recognition characteristics`, `## 9. Mandatory conditions`, `## 10. Optional confirmation`, `## 11. Entry triggers`, `## 12. Entry timing`, `## 13. Invalidation conditions`, `## 14. Stop placement`, `## 15. Risk considerations`, `## 16. Profit-taking logic`, `## 17. Trade management`, `## 18. Disqualifying conditions`, `## 19. Common execution mistakes`, `## 20. Successful historical examples`, `## 21. Failed historical examples`, `## 22. Similar-looking counterexamples`, `## 23. Missed opportunities`, `## 24. Exceptions and discretionary variations`, `## 25. Evolution over time`, `## 26. Supporting evidence references`, `## 27. Confidence and limitations`.

Writing each section:
- Bullet statements, each ending with a tag and IDs, for example: `- Needs bigger bars and heavier volume near the extreme. [EXPLICIT · HIGH] EV-R-20250123-017-a, EV-R-20250212-048-a`. The tag is the classification and confidence of that statement.
- Say whether support is contemporaneous or retrospective when it matters, and mark Oliver's own words in quotes (original language plus gloss).
- Separate mandatory conditions (9), optional confirmation (10), preferences and discretionary variations (24) and disqualifiers (18). Do not promote a preference to a condition. If Oliver's practice varies, say so and show the variants.
- Where nothing is documented, write `UNKNOWN — not documented in the training material (searched: <what>)`. Never fill a gap with general trading knowledge.
- Sections 20, 21 and 23 are tables: `| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |`. A trade is a success or failure example only if its result is documented; trades with unknown results are counted, not listed. Keep decision quality and outcome apart: a well-executed trade that lost belongs in 21 with Oliver's assessment that the decision was sound, if he said so.
- Section 22 lists cases that looked like this setup but were not taken or were named differently, and the feature that separated them (cite both sides).
- Section 25 gives first and last use, changes in wording, conditions or frequency by month, and whether a change looks like a new principle, a market-regime effect or thin evidence.
- Section 26 lists the 10-20 most important evidence IDs with a few words each. Section 27 rates confidence per area (definition, conditions, entries, exits, examples) and states the limits: share of retrospective evidence, sample sizes, missing outcomes, extraction uncertainty.
- Contradictions you find: a `## Contradictions` section after section 27 with `### CON-2NN · title` entries from your range (both sides, evidence, possible explanation, status OPEN or EXPLAINED).
- Length: as long as the evidence supports and no longer. A well-documented parent setup may run to 25-40 KB; a thin child setup may be a few KB with many UNKNOWN fields.

## Finish
Run `python3 OUT/07_Scripts/check_methodology.py OUT/02_Methodology/Setups/<file> --con <your range>` on every file and fix every ERROR. Final reply under 150 words: status per setup, counts, the most important findings and open issues.
