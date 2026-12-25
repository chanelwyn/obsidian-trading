---
title: Check of the decision-time fields (Phase 9)
type: prompt
version: 1.0
phase: 9
tags: [oliver-research, prompt, temporal-integrity]
---
# Check of the decision-time fields

The assistant shows the fields `market_context`, `selection_rationale`, `thesis` and `plan` of a past trade under the heading ‘known before the decision’. A learner uses them to decide, and only then reads the outcome. The final audit found trades where these fields tell what happened afterwards. Read every trade in your file and take such text out.

## The decision moment

- **taken:** the first entry (`time_et`, if known).
- **missed, rejected, watched:** the moment of the trigger, or of the pass.
- **hypothetical, unclear, student_trade:** the moment that the text describes. If there is none, remove only results and later moves.

## What has to go

- The path after the decision: ‘then a steady slide’, ‘spike to 2.88 later’, ‘broke down to 426 by 10:35’.
- Facts of the whole trading day, when the decision was made during the day: its close, its full volume, the final shape of its daily bar.
- Results and judgements: ‘worked’, ‘failed’, ‘lost’, ‘should have’, ‘the best trade of the day’.
- Any price or time later than the entry.
- Notes about our own work: ‘status line shows’, ‘chart record says’, ‘leak’.

## What stays

- Earlier days, the premarket, the news he had, levels, the opening moves before the entry.
- The trigger itself, up to the moment of the entry (‘breaks 2.60 at 09:50’), if he entered on it.
- His plan, target and stop, even if he wrote them down later.
- The date and the daily position (‘second day after the gap’).

## Rules

- Cut and move text. Never add a fact, a price or an opinion. Small repairs of grammar are fine.
- If you cannot tell whether something was before or after the decision, look at the original messages: `python3 "<OUT>/07_Scripts/show.py" --allow-holdout --msg <id> --context 6`, or `query.py --allow-holdout trade <id>`. If it stays unclear, write the row with `"unsure": true`.
- Most trades are fine. Expect changes in one of ten to one of twenty.

## Output

One JSON line for each **changed field** in the file named in your task message:

`{"trade_id":"TRD-...","field":"market_context","new":"the whole field after the change, or null","afterwards":"the text you took out, as a full sentence","reason":"...","unsure":false}`

`field` is one of `market_context`, `selection_rationale`, `thesis`, `plan.entry`, `plan.stop`, `plan.target`, `plan.size`. Write your rows after every 60 trades or so. At the end, check with a short script that every `trade_id` exists in your input, that the file parses, and that every number in `new` also stands in the old field.
