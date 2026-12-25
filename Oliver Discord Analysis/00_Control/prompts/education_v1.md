---
title: Manual mastery prompt
type: prompt
version: 1.0
phase: 8
tags: [oliver-research, prompt, education]
---
# Manual mastery prompt (Phase 8)

`OUT` = `Oliver Discord Analysis/`. Goal: a learning system with which one person can learn to **see, decide and review** as Oliver documents it, without an assistant. The learner trades US stocks on their own, reads charts already, and keeps an Obsidian vault. Write for daily use: short, concrete, one screen per checklist.

## Rules

- Every rule in your files names its source: `KR-####`, a setup page, or a case. Take rules only from the inputs below. If the archive does not document something, say `UNKNOWN` or leave it out; never fill the gap with general trading knowledge. Your own teaching devices (order of study, scoring, drills) are allowed: call them ‘teaching design’, not Oliver's method.
- Keep the grade of each rule: ‘he always states it’, ‘he prefers it’, ‘it depends on …’. No hard numbers that he does not give.
- Judge decisions, not profit. No advice, no performance promises, no win rates. Progress is measured by agreement with documented decisions, by complete reasons, by waiting when waiting is right, and by honest reviews.
- No answer may be visible in an exercise or in a file that a learner reads before the exercise. In your files name the replay sets, not their answers.
- Exact words of Oliver in "double quotes", copied from the documents; everything else in ‘single quotes’. UK English, short sentences, plain words. Students only as `STU-###`.
- Times are New York time. Tell the learner once how to convert.
- Relative Markdown links that work on GitHub and in Obsidian (`../02_Methodology/Master_Rulebook.md`). Link only to files that exist or that are named below. Link to headings only if you have checked the anchor.
- Front matter: `title`, `type: guide`, `status: draft`, `version: 0.1`, `phase: 8`, `generated_by: education-designer`, `holdout_status: includes_holdout`, `tags: [oliver-research, mastery]`.
- Batch lookups; aim for about 40 tool calls. No other agents, no git commits, no edits outside your files. Do not open `06_Validation/Blind_Test/Answer_Key.json` or `Answers/`.

## Inputs

- `OUT/02_Methodology/Master_Rulebook.md` (read all of it), `Decision_Hierarchy.md`, `Setup_Encyclopedia.md` (index of 22 setups with one-line summaries); then as needed `No_Trade_Conditions.md`, `Risk_Management.md`, `Psychology.md`, `Entry_Logic.md`, `Exit_Logic.md`, `Trade_Management.md`, `Market_Context.md`, `Stock_Selection.md`, `Setups/SET-*.md`, `Discretionary_Reasoning.md`, `Strategy_Evolution.md`.
- What December 2025 to June 2026 changed: `OUT/06_Validation/Holdout_Rule_Check.md` (verdict per rule), `OUT/06_Validation/Holdout_Evaluation.md`, `OUT/02_Methodology/Support_After_a_Fall.md` (new; matters most). Three conditions are no longer mandatory: SET-BOUNCY-BALL-M5, SET-BOUNCY-BALL-SHORT-M1, SET-OPENING-RANGE-BREAK-M2. Treat them as preferences.
- New rules KR-1320 to KR-1342 are being written now in `OUT/02_Methodology/Later_Evidence.md`. Their subjects are fixed in the table of `00_Control/prompts/integration_v1.md` section 5. You may cite the numbers with these subjects; raw findings are in `OUT/06_Validation/Rule_Check/RC*_new.jsonl`.
- The learner's own notes (read, never edit): `03 Replay/Practice Roadmap.md` (ten levels), `01 Live Trading/*.md`, `04 Review/*.md`, `02 Setup Card/*.md` in the repository root; `OUT/08_Intermediate/Comparison/CMP-2.md` compares them with the archive and suggests a benchmark replay for the levels without one.
- Practice material that scripts build (link to it, do not write it):
  - `OUT/04_Manual_Mastery/Replay_Exercises/README.md` and four sets of blind replays: `Set_1_Before_the_Open.md` (C04, C08, C12, C14, C17, C25, C26, C30), `Set_2_First_Minutes.md` (C01, C05, C09, C11, C16, C23, C27, C32, C34), `Set_3_To_Ten_Past_Ten.md` (C03, C06, C10, C20, C28, C31, C33), `Set_4_Later_in_the_Day.md` (C02, C07, C13, C15, C18, C19, C21, C22, C24, C29); keys in `OUT/04_Manual_Mastery/Answer_Keys/Set_1_Key.md` to `Set_4_Key.md`.
  - `Replay_Exercises/Drill_Setup_Identification.md` (name the setup on 20 to 25 charts) and `Replay_Exercises/Drill_Look_Alikes.md` (pairs of similar charts), keys `Answer_Keys/Drill_Setup_Identification_Key.md` and `Answer_Keys/Drill_Look_Alikes_Key.md`.
  - `OUT/03_Visual_Library/Pattern_Recognition_Guide.md`, `OUT/03_Visual_Library/Chart_Index.md`, `OUT/03_Visual_Library/Comparative_Cases/README.md` (28 compared pairs, CC-numbers, by topic).

Reference values for the 34 blind replays: three readers who worked with the frozen method named his side in 28, 27 and 23 cases and the act-or-wait decision in 30, 26 and 19; always saying ‘long’ gets 18, always saying ‘act’ gets 23. The third reader worked without the method.

## P8-EDU-A

1. `OUT/04_Manual_Mastery/Learning_Roadmap.md`: who it is for and what it cannot do; what must be known before the start (reading candles, order types, borrow and short-sale restriction, halts: only what the method needs); six to eight stages from ‘read the day’ to ‘decide in conflict cases’; per stage the one skill, the material, the practice, the gate to the next stage (process measures), and what to do if the gate is not passed. Follow his own order of learning (KR-1342: one easy setup first). A table that connects the learner's ten practice levels with your stages and gives a benchmark replay per level (from CMP-2, with the corrections named there). One paragraph on what the blind test says about the limits of the method.
2. `OUT/04_Manual_Mastery/Curriculum.md`: modules per stage; per module: aim in one sentence, read (links to sections), look (chart picks or compared pairs), do (which set or drill, how many cases), explain (two or three questions the learner answers in writing, with where to find the answer), common traps, done when. All 22 setups must appear, ordered by how well they are documented and how often he used them; thin setups are marked as ‘know it, do not train it first’.
3. `OUT/04_Manual_Mastery/Common_Mistakes.md`: a diagnostic page. At most 25 mistakes, grouped by stage of the decision (selection, context, waiting, entry, stop, management, exit, review, state of mind). Per mistake: how it looks in a journal or on a chart, his own documented cases (IDs), what should have been seen before, the check that prevents it, which drill trains it. Separate his mistakes from students' mistakes and from good decisions that lost.
4. `OUT/04_Manual_Mastery/Self_Assessment.md`: a scoring sheet for a replay (side, act or wait, setup, trigger, stop, reasons, what is missing) with clear marks; a skills table with four levels per skill; a diagnosis table (pattern of errors → what to study); questions with links to the answers; how often to repeat; how to compare with the reference values without fooling yourself (small numbers, seen cases do not count again).

## P8-EDU-B

1. `OUT/04_Manual_Mastery/PreMarket_Checklist.md`: one screen of tick boxes in the order in which he prepares, then short notes with sources. Include the trader's state and loss budget, market view, candidate search, daily chart, news type, level, plan with named trigger, side restrictions, grade, what would make him wait. Say what decides ‘no trade today’.
2. `OUT/04_Manual_Mastery/Live_Trading_Checklist.md`: one screen for the moment before an order, one for an open position, one for ‘stop trading’. Gates (few, remove the trade) and dials (many, change size) kept apart as in KR-0002.
3. `OUT/04_Manual_Mastery/PostMarket_Review.md`: his way of reviewing (idea and management graded apart, misses graded by cause, process before result), a template to copy, a weekly page, a catalogue of questions per error type, and how a finding turns into the next day's rule. Say how it fits with the learner's own review notes.
4. `OUT/04_Manual_Mastery/Decision_Trees.md`: decision trees as Mermaid `flowchart TD` blocks (GitHub and Obsidian render them) with a text version below each: (a) from open chart to candidate setups, (b) trade, wait or pass, (c) which side at a support after a fall (from `Support_After_a_Fall.md`), (d) news and gaps, (e) trigger, stop and size, (f) hold, trim, add or leave, (g) stop trading for the day. Every end point names a rule or a setup page; one end point of each tree is ‘not enough information: look for …’. The trees show leanings, not commands: say how sure each branch is. Keep node texts short, put them in double quotes, and avoid characters that break Mermaid (round brackets outside quotes, semicolons).

Check at the end: links (`python3 OUT/07_Scripts/check_links.py --pending-ok`), quotations (`python3 OUT/07_Scripts/check_quotes.py --strict`), IDs (each KR, SET, CC and EV you cite exists; KR-1320 to KR-1342 are pending). Reply under 150 words: files, words per file, rules cited, gaps in the inputs you had to leave open.
