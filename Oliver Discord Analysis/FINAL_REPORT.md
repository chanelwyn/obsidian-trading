---
title: Final report
type: index
status: final
version: 1.0
phase: 9
holdout_status: includes_holdout
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
updated: 2026-12-25
tags: [oliver-research, index]
---
# Final report

For Chan. All nine phases of the brief of 12 December 2026 are done. This page covers the twelve points you asked for and links the details.

This is research for study, not trading advice. It cannot say whether the method makes money.

## 1. Executive summary

- **What exists now.** Oliver never wrote his method down in one place. It has been put together from all 7,234 messages and 1,450 pictures of the archive: nine decision stages, 350 principles (60 of them master rules) and 23 setups. Principles and trades name the messages and charts behind them.
- **Two uses.** A course that teaches you to read charts his way, and a package that lets an AI assistant answer from his posts.
- **Does it describe him?** Three AI readers judged 34 later decisions they had never seen. Two of them had the framework and agreed with his side in 28 and 27 cases. The third did not have it and agreed in 23.
- **Weakest point:** a stock at support after a hard fall.
- **Your move:** read, then decide on the [pull request](https://github.com/chanelwyn/obsidian-trading/pull/1). Nothing has been merged.

More: [EXECUTIVE_SUMMARY.md](EXECUTIVE_SUMMARY.md).

## 2. Most important discoveries

1. **His rules are weights, not switches.** Hardly anything but tradability removes a trade by itself. A missing condition mostly makes the trade smaller (KR-0002).
2. **The reward that is left decides.** It governs the entry, the width of the stop, and whether he holds or banks (KR-0070, KR-1327, KR-1328).
3. **His words change their meaning.** "Capitulation", "back side" and "bounce short" are not used the same way over time. The [glossary](02_Methodology/Trading_Glossary.md) dates each meaning.
4. **The older rulebook in the archive is too strict.** Of its 223 claims 126 hold. Most of the others turn a remark about one stock into a general rule.
5. **Exits are his weak side.** He describes them less clearly than entries, and holding winners is his main unresolved weakness (KR-0073).
6. **New since December 2025:** fix the possible reward before the entry, ask who is trapped, treat a fall on news as the harder case (KR-1320, KR-1326, KR-1327).

## 3. The method in short

| Stage | The question | What usually decides |
|---|---|---|
| S0 Yourself | Am I fit to trade, and how much may I lose today? | a loss limit set before the open (KR-0010) |
| S1 Market | Which setups pay at the moment? | what the movers really do (KR-0015) |
| S2 Stock | Can I trade it, and on which side? | borrow and liquidity first, then the daily chart, then the news (KR-0022, KR-0024, KR-0028) |
| S3 Plan | What do I do if the level breaks, and if it holds? | no level, no trade (KR-0036) |
| S4 Open | Does the live price confirm the plan? | price at the level can overrule the plan (KR-0040) |
| S5 Setup | Has its own shape formed? | structure before trigger, no chasing (KR-0046, KR-0048) |
| S6 Trigger | Where can the stop be closest, and what size fits? | stop at the trigger bar, size by grade and liquidity (KR-0057, KR-0059, KR-0060) |
| S7 Manage | Is the reward that is left still worth the risk? | a broken stop is taken at once (KR-0070, KR-0071) |
| S8 Review | Was the decision good, apart from the money? | two grades, one for the idea and one for the management (KR-0085) |

Waiting is a decision at every stage, and it always names what ends it (KR-0006). More: [Master_Rulebook.md](02_Methodology/Master_Rulebook.md) and [Setup_Encyclopedia.md](02_Methodology/Setup_Encyclopedia.md).

## 4. Learning roadmap

Seven stages, one skill each: read the day; pick and plan; one easy setup; wait and pass; hold, size and review; more setups; conflict cases. Each ends with a gate that measures your decisions, not your money.

- **Practice:** 34 replays in four sets that stop at the moment of decision, two drills with 48 charts, and answer keys.
- **Daily use:** checklists for before the open, for the session and for the review.
- **Do not peek:** some research pages give away the replays. The [roadmap](04_Manual_Mastery/Learning_Roadmap.md#two-rules-for-the-whole-course) lists what to keep closed until you have finished the four sets.

Nobody has worked through the course yet, so expect small rough edges. More: [Learning_Roadmap.md](04_Manual_Mastery/Learning_Roadmap.md).

## 5. AI assistant readiness

Ready for testing with your own charts. The package has a system prompt, 717 knowledge records, all 793 trades and ideas, 653 counterexamples and a search tool. It does not depend on one provider.

- **Tested** with 15 fixed prompts on two Claude models. Every point was met in 13 (Sonnet) and 12 (Haiku) of 15. In the last three rounds neither gave a forbidden answer, such as an order, an invented price or a win rate.
- **Not tested:** GPT or other models, and live use.
- **Before you upload:** the files quote a private Discord archive. Check the provider's settings for data and training.

More: [Integration_Guide.md](05_AI_Assistant/Integration_Guide.md).

## 6. Validation results

| Check | Result |
|---|---|
| Blind test, 34 later decisions: which side | 28 and 27 with the framework, 23 without it, 18 for ‘always long’ |
| Same cases: act now or wait | 30 and 26 with the framework, 19 without it |
| 133 frozen rules and conditions against seven new months | 49 supported, 67 extended, 3 contradicted, 14 not seen |
| Two audits by agents that had not written the claims, 470 claims | 385 right or with a small fault, 79 partly right, 6 wrong; corrected |
| Chart library, all 140 entries opened again | 112 right or with a small fault, 24 partly right, 4 wrong; corrected |
| Automatic checks | 18 of 18 pass, on Linux and with the Windows builds of Python and Git |

With 34 cases only the gain in acting or waiting is statistically visible. Seventeen cases turned out to have a doubtful point. In the other 17 the framework is still ahead: 16 and 17 against 11 on the side, 14 and 14 against 12 on acting or waiting. The test measures agreement with his posts, not profit. More: [Quality_Report.md](06_Validation/Quality_Report.md), [Holdout_Evaluation.md](06_Validation/Holdout_Evaluation.md).

## 7. Coverage

<!-- counts:start -->

| Item | Count |
|---|---|
| Files in the archive | 1,493: 1,490 different contents, 3 exact duplicates |
| Messages read | 7,234 of 7,234, by Oliver and 69 students |
| Images looked at | 1,450 of 1,450 |
| Documents and recordings read | 16 of 17; one voice message of 91 seconds could not be transcribed |
| Evidence records | 3,058 |
| Trading sessions with a record | 288 |
| Trades and ideas | 793: 330 taken, 108 missed, 9 rejected, 8 watched, 41 hypothetical, 45 of students, 252 unclear |
| Trades he took with a stated result | 153 of 330. He chooses what he reports, so this gives no win rate |
| Setups | 23, with 76 conditions |
| Principles | 350 |
| Contradictions | 131: 70 explained or corrected, 6 settled, 18 lean to one side, 37 open |
| Glossary terms | 160 |
| Examples and counterexamples for the assistant | 793 and 653 |
| Difficult points passed on for a second look | 102: 71 resolved, 31 unresolved |

<!-- counts:end -->

No file was unreadable. Your own list named about 1,446 images, 13 PDFs, 18 monthly notes, two logs, a rulebook and a knowledge base. All are there. Seven more images have a wrong or missing file extension, and three files are exact duplicates. Every single file: [COVERAGE_MATRIX.csv](09_External_Audit/COVERAGE_MATRIX.csv).

## 8. What stays uncertain

- **How often a setup works.** He states a result for less than half of the trades he took, and he chooses which ones.
- **Support after a hard fall.** The [guide](02_Methodology/Support_After_a_Fall.md) was written after the test had failed there. Like the 23 principles from later posts, it has not been tested.
- **37 open contradictions** come down to [fifteen questions](06_Validation/Contradiction_Report.md#open-questions-that-change-a-decision). 31 of 102 difficult charts and remarks also stay unresolved.
- **Hindsight.** Most reviews were written after the close. Each principle shows how much of its support was known at the time.
- **Made and audited by AI models.** They found and corrected many faults. Some will remain.

You can close some gaps yourself: the voice message of 91 seconds, his Patreon posts on daily capitulation and second-day plays, and [five questions to Oliver](06_Validation/Knowledge_Gaps.md#five-questions-to-ask-oliver).

## 9. Where everything is

| Folder | What it holds |
|---|---|
| `02_Methodology/` | the method: rulebook, setups, topic pages, glossary |
| `03_Visual_Library/` | charts by setup, month and stock, a pattern guide and 28 comparison pairs |
| `04_Manual_Mastery/` | the course, checklists, replays and answer keys |
| `05_AI_Assistant/` | prompt, knowledge base, protocols and tests |
| `06_Validation/` | blind test, audits, contradictions, gaps |
| `09_External_Audit/` | everything an outside auditor needs |
| `00_Control/`, `01_Data/`, `07_Scripts/`, `08_Intermediate/` | project state, data, scripts and the agents' raw outputs |

## 10. Reading order

1. [The method on one page](02_Methodology/Master_Rulebook.md#the-method-on-one-page). Stop before its part on December 2025 if you want to do the replays unspoilt.
2. [Learning_Roadmap.md](04_Manual_Mastery/Learning_Roadmap.md), then [stage 1 of the curriculum](04_Manual_Mastery/Curriculum.md).
3. One setup page, best [breakout long](02_Methodology/Setups/SET-BREAKOUT-LONG.md).
4. The replays, set by set.
5. After Set 4: [Support after a fall](02_Methodology/Support_After_a_Fall.md), [Later evidence](02_Methodology/Later_Evidence.md), the blind test, and the [comparison with your own setup cards](06_Validation/Existing_Rulebook_Comparison.md#chans-setup-cards). It suggests corrections. Your notes were not touched.
6. The [assistant](05_AI_Assistant/Integration_Guide.md), once you can read a chart without it.

## 11. Git

- **Branch** `claude/project-thread-et2igl`, pushed. [Pull request 1](https://github.com/chanelwyn/obsidian-trading/pull/1) into `main` is open. **Not merged:** that is your decision.
- **Changed:** this folder is new. Outside it only `CLAUDE.md`, 14 agent definitions in `.claude/agents/` and some lines in `.gitignore` were added.
- **Unchanged:** the archive (same tree hash `42f680f4` as at the start), your notes and templates.
- **Checked before release:** no passwords or keys, no student names in the outputs, no caches. The search index is not stored, one command rebuilds it.
- **When you merge, choose ‘Create a merge commit’.** ‘Squash and merge’ would remove the proof that the framework was frozen before the test.

| Milestone | Commit |
|---|---|
| Start: last commit before the project | `474f553` |
| All posts to November 2025 extracted | `6efee2e` |
| First full method | `d4168d4` |
| First audit applied | `8d689f3` |
| Framework frozen | `5efd851` |
| Blind-test answers stored, before scoring | `99bfd02` |
| Later posts built in | `62723e9` |
| Final audit applied | `dc1b014` |
| Pack for the outside auditor | `a58670f` |
| Chart library checked on the pictures | `0503cbc` |
| Same results on Windows | `cfcc8b4` |

## 12. Ready for an outside audit

Yes. Point the Codex session at [AUDIT_HANDOFF.md](09_External_Audit/AUDIT_HANDOFF.md). It explains the system, names the weak spots and has a prompt to start with. The auditor also gets a [register of 578 claims](09_External_Audit/CLAIMS_REGISTER.csv) with evidence and counterevidence, the state of every source file, and a [guide](09_External_Audit/REPRODUCTION_GUIDE.md) to rebuild and check everything without trusting our conclusions.
