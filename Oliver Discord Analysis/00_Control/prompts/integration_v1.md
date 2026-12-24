---
title: Phase 7 integration prompt
type: prompt
version: 1.1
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

## 5. P7-NEW: write the later evidence into the method

The rule check found 32 behaviours that no frozen rule covers (`OUT/06_Validation/Rule_Check/RC1_new.jsonl` to `RC4_new.jsonl`). The comparison with the older rulebook and Chan's notes named some more. Turn them into principles, one setup page and one taxonomy entry. Write three files.

**File 1: `OUT/02_Methodology/Later_Evidence.md`**, in the document format of `00_Control/prompts/synthesis_v1.md` section 4 (front matter with `phase: 7`, `holdout_status: includes_holdout`). The numbers are fixed in advance, because other documents are being written at the same time and cite them. Keep number and subject; choose a better title if the evidence asks for it. If an entry does not hold up, keep the number and write the block with `**Confidence:** LOW` and say plainly what is missing.

| Number | Subject | Where to start |
|---|---|---|
| KR-1320 | Trapped buyers: a gap to or under their likely stops | TME 2026-03-17, DVLT 2026-03-19; EV-R-20260318-004-a, -009-a, -015-a, -019-a, -023-a, -025-a, EV-R-20260320-007-a, -010-a |
| KR-1321 | Trapped shorts: squeeze after a collapse, or on day 3 | TPET 2026-03-05, BIAF 2026-03-17; EV-R-20260306-004-a, -006-a, -010-a, EV-R-20260318-029-a |
| KR-1322 | Offering news: a priced offering sets a level, an at-the-market offering does not | LAES, SIDU; EV-R-20260317-007-a, -012-a, EV-R-20251224-010-a; earlier: CODX 2025-10-28, CLF 2025-10-30, KR-0216, KR-0404 |
| KR-1323 | The offering price as target and turning area | EV-R-20260421-005-a, -010-a, EV-R-20260317-017-a, JOBY 2026-01-29 |
| KR-1324 | Halts: the third-halt bounce, and how much to hold into a halt | ABTC 2025-12-02; earlier halt rules (KR-0076) |
| KR-1325 | Measured move to find an exhaustion area | IBRX 2026-03-24 (EV-R-20260325-021-a), ASML 2024-10-15 (EV-R-20241016-015-a) |
| KR-1326 | Capitulation in stages: starter, volume bar, adds; easy and hard mode | IBRX; EV-R-20260325-015-a, -019-a, -021-a, -030-a, -031-a, -035-a, -051-a |
| KR-1327 | Stop width follows the reward still open | EV-R-20260321-008-a, EV-R-20260227-009-a, -012-a, EV-R-20251218-002-a, EV-R-20260410-006-a |
| KR-1328 | Reward fixed before the entry, then managed on price action | EV-S-20251220-003-a, EV-S-20260211-002-a, -003-a, -008-a |
| KR-1329 | No follow-through while he watches the tape: out; strong follow-through: sit | EV-S-20260131-028-a, -028-c |
| KR-1330 | One idea, many executions, one trade | DVLT 2026-01-12: EV-R-20260113-034-a to -047-a; EV-R-20260424-011-a |
| KR-1331 | Habits of one stock: trade the repeat | DVLT; EV-R-20260113-014-a, -017-a, -021-a, EV-R-20260116-005-a, -011-a |
| KR-1332 | Attention is a limit: one easy A+ name, and do not leave it after one leg | EV-R-20260130-015-a, EV-R-20260214-008-a, EV-R-20260418-016-a, EV-S-20260131-036-a, -041-a |
| KR-1333 | Swing as an extension: planned on the daily chart, exited on the daily chart, sized in shares | search `swing` in the later posts; KR-0077 |
| KR-1334 | Consolidation yardsticks from the course slides | posts of 2026-02-08 (images: open them) |
| KR-1335 | The sheet before the session: day risk, view, grade and plan per name | EV-S-20260205-003-a, -003-b, -003-c |
| KR-1336 | Scanner hits are candidates, never entries; settings are personal | EV-S-20260319-049-a, -053-a, -066-a |
| KR-1337 | Names that follow a future rank low | EV-S-20260320-002-a, -005-a, -010-a |
| KR-1338 | Back side: confirmed when the daily bar breaks the prior daily bar low | EV-R-20251212-004-a, EV-R-20260107-003-a, EV-R-20260305-010-a; KR-0026 |
| KR-1339 | Day of an index breakdown: look for breakdowns that can be chased | EV-R-20260213-009-a, -011-a; KR-0048 |
| KR-1340 | Day 3: early entry over a shared high of days 2 and 3 | search `day 3` in the later posts; KR-0027 |
| KR-1341 | Over-extended three-leg run into yesterday's high: short without a named climax | EV-R-20251218-013-a, -017-a, -018-a; KR-0047, CON-202 |
| KR-1342 | Learn one easy setup first, then size, then further setups | EV-S-20260607-006-a, -007-a, -009-a, -012-a |

For each block: read the original messages with their neighbours, open the charts where a mark or a bar decides, and look for earlier support and for counterexamples in the training evidence (`query.py --allow-holdout find`). Say when support comes from one stock or one week only: that is `LOW`, or `MEDIUM` with a clear general statement by Oliver. State whether a post came before or after the outcome. Do not repeat what `Support_After_a_Fall.md` already says; link to it. After the principles add a short table ‘What this changes in the frozen rules’: rule number, what the later evidence adds, narrows or contradicts, and the reason (start with the three contradicted conditions in `06_Validation/Holdout_Rule_Check.md`). Options income and platform settings are out of scope; one line in ‘Limits’ is enough. At most 4,000 words plus tables. New contradictions, if you must: CON-430 to CON-439.

**File 2: `OUT/02_Methodology/Setups/SET-TRAPPED-GAP.md`**: a setup page with all 27 sections in the format of `00_Control/prompts/encyclopedia_v1.md` (use a present page such as `SET-RANGE-SCALP.md` as a model for a thin setup). `phase: 7`, `holdout_status: includes_holdout`, confidence LOW or MEDIUM. The name is a label from Chan's notes, not Oliver's word: say so and give his own words. Family `opening`, direction `short` unless the evidence says otherwise. Two wins in one week are thin: write `UNKNOWN` where nothing is documented, above all for the stop. Separate it clearly from an opening drive, an opening range break and a breakdown, and name the case where the gap is much too large.

**File 3: `OUT/08_Intermediate/Synthesis/P7-NEW/taxonomy_entry.json`**: one object with the keys `setup_id`, `name`, `direction`, `family`, `parent` (null), `aliases`, `label_patterns` (Python regexes that match only his labels for this idea, for example in `setup_labels_raw`), `working_definition`, `distinguishing_features` (each with an evidence ID), `related_setups`, `key_evidence_ids`, `confidence`, `confidence_reason`. Same style as the entries in `02_Methodology/setup_taxonomy.json`.

Check at the end: every ID exists; `python3 OUT/07_Scripts/check_quotes.py --strict` finds none of your quotations missing (it checks all documents; look only at yours). Reply under 180 words: files, count per confidence level, which entries failed or were weakened, the three most important findings, open issues.
