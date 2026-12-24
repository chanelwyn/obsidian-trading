---
title: Phase 7 integration prompt
type: prompt
version: 1.0
phase: 7
tags: [oliver-research, prompt, integration]
---
# Phase 7 integration prompt

The framework is frozen, the blind test and the rule check are recorded (`06_Validation/Holdout_Evaluation.md`). Now the evidence from 1 December 2025 to June 2026 joins the knowledge base. `OUT` = `Oliver Discord Analysis/`. Your task message names your TASK_ID; only that section below is yours.

## 1. Rules for every task

- You may use both evidence sets. `/tmp/oliver/p7/EVIDENCE.md` holds the whole later evidence by trading date (913 lines). For earlier evidence use the digests in `OUT/08_Intermediate/Synthesis/` (`trades_digest.tsv`, `evidence_digest.tsv`, `setup_<SLUG>.tsv`; filter them, do not load them whole).
- Tools, from `OUT/07_Scripts`: `python3 query.py --allow-holdout ev|find|trades|trade|chart|session ...`, `python3 show.py --msg <ids> --context 3 --allow-holdout`, `python3 show.py --search "<regex>" --author OLIVER --limit 30 --allow-holdout`. `query.py chart` gives the image path; open the image with Read when a claim depends on it. Batch your lookups.
- Classification, confidence and timing follow `OUT/00_Control/RESEARCH_SCHEMA.md` (read its sections on evidence and timing). Most posts are written after the session: say so where it matters.
- Never invent prices, fills, results or motives. UNKNOWN stays UNKNOWN. A chart mark is no proof of a fill.
- "Double quotes" only for his exact words. ‘Single quotes’ for translations and your own labels. UK English, plain words, short sentences. Students only as `STU-###`. No advice, no performance promises.
- Copy IDs, never build them. Check at the end by script that every ID exists.
- Do not edit methodology documents or `01_Data/`. Write only the files named in your section. No other agents, no git commits.
- Do not open `06_Validation/Blind_Test/Answers` or the older rulebook files.

## 2. P7-ESCH: settle the open questions of the later evidence

`/tmp/oliver/p7/ESCALATIONS.md` lists 29 questions raised by the extraction agents. For each, read the named messages with their neighbours and open the images where the question is about a mark. Decide what the evidence supports. Prefer the weaker claim: if marks may be teaching marks, the trade stays `unclear`.

Write `OUT/08_Intermediate/Synthesis/P7-ESCH/escalations.md`: front matter, one line on the method, then the table `| ESC-ID | evidence | VERDICT | resolution |` with VERDICT = `RESOLVED` or `UNRESOLVED`, and the resolution in at most 70 words, naming what stays unknown.

If a record must change, write `OUT/08_Intermediate/Holdout/Agent_Reports/P7-ESCH_corrections.jsonl`, one line per field: `{"record_id":"TRD-...","file":"Oliver Discord Analysis/08_Intermediate/Holdout/Monthly_Analysis/<batch>/trades.jsonl","field":"status","old":"...","new":"...","reason":"...","severity":"minor|major","reviewer":"P7-ESCH"}`. Find the file with grep. `old` must equal the present value. Also check one known conflict: the NFE trade of 18 March 2026 is `taken` in one batch and `unclear` in another. Also list in the report every message that a student wrote although the export shows Oliver's account (candidates: S-20260131-001, S-20260301-001 to S-20260301-004), with the reason.

## 3. P7-CON: what the later evidence does to the contradictions

`/tmp/oliver/p7/OPEN_CONTRADICTIONS.md` lists 53 contradictions that were open at the freeze. Read all of EVIDENCE.md, then decide for each: `SETTLED` (he now says or consistently does one side, or names the condition that separates both), `LEANS` (later evidence favours one side, name it), `STILL_OPEN` (new evidence on both sides), `NO_NEW_EVIDENCE`. Be strict with `SETTLED`: one trade settles nothing, a clear statement of the separating condition can.

Then look for new contradictions: later posts against each other, or against the frozen rules (start with the `against` fields in `OUT/06_Validation/Rule_Check/RC*.jsonl` and `Audit.jsonl`). Log only real conflicts that affect a trading decision, at most twelve, with IDs from CON-400 up.

Write `OUT/08_Intermediate/Synthesis/P7-CON/con_updates.jsonl`: `{"con_id":"CON-041","verdict":"LEANS","side":"which position, in at most 12 words","text":"at most 45 words","evidence":["EV-..."]}`, and `new_contradictions.jsonl`: `{"con_id":"CON-400","title":"A versus B","position_a":"...","position_b":"...","explanation":"...","status":"OPEN|EXPLAINED","impact":"high|medium|low","evidence":["EV-..."]}`.

## 4. P7-SUP: which side at a support after a hard fall?

The blind test showed the framework's main gap. A stock has fallen hard and sits at or near a support. Sometimes Oliver buys the bounce, sometimes he shorts the break, sometimes he waits for one of them, and the framework readers often picked the other side (cases DCH 2026-02-13, DVLT 2025-12-23, IBM 2026-04-23, GUTS 2026-01-29, NFE 2026-03-18, NTSK 2026-03-12; see `Holdout_Evaluation.md`).

1. Build the case list from **both** periods: every documented decision by Oliver in this situation, whatever the result, including misses, passes and waits. Include drives and flushes at the open, gap-downs into or below daily support, all-day fades into the day low, and later legs after a base. Note per case only what is documented: side and status, kind of support (daily, prior day, premarket, day low, round number, offering price, measured move), the state of the daily chart, how far and how fast the fall was (his words, or measured on the chart), volume, base or no base before the decision, news, market, shortability, time, what he waited for, what he said decided it. Unknown fields stay `null`.
2. Compare: which conditions separate ‘buy’, ‘short the break’ and ‘wait’? Give counts for and against each condition, from cases where the field is known. Look for the cases that break each pattern.
3. Read the original messages and look at the charts for at least the 25 most telling cases.
4. Write the result as a **decision guide**, not as a mechanical rule: the questions in the order in which they seem to matter, what each answer pointed to in the documented cases, how sure this is, and when the honest answer is ‘wait’ or ‘not enough information’.
5. Test it on the six blind-test cases above and on at least ten cases that you did not use to form it. Say where it still fails. This test is not blind.

Write `OUT/08_Intermediate/Synthesis/P7-SUP/cases.jsonl` (one line per case: `case_id` = trade or evidence ID, `trading_date`, `ticker`, `decision`, the fields above, `evidence`, `charts`, `split`: training or holdout) and `OUT/02_Methodology/Support_After_a_Fall.md` in the document format of `00_Control/prompts/synthesis_v1.md` section 4 (front matter with `phase: 7`, `holdout_status: includes_holdout`), principles from KR-1300 to KR-1319, contradictions from CON-420. Sections: Purpose and scope · Summary · The decision guide · Principles · Compared cases (six to eight pairs in a table) · Test · Limits and open questions · Related documents. At most 2,600 words plus tables.
