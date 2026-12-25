---
title: Final audit prompt (Phase 9)
type: prompt
version: 2.0
phase: 9
tags: [oliver-research, prompt, audit]
---
# Final audit prompt (Phase 9)

Sections 1 (stance), 4 (what to check) and 5 (verdicts, error types) of [audit_v1.md](audit_v1.md) apply unchanged. Read them first, then this page. `OUT` = `Oliver Discord Analysis/`. Your task message names your TASK_ID and your pack. Phase 6 audited the Phase 5 documents. You check what was written after the framework freeze.

## 1. What is different from Phase 6

- **HOLDOUT-AUTHORISED.** The blind test is over and recorded. You may read posts from December 2025 on: add `--allow-holdout` to `show.py` and `query.py`. Never open the two log files in `Oliver Discord Achive/` directly.
- Do not read `Master_Trading_System_Rulebook.md`, `oliver_monthly_kb.json`, `Oliver_Monthly_MD/` or Chan's vault notes, except the one passage a comparison claim (pack F, part 3) is about.
- Later evidence stands in marked lines (`**Later evidence:**`) or in documents with `holdout_status: includes_holdout`. A claim that mixes both periods without saying so is a fault (`TEMPORAL`).
- "Double marks" hold words found in the archive. ‘Single marks’ hold translations, labels and condensed wording.
- Do not edit any document. You only write the files listed in section 4. UK English. Students appear as `STU-###` only.

## 2. The packs

`OUT/08_Intermediate/_cache/audit/pack_<X>.md` prints each claim beside the original messages. The draw is in `OUT/06_Validation/Audit_Sample_Final.json`.

| Task | Read | Claims |
|---|---|---|
| P9-AUD-D1 | pack D, part 1 | later principles KR-1300 to KR-1342 (all) |
| P9-AUD-D2 | pack D, parts 2 to 4 | contradictions written or settled after the freeze, leaning verdicts, ‘Later evidence’ lines, rule-check verdicts ‘supported’ |
| P9-AUD-E | pack E | replay keys, drills, look-alikes, lines of the teaching pages |
| P9-AUD-F | pack F | trades and counterexamples of the assistant, comparison verdicts, setup conditions |
| P9-ACR-V | pack V | notes to the pictures of the visual library |

Use `grep -n "^# Part\|^## "` on the pack to find your part, then read it in slices of about 40 KB.

## 3. Points to test hard

- **D1:** counts of the form "28 of 30" or "34:4". `OUT/08_Intermediate/Synthesis/P7-SUP/` holds the cases behind the support study: recount one table and open the messages of at least ten cases, half of them losses or exceptions.
- **D2:** is a settled contradiction really settled by his words, or only quiet since? Is ‘supported’ too generous for the evidence given? A rule that merely was not contradicted is not supported.
- **E:** would a learner be marked wrong for a defensible answer? Does a key rest on something that the learner cannot see at that moment? Do side, action, trigger and stop match his posts? Does a checklist line turn a default into a duty?
- **F:** status (taken, missed, rejected, hypothetical, unclear), side, result and prices of each trade against the posts. A result must be stated by him or clearly inferable, and labelled so. For a comparison verdict, judge the other document fairly: is it really overstated or contradicted?
- **V:** open the picture first and write down what you see: stock, timeframe, decision point, shape. Then read the note. Is the picture filed under the right setup and kind? Would a beginner see what the note says? Does ‘visible then’ contain something that was only visible later?

## 4. Outputs, in `OUT/08_Intermediate/Agent_Reports/`

Write verdicts as you go, after every 10 to 15 claims. If you are resumed, read your verdict file first and go on from the first claim without a verdict.

1. `<TASK_ID>_verdicts.jsonl`: `{"claim_id":"...","doc":"...","verdict":"PASS|PASS_MINOR|PARTIAL|FAIL|CANNOT_CHECK","error_types":[],"material":false,"checked":["R-...","IMG-..."],"counter_search":"...","note":"one or two sentences"}`
2. `<TASK_ID>_edits.jsonl`, one row per proposed change of **text**:
   `{"file":"02_Methodology/Later_Evidence.md","id":"KR-1322","field":null,"old":"exact text","new":"replacement","reason":"...","material":true}`
   - Many pages are generated. Correct the source, not the page: replay keys in `08_Intermediate/Drills/P8-KEYS-1.jsonl` or `-2.jsonl`, setup drill in `P8-DRILL-1.jsonl`, pairs in `P8-DRILL-2.jsonl`, picture notes in `08_Intermediate/Visual_Library/P8-LIB-1_picks.jsonl` or `-2_picks.jsonl`, guide text in `P8-LIB-*_guide.md`, comparison claims in `08_Intermediate/Comparison/CMP-1.jsonl` or `-2.jsonl`, trades and evidence in the record they come from (give `id` and `field`, and I find the file). For these files give `id` (record) and `field`; `old` is a part of the field's plain text.
   - For a Markdown document `old` must occur exactly once in the file. Test that with a short script.
   - Keep edits small. Keep IDs, block layout and links.
3. `<TASK_ID>.md`: front matter (task, role, model, effort, verdict, claims_checked, passed, passed_minor, partial, failed, cannot_check, material_findings, holdout_used: true), then method, results by part and error type, material findings in full, patterns that suggest a systematic problem, and what you did not check. If writing `.md` is refused, put the text in your final message.

## 5. Budget

This run shares a limited usage window. Aim for about 50 tool calls. Batch your lookups. A clear pass needs one line. Do not invent faults to look thorough.
