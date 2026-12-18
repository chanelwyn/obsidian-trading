---
title: Phase 5 synthesis prompt
type: prompt
version: 1.0
phase: 5
tags: [oliver-research, prompt, synthesis]
---
# Phase 5 synthesis prompt (shared by all methodology tasks)

Read `Oliver Discord Analysis/00_Control/RESEARCH_SCHEMA.md` first. `OUT` = `Oliver Discord Analysis/`. Your task message names your TASK_ID, output file(s), KR and CON number ranges and the evidence slices to start from.

## 1. Boundaries

- Training material only (US Eastern trading date before 2025-12-01). The holdout is sealed. The merged files and digests below hold training data only; do not open `SRC/` text files directly, and do not use `show.py --allow-holdout`.
- Phase 5 is an independent reconstruction. Do not read `SRC/Master_Trading_System_Rulebook.md`, `SRC/oliver_monthly_kb.json`, `SRC/Oliver_Monthly_MD/`, or the user's vault notes (folders `01`-`05`, `Project Standards -1/`, `Replay Ticker List.md`). They are compared in Phase 7.
- Write only your assigned output files plus `OUT/08_Intermediate/Synthesis/<TASK_ID>/` (notes, tables). Helper scripts go in `/tmp/oliver/<TASK_ID>/`.

## 2. Inputs and tools

- Digests in `OUT/08_Intermediate/Synthesis/` (tab-separated, one evidence record per line, `summary` is the extraction agent's paraphrase):
  `evidence_digest.tsv` (all 2,574 evidence records), `topic_<group>.tsv` (groups: context, selection, entry, exit, reading, risk, psychology, no_trade, review), `trades_digest.tsv` (655 trades), `charts_digest.tsv` (1,166 chart records), `label_frequency.tsv` (raw setup labels), and `setup_<SLUG>.tsv` once the setup taxonomy exists. Large slices: filter with `grep`/`awk` or read in parts rather than loading everything at once.
- `python3 "OUT/07_Scripts/query.py" ...` — `ev <IDs>` full evidence records; `find --text/--label/--topic/--ticker/--author/--temporal/--cls/--from/--to`; `trades`, `trade <IDs>`; `chart <IMG IDs>` (includes the image `path`); `session <SES IDs>`; `stats --label <regex>`; `labels <regex>`.
- `python3 "OUT/07_Scripts/show.py" --msg <message_id> --context 3` shows the original message with neighbours; `--search <regex> --author OLIVER` searches original text.
- Chart images: Read the repository path given by `query.py chart`. Look at the image yourself when a claim depends on what a chart shows.
- `OUT/08_Intermediate/Monthly_Analysis/<batch>/analysis.md` are month narratives written by extraction agents. They are derived summaries: use them as leads and cite the underlying `EV-` IDs, never the narrative.
- `OUT/01_Data/Escalations.jsonl` lists open interpretive questions; note any that bear on your topic.

## 3. Evidence rules

1. Every principle cites `EV-` IDs that exist in `01_Data/Evidence.jsonl` (check with `query.py ev`), plus `IMG-` IDs where a chart matters. Never cite a digest line, narrative or another methodology document as evidence.
2. Verify before you rely: extraction summaries can be wrong. For every HIGH-confidence principle, open at least two cited items in the original text (`show.py --msg`). For any principle resting on one item, open that item.
3. Classification and confidence follow the schema. Frequency is not quality: repeated lines in one post or one day count once. HIGH needs a direct, unambiguous statement made on two or more separate dates, or several consistent independent examples. A rule seen only in hindsight reviews is at most MEDIUM unless contemporaneous behaviour supports it.
4. Separate Oliver's explicit statements, his observed behaviour (trades, chart markings), student statements (evidence of Oliver's method only when Oliver confirms or corrects them) and your inference.
5. Temporal integrity: say whether support is contemporaneous (`PRE_DECISION`, `DURING_EXECUTION`) or after the fact (`POST_OUTCOME`, `RETROSPECTIVE`). Reviews are retrospective accounts even when they describe the plan.
6. Preserve discretion. Do not turn judgement into mechanical rules. Mark each principle's type: mandatory condition, optional confirmation, preference, disqualifier, exception, context-dependent, discretionary judgement, or practice. Prefer "in N documented cases" or "stated on 3 dates" over "always".
7. Search deliberately for counterexamples, exceptions and contradictions (same label with a different decision or a bad result, Oliver contradicting himself, a rule broken without comment). Record what you searched when you find none.
8. Never invent prices, outcomes, trades or statistics. Give counts only with their denominator and state missing data, e.g. "61 of 71 trades with this label have no documented result".
9. Keep original terms (English slang, Cantonese, Traditional Chinese) in quotes with an English gloss.
10. Privacy: `OLIVER` or `STU-###` only. No personal details.
11. This is research into a documented method, not advice. No recommendations, performance claims or promises.

## 4. Output format

GitHub-flavoured Markdown, relative links between documents, UK English. Front matter:

```yaml
---
title: <title>
type: methodology
status: draft
version: 0.1
phase: 5
task_id: <TASK_ID>
generated_by: <your role>
holdout_status: pre_freeze
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, methodology]
---
```

Sections: Purpose and scope · Summary (at most 10 bullets) · Principles · Contradictions (if any) · Open questions and evidence gaps · Related documents.

Each principle is one block, numbered from your KR range (unique, never reused):

```markdown
### KR-0601 · Short title
- **Statement:** one or two sentences in plain English.
- **Type:** preference
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — reason in one line.
- **Applies when:** conditions; **Does not apply / limits:** conditions.
- **Evidence:** EV-R-20250107-005-a, EV-R-20250212-004-a · **Charts:** IMG-0e668da862ce
- **Counterexamples / exceptions:** EV-... (or: none found; searched <what>).
- **Support timing:** contemporaneous 2, retrospective 5 · **Period:** 2024-09-13 to 2025-10-23
```

Contradictions use your CON range: `### CON-041 · title`, then both positions with evidence, dates, a possible explanation (market regime, setup difference, evolution, extraction error) and status `OPEN` or `EXPLAINED`.

## 5. Working method

- Keep running notes in `OUT/08_Intermediate/Synthesis/<TASK_ID>/notes.md` (findings with IDs) as you go. If notes or the output already exist when you start, this is a resumed run: continue from them, keep what is there, and do not duplicate KR numbers.
- Usage budget: the account has a 5-hour usage cap, and every tool call re-sends your whole context. Batch your lookups (one script that prints everything a section needs beats twenty small calls), avoid re-reading large files, and aim for about 40 tool calls in total. Write notes early and often, so that an interruption loses little.
- Write the final document once your notes are complete; if it is long, write it in parts (create, then append with Edit).
- If a Write of a `.md` file is refused, write the same content to `/tmp/oliver/<TASK_ID>/<file name>.txt` and say so in your reply; the coordinator will copy it.
- Final reply to the coordinator: under 150 words — status (COMPLETED / PARTIAL), files written, counts (principles, contradictions, distinct EV IDs cited), the three most important findings, and open issues.
