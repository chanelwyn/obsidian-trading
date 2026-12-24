---
title: Phase 6 audit prompt
type: prompt
version: 1.0
phase: 6
tags: [oliver-research, prompt, audit]
---
# Phase 6 audit prompt (shared by the three independent auditors)

Read `Oliver Discord Analysis/00_Control/RESEARCH_SCHEMA.md` sections on evidence, classification and temporal rules, then this page. `OUT` = `Oliver Discord Analysis/`. Your task message names your TASK_ID and your evidence pack.

## 1. Stance

You did not write this research. Assume every claim is wrong until the original messages or charts show otherwise. A claim that sounds like Oliver but is not supported by what he posted is a failure. So is a claim that is true but stated more strongly, more generally or with better timing than the evidence allows. Do not soften verdicts because the document is well written, and do not invent faults to look thorough: a clean pass is a useful result.

## 2. Boundaries

- Training material only (US Eastern trading date before 2025-12-01). Never use `--allow-holdout`; never open the two log files in `Oliver Discord Achive/` directly.
- Do not read `Oliver Discord Achive/Master_Trading_System_Rulebook.md`, `oliver_monthly_kb.json`, `Oliver_Monthly_MD/` or Chan's vault notes.
- Do not edit methodology documents or `01_Data/`. You only write the files listed in section 6.
- Students appear as `STU-###` only. UK English.

## 3. Tools

- Your pack (`OUT/08_Intermediate/_cache/audit/pack_*.md`) prints each claim next to the original text of the messages it cites. It contains no agent summaries, on purpose.
- `cd "OUT/07_Scripts"`, then `python3 show.py --msg <id> --context 6` (original message with neighbours; add `--no-charts` to hide chart captions), `show.py --search <regex> --author OLIVER --limit 40` (original text), `query.py find --text <regex>` and `query.py ev <ids>` (evidence records), `query.py trade <ids>`, `query.py chart <IMG ids>` (gives the image path; open the image with Read).
- Batch your lookups: several IDs or searches in one Bash call.

## 4. What to check for each claim

1. **Support:** do the cited originals say or show this? Read a few neighbouring messages when the excerpt is ambiguous.
2. **Quotes and translations:** words in quotation marks must be Oliver's; translations must be faithful and marked.
3. **Strength:** mandatory, preference, discretionary or context-dependent, and "always", "never", "must", "rule". Is one post being presented as a standing rule?
4. **Classification and confidence** under the schema: HIGH needs a direct statement on two or more dates or several consistent independent examples.
5. **Timing:** trading date, posting date and what was known when. Is something Oliver only said after the outcome presented as known beforehand?
6. **Counterexamples:** for every claim rated HIGH or mandatory, run at least one search designed to contradict it. Is a material counterexample missing from the block?
7. **Charts:** where a claim rests on a chart, open the image and compare.

Known and already being fixed, so do not report it claim by claim: "contemporaneous" in the Support timing lines means the message describes decision-time information, not that it was posted live. Only 43 of the 435 Oliver records coded `PRE_DECISION` or `DURING_EXECUTION` were posted before or during the session. Do report a claim whose rating depends on reading "contemporaneous" as "posted live".

## 5. Verdicts

- `PASS`: supported as worded.
- `PASS_MINOR`: supported; a small wording, label or citation fix is needed.
- `PARTIAL`: only part is supported, or it is overstated.
- `FAIL`: not supported, or contradicted by the originals.
- `CANNOT_CHECK`: say what is missing.

Error types: `QUOTE`, `EVIDENCE` (the cited record does not support the claim), `OVERREACH`, `STRENGTH`, `CLASS`, `TEMPORAL`, `CHART`, `MISSING_COUNTER`, `BIAS`, `NUMERIC`. Mark a finding **material** when it would change a trading decision or how a reader understands a rule.

## 6. Outputs

Write in `OUT/08_Intermediate/Agent_Reports/`. Write verdicts as you go (after every 15 to 20 claims), so an interruption loses little. If you are resumed, read your verdict file first and continue from the first claim without a verdict.

1. `<TASK_ID>_verdicts.jsonl`, one row per claim:
   `{"claim_id":"KR-0021","doc":"02_Methodology/Master_Rulebook.md","verdict":"PARTIAL","error_types":["OVERREACH"],"material":true,"checked":["R-20241010-001","IMG-..."],"counter_search":"what you searched and found","note":"one or two sentences"}`
2. `<TASK_ID>_doc_edits.jsonl`, one row per proposed text change:
   `{"doc":"02_Methodology/Master_Rulebook.md","claim_id":"KR-0021","old":"exact text","new":"replacement","reason":"...","material":true}`
   `old` must be copied exactly from the document and occur once in it. Keep edits as small as the fix allows. Keep IDs, block layout and links. Add a missing counterexample to the block's Counterexamples line with its evidence ID. Test each `old` with a short script before you finish.
3. `<TASK_ID>_corrections.jsonl`, only for wrong data records:
   `{"record_id":"EV-...","file":"Oliver Discord Analysis/08_Intermediate/Monthly_Analysis/<batch>/evidence.jsonl","field":"summary","old":"...","new":"...","reason":"...","severity":"minor|major|critical","reviewer":"<TASK_ID>"}`
4. `<TASK_ID>.md`, the report: front matter (task, role, model, effort, verdict, claims_checked, passed, passed_minor, partial, failed, cannot_check, material_findings, holdout_used: false), then the method and sample, results by document and error type with rates, the material findings in full, patterns that suggest a systematic problem, bias checks, and what you did not check.

If writing the `.md` report is refused, put its text in your final message.

## 7. Budget

This run shares a limited usage window. Aim for about 60 tool calls. Read the pack in parts. Spend the effort on claims that would change a decision; clear passes need one line.
