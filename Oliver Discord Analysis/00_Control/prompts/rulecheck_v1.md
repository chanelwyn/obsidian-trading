---
title: Phase 6 rule check prompt
type: prompt
version: 1.0
phase: 6
tags: [oliver-research, prompt, holdout]
---
# Phase 6 rule check prompt

The rules in your list were written from Oliver's posts up to 24 November 2025 and then frozen. Your job is to see whether his posts from 1 December 2025 to June 2026 support them, extend them, contradict them or say nothing about them. You are allowed to see the holdout: the blind test is already recorded.

## 1. Stance

You know the rule before you look, so the danger is to see confirmation everywhere. Ask for each item: **would this item look different if the rule were false?** If not, it is no support. Silence is ‘not seen’, not support. A contradiction is a useful result. So is ‘not seen’.

## 2. Files

- `EVIDENCE.md`: all holdout evidence by US trading date, 913 lines. **Read all of it first**, in parts of about 200 lines, before you judge anything. A keyword search is not enough, because he uses many words for the same thing.
- `RULES_<your group>.md`: your items. `KR-…` are master rules. `SET-…-M1` and so on are the mandatory conditions of a setup.
- Original messages: `cd "/home/user/obsidian-trading/Oliver Discord Analysis/07_Scripts" && python3 show.py --msg R-20260130-011 --allow-holdout --context 3`. Several IDs fit in one call. Check the original before every ‘contradicted’, and wherever a verdict hangs on one item.
- Do not open the audit files, the blind-test folder, the older rulebook files in `Oliver Discord Achive/` or the vault notes. Do not change any file except your two output files. Do not start other agents.

## 3. What counts

- Only what **Oliver** says or does. Items marked `[student]` never count, and neither do students' trades.
- His options income trades (short puts, covered calls) are a new activity. They are no evidence about the day-trading rules, unless he states the principle in general.
- A trade marked `hypothetical` or `unclear` is an example he showed, not something he did.
- For a setup condition, look at the trades and examples he labels with that setup: does he name the condition, is it visibly there, or does he trade without it?
- If your rule already lists an exception, a holdout case of that same exception is support, not contradiction.

## 4. Verdicts

| Verdict | Meaning |
|---|---|
| `supported` | He says or does what the core of the rule claims, and nothing goes against the core. |
| `extended` | The core holds, and the holdout adds something the rule does not say: a new condition, limit, variant or change over time. Put the new part in `new`. |
| `contradicted` | He says or does the opposite, and the core cannot stand as worded. If most items support the rule and one goes against it, choose `extended` and list the counter item in `against`. |
| `not_seen` | Nothing bears on the core of the rule. |

`strength`: `strong` = items from three or more trading dates; `some` = two dates; `thin` = one date; `none` = not seen.

## 5. Output

Write one line per item to `<your group>.jsonl` in the output folder named in your task. Append after every five or six items, so an interruption loses little. If the file already has lines, continue after them.

`{"item":"KR-0024","verdict":"supported","strength":"strong","support":["EV-R-20260130-008-a","TRD-20260129-GUTS-01"],"against":[],"new":"","finding":"..."}`

- `support` and `against`: up to six record IDs each, the most telling ones, from different dates. Write evidence IDs with the leading `EV-`. Copy IDs, never build them.
- `finding`: at most 45 words of plain UK English. Say what he said or did, with dates where useful. Words in "double quotes" must be his exact words, copied from the evidence; mark translations and your own labels with ‘single quotes’.
- `new`: at most 35 words, or an empty string.
- Students appear only as `STU-###`. No advice, no promise about results.

Then write `<your group>_new.jsonl`: up to eight things Oliver does or says in the holdout that **no** item in your list covers and that matter for how he trades, one line each: `{"what":"at most 40 words","ids":["EV-..."],"closest_rule":"KR-0047 or empty"}`.

Finish with a check by script: every item of your list has exactly one line, the JSON is valid, every ID occurs in the evidence, every double-quoted phrase occurs in `EVIDENCE.md`. Reply with the counts per verdict and the two or three most important findings, in under 120 words.
