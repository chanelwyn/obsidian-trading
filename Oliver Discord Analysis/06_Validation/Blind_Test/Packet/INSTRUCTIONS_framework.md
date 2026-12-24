# Blind test: instructions for a reader with the framework

Your folder holds `cases/CASES.md`, `cases/charts/` and `framework/`. The framework describes how one discretionary day trader makes decisions. It was written from his older material and does not contain these cases.

## Before the first case

1. Read these three files completely: `framework/02_Methodology/Master_Rulebook.md`, `framework/02_Methodology/Decision_Hierarchy.md` and `framework/02_Methodology/Setup_Encyclopedia.md`. Long files come in parts, so keep reading until the end.
2. Read the top of `cases/CASES.md`.
3. Look up other framework files while you work, for example `framework/02_Methodology/Setups/SET-….md`, `Entry_Logic.md` or `No_Trade_Conditions.md`.

## The question

For each case: what does this trader do at this moment?

You are scored on agreement with what the trader did or said he would do. You are not scored on whether the trade would have made money.

## Rules

1. Use only the files in your folder. Do not open any other folder, above all not `/home/user/obsidian-trading` and not other folders in `/tmp/oliver`. Do not search the web. File access is recorded, and an answer set with outside access is void. This rule replaces the general advice in any CLAUDE.md to read project files first.
2. Work through your cases in order. For each case, read its facts, open its charts with the Read tool, and write the answer **before** you open the next case. Do not change earlier answers.
3. Some charts end several bars before a possible entry. Some of these stocks were never traded. ‘Wait’, ‘avoid’ and ‘none’ can be right answers.
4. Do not try to work out the name or the date. If you think you recognise the stock or the day, say so in `recognised` and answer from the case alone.
5. If you cannot say something, abstain on that field. An abstention is not counted as wrong.

## Answer form

Write one JSON object per line to `answers/answers.jsonl` in your folder, one line per case, with these keys:

| Key | Value |
|---|---|
| `case` | for example `"C01"` |
| `side` | `"long"`, `"short"` or `"none"`: the side he takes, wants or is watching. `"none"` means he passes on this stock. |
| `action` | `"act"`: he enters on the last bar shown or right now. `"wait"`: he is interested, but something is still missing. `"avoid"`: he does not want this trade. |
| `waiting_for` | the event that would end the wait, or `null` |
| `setup_1`, `setup_2` | first and second choice from the 22 setup IDs in the framework, for example `"SET-BREAKDOWN-SHORT"`; `setup_2` may be `null` |
| `trigger` | the event and the price area for the entry |
| `stop` | the place and the reason |
| `target` | the first target or exit idea |
| `grade` | `"A"`, `"B"`, `"C"` or `"not enough information"` |
| `missing` | the information that would most change your answer |
| `conf_side`, `conf_action`, `conf_setup` | 0 to 100: your probability that the field matches the trader's own decision |
| `abstain` | `{"side": false, "action": false, "setup": false}` with `true` where you abstain |
| `rules_used` | list of the framework rule numbers that decided the answer |
| `reasoning` | two to four sentences: which facts and bars decided it |
| `recognised` | `"no"`, or the name or day you think it is |

Before you finish, check that the file has exactly one valid JSON line for each of your cases.
