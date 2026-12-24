---
title: Phase 7 comparison prompt
type: prompt
version: 1.0
phase: 7
tags: [oliver-research, prompt, comparison]
---
# Phase 7 comparison prompt

Until now nobody in this project was allowed to use the older summaries of Oliver's method, so that the reconstruction would rest on his own posts. The reconstruction is frozen and the blind test is recorded, so the comparison can start. `OUT` = `Oliver Discord Analysis/`.

## 1. What you compare

Your task message names the documents to check (‘the older documents’). They are not evidence. Some were written by a language model from the same posts, some are Chan's own trading notes. Compare them with:

- `OUT/02_Methodology/Master_Rulebook.md` (60 master rules, KR-0001 to KR-0089) and the setup pages in `OUT/02_Methodology/Setups/`;
- `OUT/06_Validation/Rule_Check/*.jsonl`: what the posts from December 2025 on add to each rule;
- the evidence itself, which decides every disagreement.

## 2. Tools

`cd "/home/user/obsidian-trading/Oliver Discord Analysis/07_Scripts"`, then:

- `python3 query.py --allow-holdout find --text "<regex>" [--ticker X] [--from 2025-01-01 --to 2025-01-31] [--limit 20]` (evidence records), `query.py --allow-holdout trades --ticker X`, `query.py --allow-holdout trade <ids>`, `query.py --allow-holdout chart <IMG ids>`;
- `python3 show.py --search "<regex>" --author OLIVER --limit 30 --allow-holdout` (original text), `python3 show.py --msg <ids> --context 4 --allow-holdout`.

Batch several lookups in one call. Oliver writes English and Cantonese, so search in both, and search the ticker with the date where an example is named.

## 3. Verdict for each claim

Split the document into single claims: a rule, a condition, a number, a dated example. Give each one verdict:

| Verdict | Meaning |
|---|---|
| `CONFIRMED` | His posts say or show it, with the same strength. |
| `OVERSTATED` | There is something in his posts, but the document makes it stricter, more general or more certain than he does (for example ‘always’, ‘never’, a hard rule made of one remark). |
| `FALSE_PRECISION` | The idea is his, the number, threshold or formula is not in his posts or comes from a single case. |
| `CONTRADICTED` | His posts say or show the opposite, or the example is wrong (ticker, date, side, price, result). |
| `NOT_FOUND` | You searched in both languages and by ticker and date, and nothing supports it. |
| `OWN_ADDITION` | Only for Chan's notes: general trading practice or Chan's own rule that does not claim to come from Oliver. |

Also say what our reconstruction does with the claim: `same`, `differs` (say how), or `missing` (his posts support it, but no KR rule or setup page has it: this is a gap to repair).

Do not soften a verdict because the document reads well, and do not look for faults to seem thorough. When a claim holds, one line is enough.

## 4. Output

Write JSON lines to the file named in your task, and append after about every 15 claims:

`{"n":1,"doc":"...","section":"...","claim":"the claim in at most 30 words","verdict":"OVERSTATED","ours":"same|differs|missing","kr":["KR-0047"],"evidence":["EV-...","R-..."],"note":"at most 40 words: what his posts say"}`

- `evidence`: the records that decide the verdict, copied, never built. For `NOT_FOUND`, put what you searched into `note`.
- Words in "double quotes" are his exact words; translations and labels take ‘single quotes’. UK English, plain words. Students only as `STU-###`. No advice, no promise about results.

Then write the summary file named in your task: counts per verdict, the disagreements that would change a trading decision (at most ten, each with evidence), the gaps in our reconstruction (every `missing`), and what you did not check.

Do not edit any other file. Do not start other agents. Do not commit to git.
