---
title: Master Rulebook
type: methodology
status: final
version: 1.0
phase: 5
task_id: P5-MASTER
generated_by: methodology-researcher
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, methodology, master-rulebook, decision-framework]
---
# Master Rulebook

## Purpose and scope

- **What this is.** The entry point to the reconstruction of Oliver's discretionary day-trading method, written for a trader who studies it and for an AI assistant that answers questions about it. Read this page first, then follow the **Detail** links.
- **Period.** Training material only: US Eastern trading dates 2024-08-19 to 2025-11-24 (his last training-period review was posted on 2025-11-25 HKT). The holdout (ET trading dates from 2025-12-01) was opened only after these rules were frozen; what came later is added in the parts marked ‘Later evidence’. The archive's existing rulebook, monthly knowledge base and monthly summaries were not read.
- **Oliver never wrote the whole method down.** He wrote partial sequences: his "rule 1", "daily > pre market", the opening-drive checklist, the breakout chain, the "max stop" row. He also reviewed hundreds of decisions. The order of the 60 master rules below is assembled from those pieces, and the assembly is the researcher's.
- **How it relates to the other documents.** It condenses the 15 methodology documents (255 detailed principles, KR-0100 to KR-1201), the 22 setup entries and the 28 comparative case pairs. Each master rule states the rule in one to three sentences, gives its strength and names the detailed principles that carry the full evidence, the exceptions and the counterexamples. Where this page and a detailed principle differ in emphasis, the detailed principle and its evidence take precedence.
- **Not advice.** This is a reconstruction of a documented method for study. It is not trading advice and makes no performance claims. Students appear only as STU-### pseudonyms.

## How to read

- **Order.** The rules follow the nine stages of [Decision_Hierarchy.md](Decision_Hierarchy.md): S0 trader state and loss budget, S1 regime and playbook, S2 candidate, S3 session plan, S4 live context, S5 setup formation, S6 trigger decision, S7 manage to exit (with risk), S8 review. Six rules about the chain as a whole come first.
- **Numbering.** KR-0001 to KR-0006 cover the whole chain. Each stage has its own block, with gaps left for later additions: S0 from KR-0010, S1 from KR-0015, S2 from KR-0021, S3 from KR-0035, S4 from KR-0040, S5 from KR-0045, S6 from KR-0055, S7 from KR-0070, S8 from KR-0085.
- **Strength** follows the link types of [Decision_Hierarchy.md](Decision_Hierarchy.md):
  - **mandatory**: documented as removing the trade. This covers a condition whose absence ends the trade and a disqualifier whose presence ends it (CON-331). Apart from access to the stock, even these rules have documented exceptions or breaches, and they are named in the rule.
  - **preference**: documented as a ranking, a better case or a standing routine. Practices, and defaults with documented exceptions, are labelled preference unless Oliver states them as conditions.
  - **discretionary**: documented judgement with no fixed rule.
  - **context-dependent**: holds only under the stated conditions (setup, daily state, regime or date).
- **Type** uses the vocabulary of the detailed documents: mandatory condition, optional confirmation, preference, disqualifier, exception, context-dependent, discretionary judgement, practice.
- **Classification and confidence** follow [RESEARCH_SCHEMA.md](../00_Control/RESEARCH_SCHEMA.md). Classification is one of EXPLICIT (Oliver states it), OBSERVED (his documented behaviour), INFERRED (researcher reading), CONTEXT_DEPENDENT, CONTRADICTED or UNVERIFIED. Confidence is HIGH, MEDIUM or LOW, with a one-line reason. Both rate the master rule as worded here; the detailed principles may rate their narrower claims differently. HIGH needs a direct statement on two or more dates or several consistent examples, plus contemporaneous support or documented behaviour. A rule seen only in reviews is at most MEDIUM.
- **Evidence** lists the two to five strongest evidence records for the master rule, preferring decision-time and EXPLICIT ones. Every ID was checked against `01_Data/Evidence.jsonl`, and every quote against the original message with `07_Scripts/show.py`. The full evidence sits with the detailed principles named under **Detail**.
- **Support timing** counts only the evidence records cited in the block, by the temporal class coded at extraction. *Decision-time accounts* (`PRE_DECISION`, `DURING_EXECUTION`) describe what he knew or did at the time, but most were written after the session. *After the fact* means `RETROSPECTIVE` or `POST_OUTCOME`. *Posted live* means the message itself went out in the premarket or regular session of the trading day: only 43 of the 435 decision-time accounts in the whole archive did. **Period** runs from the first to the last US trading date of those records, or the HKT posting date where a record has no trading date.
- **Other conventions.** Quotes keep Oliver's spelling, and Cantonese is glossed in brackets. CON- numbers point to the contradiction register in [Exceptions_and_Contradictions.md](Exceptions_and_Contradictions.md) and the documents that log each entry. A state in brackets after such a number, for example (OPEN), is the one at the framework freeze; the present state of every entry is in the [contradiction report](../06_Validation/Contradiction_Report.md). CC- numbers point to the [comparative cases](../03_Visual_Library/Comparative_Cases/README.md).

## The method on one page

1. Decisions run through nine stages. A name enters from the premarket plan or from a live alert, and after an exit or a miss the chain loops back to the same stock (KR-0001).
2. Few conditions remove a trade: above all, no borrow or a broker ban. The side the daily allows, a level, the setup's own trigger and (from 2025-04-29) the day's loss budget are strong defaults with documented exceptions, and some setups have their own disqualifiers. Everything else changes the size (KR-0002).
3. In conflicts, tradability comes first, then the daily's side and room, then the level and the trigger. Live price at the level can veto all of them, and conviction that rests on one layer fails (KR-0003).
4. "EV" is the common currency, and letter grades measure how big and how long a trade can be played (KR-0004, KR-0005).
5. Before the market read come his own state and, from 2025-04-29, a loss budget set before the open (KR-0010, KR-0011, KR-0012).
6. Adapt to the regime. The long/short balance, the setup menu and the day's aggression follow what the movers actually do (KR-0015 to KR-0019).
7. Trade the right stock, in this order: tradable and liquid enough, then on the side its daily allows with room to the next daily level, then news read by setup, then relative strength. "In play" sets the grade (KR-0021 to KR-0030).
8. Write the plan before the open: levels, if-then scenarios, named triggers with price alerts, and a target with the room to it. Stocks between levels are left alone (KR-0035 to KR-0038).
9. The open tests the plan. Live price at the level overrides it, and the index times or vetoes entries (KR-0040, KR-0041).
10. "No chart no trade". The setup's own structure must form first (for a capitulation, a climax on about x2 volume, or relative volume in crowded names), and an over-extended move is not chased (KR-0045 to KR-0049).
11. Wait for the trigger. The stop sits at the trigger structure, the entry goes where that stop can be closest, and size follows grade and EV inside a liquidity cap. Volume, tape and the index resize a trade (KR-0055 to KR-0063).
12. In the trade, one running EV check decides. A broken stop is exited at once, a stall is a judgement, the default exit is into speed, and holding winners is his main unresolved weakness (KR-0070 to KR-0073).
13. Prefer a fresh trigger for a re-entry, keep late entries small, and flip only when a level answers (KR-0074, KR-0075).
14. Waiting is a decision at every stage, and each wait names what ends it (KR-0006).
15. Judge by process, not P&L, and let the review change the next session's playbook, scanners and loss budget (KR-0085 to KR-0089). The late-2025 view (capitulation longs, overnight holds) is the latest, not a final one (KR-0047, KR-0077).

<!-- later-evidence:start summary -->
### What December 2025 to June 2026 adds

The rules below were frozen on evidence up to 30 November 2025 and then compared with the seven months after it. Of the 60, 20 held, 39 held and gained something, and one was not seen ([Holdout_Rule_Check.md](../06_Validation/Holdout_Rule_Check.md)). Each rule now ends with a line ‘Later evidence’. The changes that matter most:

1. **At a support after a fall, three questions come before the side:** does a higher level still hold, how fast did price arrive, what does the first bounce show ([Support_After_a_Fall.md](Support_After_a_Fall.md), KR-1300 to KR-1311). This was the weak point in the blind test.
2. **Fix the possible reward before the entry.** It sets the width of the stop and decides between banking momentum and sitting on the bar stop (KR-1327, KR-1328).
3. **Ask who is trapped:** buyers whose stops lie just above the open, or shorts in a collapsed stock that holds (KR-1320, KR-1321, and the new setup [Trapped gap](Setups/SET-TRAPPED-GAP.md)).
4. **News grades the difficulty.** A flush without news is the easy case; with news he starts small and waits for the doubled bar (KR-1326). For an offering he asks whether the headline names a price (KR-1322, KR-1323).
5. **Two former conditions are now preferences:** a daily bias for the opening range break, and a gap down or a stretched daily run for the bouncy ball short.
6. **What he cannot watch, he does not enter** (KR-1332). This comes close to a gate.
7. **No 10:30 limit is stated after November 2025,** and swing trading came and went (KR-1333).
<!-- later-evidence:end summary -->

## Master rules

### Across the chain

### KR-0001 · Nine stages, two routes into a trade, and loops back
- **Statement:** His documented decisions run from his own state and loss budget (S0), through the regime (S1), the candidate (S2), the session plan (S3), live context (S4), setup formation (S5) and the trigger (S6), to management (S7) and review (S8). A name enters either top-down from the premarket watchlist or live from a scanner alert, and is then checked against the daily. After an exit or a miss the chain returns to setup formation on the same stock while the thesis survives.
- **Type:** practice (structural finding)
- **Strength:** discretionary
- **Classification:** INFERRED · **Confidence:** MEDIUM — each partial sequence is in his words on its own date; the full chain is the researcher's assembly.
- **Applies when:** reading any documented trade or pass; **Does not apply / limits:** anticipation and index-led entries skip S5 (KR-0056, CON-021). How much of S2 is done before a fast alert entry is UNKNOWN.
- **Evidence:** EV-R-20241010-001-a, EV-R-20250805-005-a, EV-R-20250402-005-a, EV-R-20250109-019-a, EV-S-20250926-009-a
- **Counterexamples / exceptions:** EV-R-20250507-008-a (a short "far before the breakdown" on SPY momentum, which skipped S5).
- **Support timing:** decision-time accounts 2, after the fact 3, posted live 1, on 5 dates · **Period:** 2024-10-09 to 2025-09-26
- **Detail:** KR-0900, KR-0901, KR-0906 ([Decision_Hierarchy.md](Decision_Hierarchy.md)); KR-0234 ([Stock_Selection.md](Stock_Selection.md))
- **Later evidence:** held, seen on three or more dates. EV-S-20260205-003-a, EV-S-20260319-046-a, EV-S-20260319-053-a, EV-R-20260310-010-a

### KR-0002 · Gates and dials: few conditions remove a trade, most only resize it
- **Statement:** Five links act as gates, but unevenly: a stock he can borrow and fill; the side the daily permits (stated for named setups); a defined level; the setup's own qualification and trigger (early entries are an accepted variant, KR-0056); and, from 2025-04-29, the day's loss budget (which he has breached). Setup-specific disqualifiers also remove it when present: news that caps the move, a chase, chop (CON-331). Everything else is a dial (the grade, agreement between timeframes, tape, volume, the index, liquidity below the cap), and when a dial disagrees he trades smaller rather than passing ("actually no tape here ... also that's why I only short 5k").
- **Type:** mandatory condition (chain summary)
- **Strength:** context-dependent (mandatory for access; the other gates are defaults, each rated in its own rule)
- **Classification:** INFERRED · **Confidence:** MEDIUM — each gate and dial is explicit on its own date; that no other link removes a trade rests on the absence of contrary statements.
- **Applies when:** deciding whether a documented pass was forced or chosen; **Does not apply / limits:** every gate has documented exceptions or breaches (KR-0056; CON-042 for the loss budget).
- **Evidence:** EV-R-20250722-034-a, EV-S-20251001-006-a, EV-R-20251021-031-a, EV-R-20250501-006-a, EV-S-20250924-015-a
- **Counterexamples / exceptions:** EV-R-20250507-008-a (an entry before the trigger, on index momentum); CON-042 (losses above the stated cap).
- **Support timing:** decision-time accounts 1, after the fact 4, posted live 2, on 5 dates · **Period:** 2025-04-30 to 2025-10-20
- **Detail:** KR-0909 ([Decision_Hierarchy.md](Decision_Hierarchy.md)); KR-1001 ([Discretionary_Reasoning.md](Discretionary_Reasoning.md)); KR-0128 ([Market_Context.md](Market_Context.md))
- **Later evidence:** held and extended, seen on three or more dates. Being able to watch a name acts as a further near-gate: he does not enter what he cannot watch unless the odds are high, and then smaller (late January). EV-R-20260424-012-a, EV-R-20260110-008-a, EV-R-20251218-017-a, EV-R-20260317-021-a · **Later rules:** KR-1332 ([Later_Evidence.md](Later_Evidence.md))

### KR-0003 · Precedence in conflicts: tradability, then the daily, then the level and trigger; live price can veto
- **Statement:** In documented conflicts, whether he can trade the stock and at what size comes first, then the side and room the daily allows, then the level and the trigger. Live price at the level can veto all three. Conviction built on one layer fails both ways: the daily thesis without the intraday trigger (CRML, BITF) and the trigger without the daily (RR Day 3; on HIMS the same gap made him undervalue a good short: "可能因為我無留意daily chart ... make me think wrong EV", maybe because I did not watch the daily chart). Agreement across layers is his A+ case.
- **Type:** discretionary judgement (precedence)
- **Strength:** discretionary
- **Classification:** INFERRED · **Confidence:** MEDIUM — assembled from cases and comparative pairs; Oliver never ranks the signals in one statement.
- **Applies when:** two stages point different ways; **Does not apply / limits:** after an index shock the stock's relation to the index replaces its own daily as the frame (KR-0041, CON-104). Whether index momentum alone may trigger an entry is open (CON-021).
- **Evidence:** EV-R-20250703-008-a, EV-R-20241106-025-a, EV-R-20251016-020-a, EV-R-20250109-011-a
- **Counterexamples / exceptions:** none that reverse the order in the 28 comparative pairs. Those pairs were chosen where he explained a difference, so the check is biased towards cases that fit.
- **Support timing:** decision-time accounts 2, after the fact 2, posted live 0, on 4 dates · **Period:** 2024-11-05 to 2025-10-15
- **Detail:** KR-1000, KR-1005 ([Discretionary_Reasoning.md](Discretionary_Reasoning.md)); KR-0307 ([Entry_Logic.md](Entry_Logic.md)); KR-0126, KR-0125 ([Market_Context.md](Market_Context.md))
- **Later evidence:** held, seen on three or more dates. EV-R-20251218-024-a, EV-R-20260317-021-a, EV-R-20260310-020-a, EV-S-20260607-003-a

### KR-0004 · Expected value is the common currency, and conditions are probabilities that set size
- **Statement:** He combines the inputs of every stage as "EV": "ask every trade, how far it can go by how much prob". Conditions adjust size rather than act as switches ("無就睇情況sizing adjust ... just a prob game at the end", if not, adjust the sizing to the situation), and EV decays while a trade sits: "when time go , and the stock still sitting there ... the EV go down a lot !".
- **Type:** discretionary judgement (integrating framework)
- **Strength:** discretionary
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — the word and its definition recur on many dates, but his EV is ordinal: no probabilities or payoffs are ever computed.
- **Applies when:** comparing trades, sizes or exits; **Does not apply / limits:** cannot be turned into numbers from the archive.
- **Evidence:** EV-R-20241122-022-a, EV-R-20250107-036-a, EV-S-20251014-013-a, EV-R-20241212-034-a
- **Counterexamples / exceptions:** none recorded in the detailed principles; no numeric EV calculation exists in the training material.
- **Support timing:** decision-time accounts 1, after the fact 3, posted live 0, on 4 dates · **Period:** 2024-11-21 to 2025-10-14
- **Detail:** KR-1003, KR-1006 ([Discretionary_Reasoning.md](Discretionary_Reasoning.md))
- **Later evidence:** held and extended, seen on three or more dates. EV now explicitly drives management: re-rate it bar by bar, trim or add, tighten when little reward remains against a far stop, and place the stop wider when potential reward is large. EV-S-20251220-009-a, EV-R-20260113-043-a, EV-S-20260319-062-a, EV-R-20260321-008-a

### KR-0005 · Letter grades measure how big and how long a trade can be played, and they survive the outcome
- **Statement:** "what I mean A+ , and what i mean nothing special is by can I Size very aggressively and hold longer 做標準" (as the standard). His grades run from A+++ down to C, the smallest grade he still trades (scalps and tests). Grades attach separately to stocks, days, ideas and management ("idea A+. trade management C") and are not revised by the result ("just B- trade but result randomly good").
- **Type:** practice (grading vocabulary)
- **Strength:** discretionary
- **Classification:** EXPLICIT · **Confidence:** HIGH — the definition is stated once (2025-03-06), the usage agrees with it on many dates, and pre-session watchlists carry grades written before the open (IMG-79dcf1a0a44b, 2025-05-21).
- **Applies when:** reading any grade; **Does not apply / limits:** no criteria separate A from B. The ‘max stop A/B/C’ tiers are loss budgets, linked to grades but not identical (KR-0010). A chart can keep "A+" in a stock he cannot trade (CON-024).
- **Evidence:** EV-R-20250307-015-a, EV-R-20250226-029-a, EV-R-20241119-033-a, EV-R-20250429-018-a, EV-R-20250522-004-a · **Charts:** IMG-79dcf1a0a44b
- **Counterexamples / exceptions:** EV-R-20250401-013-a ("this is A+ because I earn small just because I played small": the grade describes the opportunity, not the size he used).
- **Support timing:** decision-time accounts 1, after the fact 4, posted live 0, on 5 dates · **Period:** 2024-11-18 to 2025-05-21
- **Detail:** KR-1004 ([Discretionary_Reasoning.md](Discretionary_Reasoning.md)); KR-1201 ([Exceptions_and_Contradictions.md](Exceptions_and_Contradictions.md)); KR-0201 ([Stock_Selection.md](Stock_Selection.md)); KR-0600 ([Risk_Management.md](Risk_Management.md))
- **Later evidence:** held and extended, seen on three or more dates. His 4 February watchlist sheet grades names with numbers (1, 2, 3, 7), not letters. An A+ grade can rest on news knowledge (IRBT bankruptcy), implying holding rather than quick covering. EV-R-20260109-012-a, EV-R-20251217-002-a, EV-R-20251218-017-a, EV-R-20251223-004-a · **Later rules:** KR-1335 ([Later_Evidence.md](Later_Evidence.md))

### KR-0006 · Waiting is a decision at every stage, and each wait names what ends it
- **Statement:** He waits by naming the release:
  - rest after a tired or losing day;
  - a live alert when the premarket is empty ("I keep waiting trade idea to alert me");
  - a price alert on a named trigger ("so I alert 2.50 for Second day Breakdown");
  - the climax ("可以等到vol x2 之後先嘗試出手", one can wait for volume x2 before trying, said of playing only the best capitulations);
  - the break itself ("after the breakout");
  - the next structure after a miss.

  A move that has already happened is not chased (KR-0048).
- **Type:** practice (structural finding)
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — each wait is in his words, and three of the cited records were coded as before or during the decision.
- **Applies when:** any stage; **Does not apply / limits:** anticipation entries shorten the wait at S5 and S6 (KR-0056). Of 31 documented waits, 8 have no recorded end ([No_Trade_Conditions.md](No_Trade_Conditions.md)).
- **Evidence:** EV-R-20240826-007-a, EV-R-20250402-005-a, EV-R-20250130-036-a, EV-S-20250924-015-a, EV-R-20250718-028-a
- **Counterexamples / exceptions:** EV-R-20251016-014-a (CRML, a "big picture" chase he calls a FOMO mistake).
- **Support timing:** decision-time accounts 3, after the fact 2, posted live 1, on 5 dates · **Period:** 2024-08-23 to 2025-09-24
- **Detail:** KR-0908 ([Decision_Hierarchy.md](Decision_Hierarchy.md)); KR-0714 ([No_Trade_Conditions.md](No_Trade_Conditions.md)); KR-0224 ([Stock_Selection.md](Stock_Selection.md))
- **Later evidence:** held, seen on three or more dates. EV-R-20260106-002-a, EV-R-20251212-004-a, EV-R-20260311-006-a, EV-R-20260312-004-a

### S0 · Trader state and the day's loss budget

### KR-0010 · Set the day's loss budget before the open
- **Statement:** From 2025-04-29 his pre-open watchlist carries a ‘max stop: A/B/C’ row, chosen from the expected quality of the day. C means giving up after a loss of about 300 (200 to 400 on boring days); A means about 700 to 800 on rare days with many strong names. On 2025-11-12 he stopped on a drawdown from the day's peak, and on 2025-11-24 he set a day-trading maximum loss of about 200 USD.
- **Type:** mandatory condition (self-imposed daily cap)
- **Strength:** mandatory
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on 2025-04-28/30 and 2025-11-24 and visible in pre-session watchlists (2025-05-21, 2025-09-30). Whether he keeps to it is a separate, open question (CON-042).
- **Applies when:** sessions from 2025-04-29; the "max stop" row itself is visible on five dates (2025-04-29, 04-30, 05-21, 08-04, 09-30), and the 300 and 700 to 800 amounts come from one post (EV-R-20250429-019-a, IMG-b07c81557104); **Does not apply / limits:** no amount is stated for B, and no cap is documented before that date. Amounts are as he states them, not risk units. The budget changes how much he trades, not the side.
- **Evidence:** EV-R-20250501-003-a, EV-R-20250501-006-a, EV-R-20250522-004-a, EV-S-20250930-013-a, EV-R-20251125-008-a · **Charts:** IMG-79dcf1a0a44b, IMG-b07c81557104
- **Counterexamples / exceptions:** EV-R-20250614-004-a ("第1日去到10:30 時輸400 , 再炒到11:30 輸1000", on the first of three losing days he was down 400 at 10:30, traded on to 11:30 and was down 1000); CON-042.
- **Support timing:** decision-time accounts 2, after the fact 3, posted live 1, on 4 dates · **Period:** 2025-04-30 to 2025-11-24
- **Detail:** KR-0617 ([Risk_Management.md](Risk_Management.md)); KR-0902 ([Decision_Hierarchy.md](Decision_Hierarchy.md)); KR-1124 ([Strategy_Evolution.md](Strategy_Evolution.md))
- **Later evidence:** held and extended, seen on one date. The row now reads 'Risk today: B' rather than 'max stop'. No amount, stopping use or link to losses is shown. EV-S-20260205-003-a · **Later rules:** KR-1335 ([Later_Evidence.md](Later_Evidence.md))

### KR-0011 · His state changes size and selection, not direction
- **Statement:** Tiredness, a losing streak or a large early loss lead to one of these responses:
  - smaller size ("size down 到得返500股", sized down to only 500 shares);
  - easy trades only, or small-size scalps of easy chop aimed at breakeven;
  - process-only premarket self-talk;
  - rest ("如果佢可以避免到好攰既日子去交易, 那麼佢將會節省好多好多錢", if he can avoid trading on very tired days, he saves a great deal of money; Oliver is relaying another trader's view here).

  He also criticises himself when an earlier loss makes him undersize or cut an A-grade setup (CON-062).
- **Type:** practice (state responses)
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — each response is in his words. Which response applies after a loss when an A+ setup appears is unresolved (CON-062), and no rule covers a tired day with good opportunities (CON-302).
- **Applies when:** after losses and on tired days; **Does not apply / limits:** ‘revenge trading’ is not in his vocabulary. The closest episodes are a chase right after a miss and trading on after an early loss.
- **Evidence:** EV-R-20250521-008-a, EV-R-20241022-002-a, EV-R-20250305-025-a, EV-R-20250307-004-a
- **Counterexamples / exceptions:** EV-R-20250222-021-a (after losing 1.2k at the open he stayed patient and won it back, which he graded as good conduct).
- **Support timing:** decision-time accounts 1, after the fact 3, posted live 0, on 4 dates · **Period:** 2024-10-21 to 2025-05-20
- **Detail:** KR-0817, KR-0820, KR-0807, KR-0808 ([Psychology.md](Psychology.md)); KR-0622 ([Risk_Management.md](Risk_Management.md))
- **Later evidence:** not seen. No holdout item ties tiredness, a losing streak or an early loss to smaller size or easier selection. He mentions feeling lazy (April) without saying it changed size or direction.

### KR-0012 · When to stop for the day: the cap, a drawdown, fatigue, or nothing by about 10:30
- **Statement:** The stated reasons to stop are:
  - reaching the max stop;
  - a drawdown from the day's peak ("control my drawdown 1.5k->500 then i trun off my computer early");
  - fatigue;
  - nothing worth trading by about 10:30 ("平時係我炒到1030 都限制自己", normally I limit myself to trading until 10:30).

  On good days he criticises leaving early ("I missed so many good opp after I end my day so earily").
- **Type:** practice (stop conditions)
- **Strength:** context-dependent
- **Classification:** CONTEXT_DEPENDENT · **Confidence:** MEDIUM — the stop reasons are explicit. How long to trade is contested in his own words (CON-040, CON-060, CON-083), and his preferred breakout form often comes after 10:30 (CON-254).
- **Applies when:** during every session; **Does not apply / limits:** no rule covers a tired day with good opportunities (CON-302). The same message that gives the 10:30 limit says he trades to 1:30 when chatting with others.
- **Evidence:** EV-R-20250605-005-a, EV-R-20250614-004-a, EV-R-20240822-001-a, EV-R-20251113-002-d, EV-R-20250714-012-a
- **Counterexamples / exceptions:** CON-083 and CON-254 (open).
- **Support timing:** decision-time accounts 1, after the fact 4, posted live 0, on 5 dates · **Period:** 2024-08-21 to 2025-11-12
- **Detail:** KR-0625, KR-0621 ([Risk_Management.md](Risk_Management.md)); KR-0818 ([Psychology.md](Psychology.md))
- **Later evidence:** held and extended, seen on three or more dates. A choppy range can end his day after a productive morning; yet a name without a smooth move can also be scalped all day in small slices. EV-R-20251217-031-a, EV-R-20251217-033-a, EV-R-20260113-003-a, EV-S-20260320-068-a

### S1 · Regime and playbook

### KR-0015 · Adapt to the market: no playbook works in every regime
- **Statement:** "穩定性唔係依靠一個策略走天涯" (consistency does not come from one strategy that works everywhere). He reads the regime from what the day's movers actually do, such as gap-down stocks all driving up at the open or bouncy-ball shorts failing, more than from index levels. He changes playbook and side when setups stop working ("Adapt the Market is Fucking important"). Holding a direction bias against the market is a named error.
- **Type:** discretionary judgement
- **Strength:** discretionary
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on separate dates from 2024-10-28 to 2025-11-24; the shift in the direction of his taken trades (KR-0016) is the behavioural support.
- **Applies when:** always, as a slow read across sessions; **Does not apply / limits:** no fixed indicator defines a regime. The four-stage market model of 2025-10-23 names playbooks for two phases only (open question 16).
- **Evidence:** EV-R-20241029-021-a, EV-R-20250208-024-a, EV-R-20250208-031-a, EV-R-20251125-010-a
- **Counterexamples / exceptions:** EV-R-20241024-025-a ("I won't change my method so much": he changes the side and the menu, not the method); EV-R-20251016-033-a (his overall bias made him FOMO on 2025-10-15).
- **Support timing:** decision-time accounts 0, after the fact 4, posted live 0, on 3 dates · **Period:** 2024-10-28 to 2025-11-24
- **Detail:** KR-0100, KR-0101, KR-0109 ([Market_Context.md](Market_Context.md)); KR-1102 ([Strategy_Evolution.md](Strategy_Evolution.md)); KR-0816 ([Psychology.md](Psychology.md))
- **Later evidence:** held, seen on three or more dates. EV-S-20260320-027-a, EV-S-20260320-048-a, EV-R-20260326-001-a, EV-R-20260213-009-a

### KR-0016 · The long/short balance follows the regime and his short access
- **Statement:** He called himself short-biased in 2024 and pushed himself towards long breakouts from late October 2024. Taken trades with a stated direction move from short-heavy (2024-09 to 2024-11) to long-heavy from 2025-06, and broker and SSR limits on shorting add to the tilt from 2025-08. He expects the market to turn back towards "breakdown, bounce short" setups, and says insisting on being a short seller now "會好kick" (would really hurt).
- **Type:** context-dependent
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — statements on several dates agree with the monthly direction counts of his taken trades ([Strategy_Evolution.md](Strategy_Evolution.md)).
- **Applies when:** choosing the side mix for a period; **Does not apply / limits:** short-side size is also capped by execution. The 2025-08 to 2025-09 SSR effect rests on two items.
- **Evidence:** EV-R-20241024-003-a, EV-R-20241017-004-a, EV-R-20250528-022-a, EV-R-20250710-048-a, EV-R-20250710-016-a
- **Counterexamples / exceptions:** 2025-11 is short-leaning again on very few trades (4 short, 1 long); no statement reverses the direction of change.
- **Support timing:** decision-time accounts 0, after the fact 5, posted live 0, on 4 dates · **Period:** 2024-10-16 to 2025-07-09
- **Detail:** KR-0102 ([Market_Context.md](Market_Context.md)); KR-1106, KR-1107 ([Strategy_Evolution.md](Strategy_Evolution.md)); KR-0233 ([Stock_Selection.md](Stock_Selection.md)); KR-0606 ([Risk_Management.md](Risk_Management.md))
- **Later evidence:** held, seen on three or more dates. EV-R-20251217-035-a, EV-R-20251217-036-a, EV-R-20251218-018-a, EV-R-20260214-004-a

### KR-0017 · The earnings cycle and hot themes set the setup menu
- **Statement:** Earnings season brings fresh-news gap plays. Outside it come second-day and daily over-extended plays ("non earnning season -> more second day play, more daily over extended play"), and the weeks before earnings are slow. Hot themes (quantum, AI and bitcoin small caps, partners of a leading name) bring waves of daily capitulations; he follows them for weeks ("我追住佢地黎睇左成個月", I have followed them for a whole month) and drops them when they cool.
- **Type:** context-dependent
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on several dates, once in a room remark during the session (2024-12-30); the rest are reviews.
- **Applies when:** building the watch scope for the coming weeks; **Does not apply / limits:** theme heat is judged, not measured.
- **Evidence:** EV-R-20240914-017-a, EV-S-20241231-004-a, EV-R-20251125-029-a, EV-R-20241113-033-a, EV-R-20251015-018-a
- **Counterexamples / exceptions:** none recorded in the detailed principles.
- **Support timing:** decision-time accounts 2, after the fact 3, posted live 1, on 5 dates · **Period:** 2024-09-13 to 2025-11-24
- **Detail:** KR-0103, KR-0104 ([Market_Context.md](Market_Context.md)); KR-0218, KR-0231, KR-0236 ([Stock_Selection.md](Stock_Selection.md))
- **Later evidence:** held, seen on three or more dates. EV-R-20251204-038-a, EV-R-20251204-069-a, EV-R-20251209-004-a, EV-R-20251204-035-a

### KR-0018 · The opportunity set grades the day and sets aggression
- **Statement:** Many strong names make "the day i want to attack". A thin list means fewer and smaller trades, rarely none: only one of 227 training sessions says outright that he did not trade (KR-0700 notes that the session flags are incomplete). On such days breakeven or a small win is a good result ("無乜機會既日子, 打和或贏少少已經好好", on days without much opportunity, breakeven or a small win is already good), and overtrading a boring day is a named mistake (KR-0089).
- **Type:** practice
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on many dates and applied on days he reviewed afterwards (2024-08-21, 2024-12-10, 2025-04-30).
- **Applies when:** set before the open and revised at the open; **Does not apply / limits:** three days after stating the rule, he sized up scalps on a "nothing big opp" day (CON-301).
- **Evidence:** EV-R-20250501-007-a, EV-R-20240822-004-a, EV-R-20241212-002-a, EV-R-20250709-013-a, EV-R-20251028-001-a
- **Counterexamples / exceptions:** CON-301 (open).
- **Support timing:** decision-time accounts 3, after the fact 2, posted live 0, on 5 dates · **Period:** 2024-08-21 to 2025-10-27
- **Detail:** KR-0105 ([Market_Context.md](Market_Context.md)); KR-0700 ([No_Trade_Conditions.md](No_Trade_Conditions.md)); KR-0620 ([Risk_Management.md](Risk_Management.md)); KR-0802 ([Psychology.md](Psychology.md))
- **Later evidence:** held, seen on two dates. EV-R-20260326-001-a, EV-R-20260422-006-a

### KR-0019 · Market-wide conditions change size and side, rarely participation
- **Statement:** A strong regime removes one direction, not the day: in 2025-02 bouncy-ball shorts failed in a strong market and "long is easier than short". Scheduled events make "be safe" days ("今日開始大選, be safe today again", the election starts today). In dull periods he cuts day-trading exposure for days or weeks and waits for news or earnings season. No rule is documented for holidays, half days, macro releases or market-wide low volume.
- **Type:** context-dependent (direction-specific disqualifier)
- **Strength:** context-dependent
- **Classification:** CONTEXT_DEPENDENT · **Confidence:** MEDIUM — the direction veto and the dull-period cuts are explicit on several dates. Event days rest on few items, and calendar conditions are UNKNOWN.
- **Applies when:** strong one-way markets, event days, dull periods; **Does not apply / limits:** which outranks the other, a regime veto or a stock's one-sided daily state, is not documented (see Open questions).
- **Evidence:** EV-R-20241105-008-a, EV-R-20250208-024-a, EV-R-20250614-009-a, EV-R-20250626-007-a
- **Counterexamples / exceptions:** event days that still offered easy trades ([No_Trade_Conditions.md](No_Trade_Conditions.md)).
- **Support timing:** decision-time accounts 1, after the fact 3, posted live 0, on 4 dates · **Period:** 2024-11-05 to 2025-06-25
- **Detail:** KR-0703, KR-0701, KR-0702, KR-0704 ([No_Trade_Conditions.md](No_Trade_Conditions.md)); KR-0821 ([Psychology.md](Psychology.md))
- **Later evidence:** held, seen on three or more dates. EV-S-20260205-003-a, EV-R-20260213-009-a, EV-R-20260326-001-a, EV-S-20260607-003-a

### KR-0020 · Play your own "easy mode" and keep outside ideas small
- **Statement:** "change the game to easy mode": he tells himself and students to define their own easy-money setups in in-play stocks and stick with them ("my easy not = you"). Trades outside the playbook are noted rather than followed, or taken at test size ("呢個打法唔係我平時打開, 我試short 好細", this is not my usual play, I tried a very small short). Repeated losses outside it are how he describes overtrading.
- **Type:** preference
- **Strength:** preference
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on several dates from 2024-09 to 2024-12, with test-size behaviour described in reviews; the advice to students continues to 2025-10.
- **Applies when:** choosing what to trade; **Does not apply / limits:** the playbook itself grows (daily over-extended names, range-at-top, multi-day breakouts, swing), so what counts as "outside" moves over time.
- **Evidence:** EV-R-20240922-014-a, EV-R-20241220-044-a, EV-R-20241010-001-d, EV-R-20241022-030-a
- **Counterexamples / exceptions:** EV-R-20240914-007-a (ORCL: "this is outside my playbook, But Im building it into my playbook").
- **Support timing:** decision-time accounts 1, after the fact 3, posted live 0, on 4 dates · **Period:** 2024-09-20 to 2024-12-19
- **Detail:** KR-0814, KR-0800, KR-0827 ([Psychology.md](Psychology.md)); KR-0718 ([No_Trade_Conditions.md](No_Trade_Conditions.md))
- **Later evidence:** held and extended, seen on three or more dates. A development order: master one easy money setup and add size to it before adding other playbooks. A new style such as swing would have to be traded smaller. EV-S-20260607-007-a, EV-S-20260607-012-a, EV-S-20260319-066-a, EV-S-20260320-047-a · **Later rules:** KR-1342 ([Later_Evidence.md](Later_Evidence.md))

### S2 · Candidate: tradability, daily thesis, news, grade

### KR-0021 · Trade the right stock: easy and in play
- **Statement:** "1 Find Easy and In play stock to trade" is his rule 1, and "this big picture and choosing the right stock is the key". "In play" means fresh attention, confirmed by relative volume. A name is dropped when it stops being in play or sits in "no man land", and "tough" or personally disliked names are downgraded rather than banned.
- **Type:** mandatory condition as he states it; in practice it sets the grade
- **Strength:** preference
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on separate dates (2024-10-09, 2025-01-28) and applied in a reviewed decision (ZETA, "super tough", 2024-11-14).
- **Applies when:** building the watchlist and choosing among movers; **Does not apply / limits:** "in play" and "easy" are judgement. A name that is "not very inplay" can still be traded as a grade-C scalp, which is why this rule is marked preference (CON-330).
- **Evidence:** EV-R-20241010-001-a, EV-R-20250130-013-a, EV-R-20241227-002-a, EV-R-20241115-040-a, EV-S-20241224-001-a
- **Counterexamples / exceptions:** EV-R-20250429-018-a ("not very inplay , just grade C scalp").
- **Support timing:** decision-time accounts 2, after the fact 3, posted live 1, on 5 dates · **Period:** 2024-10-09 to 2025-01-28
- **Detail:** KR-0200, KR-0202, KR-0203, KR-0210 ([Stock_Selection.md](Stock_Selection.md)); KR-1101 ([Strategy_Evolution.md](Strategy_Evolution.md)); KR-0711 ([No_Trade_Conditions.md](No_Trade_Conditions.md))
- **Later evidence:** held, seen on three or more dates. EV-S-20251209-008-a, EV-R-20260115-008-a, EV-R-20260130-003-a, EV-S-20260131-041-a · **Later rules:** KR-1332 ([Later_Evidence.md](Later_Evidence.md))

### KR-0022 · Tradability is the first gate
- **Statement:** Whether he can trade the name at all comes before the chart: broker bans and short availability ("i give up because Charles schwab ban"), SSR, spread and slippage ("除左spread 你仲要望佢滑價", besides the spread you also have to watch the slippage). Among peers that move together he picks the smallest spread. An untradable chart keeps its grade as a study case ("chart is the chart , this is still perfect spot").
- **Type:** disqualifier (access: broker ban, no borrow, no fill under SSR); size modifier (spread and slippage)
- **Strength:** mandatory for access; preference for spread and slippage
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on many dates from 2024-10 to 2025-10, including one room remark (2025-10-16).
- **Applies when:** every candidate, on both routes; **Does not apply / limits:** a chart can be graded A+ even when the stock cannot be traded (CON-024).
- **Evidence:** EV-R-20250722-034-a, EV-R-20250703-008-a, EV-R-20241015-004-a, EV-R-20250408-007-a, EV-S-20251016-004-a
- **Counterexamples / exceptions:** wide-spread names he still traded: EV-R-20250402-008-a (CORT, "this stock with crazy spread", taken long after a patient wait), EV-R-20250410-010-a (WRD, "big spread", small size), EV-R-20250603-017-a (SMMT, small size). CON-024 is EXPLAINED.
- **Support timing:** decision-time accounts 2, after the fact 3, posted live 1, on 5 dates · **Period:** 2024-10-14 to 2025-10-16
- **Detail:** KR-0706 ([No_Trade_Conditions.md](No_Trade_Conditions.md)); KR-0209, KR-0204 ([Stock_Selection.md](Stock_Selection.md))
- **Later evidence:** held, seen on three or more dates. EV-R-20251202-008-a, EV-R-20251218-017-a, EV-R-20260214-004-a, EV-R-20260317-021-a

### KR-0023 · Liquidity sets the size a name can carry
- **Statement:** "開始打大左後, 一定要先留意liq" (once trading big, first watch liquidity). The volume and spread on offer set the size a candidate can carry, and therefore its value to him. Size above the available liquidity is a recurring first-minute loss ("琴日頭一分鐘因為呢個mistake 一下輸1.2k", yesterday this mistake lost 1.2k in the first minute). With a wide spread or a lagging platform he waits longer, trades smaller or lets the name go.
- **Type:** mandatory condition (for large size)
- **Strength:** mandatory
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on several dates and acted on, as reported the same night ("i long small size because this stock spread and slippage", 2025-06-02).
- **Applies when:** sizing any name, and decisive for large size; **Does not apply / limits:** he says beginners need not mind it until they trade about 7,000 to 10,000 shares (EV-R-20250305-004-a); no single numeric liquidity floor exists; floors live in individual scanner windows (KR-0031).
- **Evidence:** EV-R-20250305-002-a, EV-R-20240924-005-a, EV-R-20250603-017-a, EV-R-20250128-002-a, EV-R-20250305-003-a
- **Counterexamples / exceptions:** breaches he calls mistakes: EV-R-20250220-008-a (BMBL), EV-R-20251010-020-a ("好似只係打4萬股, 但都要一秒輸1k", only about 40k shares, yet a 1k loss in one second).
- **Support timing:** decision-time accounts 2, after the fact 3, posted live 0, on 4 dates · **Period:** 2024-09-23 to 2025-06-02
- **Detail:** KR-0205 ([Stock_Selection.md](Stock_Selection.md)); KR-0602, KR-0626, KR-0623 ([Risk_Management.md](Risk_Management.md)); KR-0707 ([No_Trade_Conditions.md](No_Trade_Conditions.md))
- **Later evidence:** held, seen on three or more dates. EV-R-20260110-008-a, EV-S-20260131-028-b, EV-R-20260312-011-a, EV-S-20260529-001-a

### KR-0024 · The daily chart sets the side and outranks the premarket
- **Statement:** "daily > pre market": the daily trend, extension and day count decide which side he looks for. A name on the wrong side is not even searched for that setup ("如果唔係gap down, 或daily over extended up trend, 我唔會去搵bouncy ball breakdown", if it is not a gap down or a daily over-extended uptrend, I won't look for a bouncy-ball breakdown). The daily sets the bias, not the trigger.
- **Type:** disqualifier (wrong side, for the setups he names) and preference (ranking over the premarket)
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — the ranking is stated on separate dates; the ‘won't look for it’ filter is stated for the bouncy-ball breakdown only.
- **Applies when:** every candidate on the planned route, and after the alert on the discovered route; **Does not apply / limits:** after an index shock the relation to the index can replace the stock's own daily (KR-0041, CON-104). picking the right stock first and reading the daily first are one stage (CON-020, EXPLAINED).
- **Evidence:** EV-R-20250805-005-a, EV-S-20251001-006-a, EV-R-20250107-033-a, EV-R-20250426-020-a
- **Counterexamples / exceptions:** EV-R-20250109-014-a (FUBO, 2025-01-08: bought above $5 on the day it had broken the prior daily bar low, as a "daily false breakdown , support play"); EV-R-20241106-025-a (HIMS: a well-priced short whose room to the 20 support he misjudged because he had not read the daily).
- **Support timing:** decision-time accounts 2, after the fact 2, posted live 1, on 4 dates · **Period:** 2025-01-06 to 2025-09-30
- **Detail:** KR-0110 ([Market_Context.md](Market_Context.md)); KR-0219 ([Stock_Selection.md](Stock_Selection.md)); KR-0709 ([No_Trade_Conditions.md](No_Trade_Conditions.md)); KR-1100 ([Strategy_Evolution.md](Strategy_Evolution.md))
- **Later evidence:** held and extended, seen on three or more dates. A very strong open drive, or a premarket uptrend that breaks its high, can override the bigger-picture bias for the day. EV-S-20260131-033-a, EV-R-20260305-013-a, EV-S-20260607-003-a, EV-R-20260310-005-a **Contradicted in one part**, the part that limits the bouncy-ball short to a gap down or a daily over-extended uptrend. NFE (March 2026, his "A+ Trade") had neither, and on DVLT (January 2026) a gap up had faded. The rest of the rule stands. EV-R-20260319-001-a, EV-R-20260319-004-a, EV-R-20260110-004-a

### KR-0025 · Room to the next daily level and the gap's location set the value
- **Statement:** Where the gap opens against daily support or resistance, and how much room there is to the next daily level, decide which way he leans and how good a trade can be. "OGN gap down below daily support and no support anymore" was the short he wanted; "Daily chart no any support... the EV of capitulation is so low" was the lesson after a FLNC capitulation long that he took and lost on (2025-02-11). The same daily level reads one way for a strong stock and the other way for a weak one.
- **Type:** preference (expected-value judgement)
- **Strength:** preference
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on separate dates; the pre-open read is reported in a later review ("daily chart if breakdown 7,6.9 , can go to 6", 2025-01-28).
- **Applies when:** selection and target setting; **Does not apply / limits:** how he chooses among several nearby daily levels is rarely explained.
- **Evidence:** EV-R-20250130-004-a, EV-R-20250502-009-a, EV-R-20250212-011-a, EV-R-20250717-016-a
- **Counterexamples / exceptions:** EV-R-20250212-008-a (FLNC: the long was taken without daily support); CC-001 (ARVN gapped onto daily support on the same morning as OGN and was the stated loss).
- **Support timing:** decision-time accounts 1, after the fact 3, posted live 0, on 4 dates · **Period:** 2025-01-28 to 2025-07-16
- **Detail:** KR-0115, KR-0114, KR-0117, KR-0119 ([Market_Context.md](Market_Context.md))
- **Later evidence:** held and extended, seen on three or more dates. Room is also measured to non-chart references: an offering price acts as target and floor, and a market-cap-based fair-drop estimate shows whether room remains. EV-R-20251204-020-a, EV-R-20251224-007-a, EV-R-20260214-012-a, EV-R-20260226-002-a · **Later rules:** KR-1322 ([Later_Evidence.md](Later_Evidence.md)), KR-1323 ([Later_Evidence.md](Later_Evidence.md))

### KR-0026 · Daily over-extension and the "back side"
- **Statement:** After a vertical daily run, the first break of the prior daily bar low marks the "back side" ("this is how lance define", taken up from 2024-12 to 2025-01). In such one-sided daily states he may "Short every possible setup" (he allows the same in a weak downtrend that has gapped below its last daily support, NFE 2025-09-08, KR-0112), and a same-direction gap on an over-extended stock reads as exhaustion. He called these names "outside my playbook" in 2024-09 and made them central in 2025-01, and in 2025-09 and 2025-10 he still could not handle the front side.
- **Type:** context-dependent (a definition that sets the side)
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — the definition and its use are stated for several sessions (2025-01-02, 2025-01-10, 2025-04-28), in posts made after them.
- **Applies when:** daily over-extended runners and crashes; **Does not apply / limits:** "back side" also has intraday and first-big-red-bar senses (CON-086, CON-103). Where ‘short every setup’ ends is open (CON-286, CON-087).
- **Evidence:** EV-R-20250106-001-a, EV-R-20250111-003-a, EV-R-20250429-004-a, EV-R-20250101-002-a, EV-R-20240914-007-a
- **Counterexamples / exceptions:** CC-004 (RR Day 3: higher-timeframe extension overrode a textbook 2-minute bounce short); EV-R-20250909-009-a (NFE: "short every possible short setup" in a weak daily, not an over-extended one); CON-080.
- **Support timing:** decision-time accounts 3, after the fact 2, posted live 0, on 5 dates · **Period:** 2024-09-13 to 2025-04-28
- **Detail:** KR-0111, KR-0112, KR-0113 ([Market_Context.md](Market_Context.md)); KR-1108, KR-1121 ([Strategy_Evolution.md](Strategy_Evolution.md))
- **Later evidence:** held and extended, seen on three or more dates. Backside needs the daily bar to really break the prior low, with prior bar high as stop. He also waits for a 'backside' turn to go long after over-extended falls (DCH, 13 Feb). EV-R-20251212-004-a, EV-R-20260107-003-a, EV-R-20260305-010-a, EV-R-20260305-019-a · **Later rules:** KR-1338 ([Later_Evidence.md](Later_Evidence.md))

### KR-0027 · The day count changes the play
- **Statement:** He trades Day 1, Day 2, Day 3 and multi-day runners differently, and Day 1's close, high and low map Day 2 ("oklo Day 1 close 17.90 ... that can be the intraday day support for day 2"). Which day to attack after a daily turn is unresolved. On 2024-12-31 he wrote "第一日break prior bar low 係最好既attack day" (the first day below the prior bar low is the best attack day); on 2025-09-25, "好多時, 我賺既係佢地既day 2" (often I earn on their Day 2).
- **Type:** context-dependent
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — the day framework is explicit on many dates, but the attack-day preference changes and is contradicted (CON-081, CON-102, CON-284).
- **Applies when:** second-day plays, daily turns, multi-day breakouts; **Does not apply / limits:** focusing on Day 1 and Day 2 made him miss later-day moves ("normally i only focus day 1 or day 2", PONY), which widened his watch.
- **Evidence:** EV-R-20240826-005-a, EV-R-20241119-004-a, EV-R-20250101-002-a, EV-R-20250925-031-a, EV-R-20250507-024-a
- **Counterexamples / exceptions:** CON-212 (a Day-1 attack on CRML three weeks after the stated Day-2 preference).
- **Support timing:** decision-time accounts 2, after the fact 3, posted live 1, on 5 dates · **Period:** 2024-08-23 to 2025-09-25
- **Detail:** KR-0118 ([Market_Context.md](Market_Context.md)); KR-1116 ([Strategy_Evolution.md](Strategy_Evolution.md))
- **Later evidence:** held and extended, seen on three or more dates. Named patterns: quiet day 2, then day-3 break of day-2 high; hard down day closing low, then next-day breakout long on short covering; no pullback after day 1 favours continuation. EV-R-20251205-019-a, EV-R-20251205-020-a, EV-R-20251208-006-a, EV-R-20260109-004-a · **Later rules:** KR-1321 ([Later_Evidence.md](Later_Evidence.md)), KR-1340 ([Later_Evidence.md](Later_Evidence.md))

### KR-0028 · News is a standing input, read by setup
- **Statement:** From 2025-06 he treats the news as a standing check, though not on every candidate, and reads it by setup:
  - breakout longs want news alongside a good daily and huge volume ("daily chart good breakout have news", 2025-05-19);
  - breakdown shorts want "Bad News Gap down, Breakdown daily support";
  - capitulation trades prefer no news ("如果無news, 更加想打", if there is no news, I want to play it more).

  News can remove or cap a trade that is technically valid (ZONE, CC-002; MCRB).
- **Type:** context-dependent (close to mandatory for breakout longs)
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on many dates, and applied to a pre-open decision as early as 2024-08-23 (reported in the review).
- **Applies when:** building and checking candidates; **Does not apply / limits:** which news gaps are tradable for a capitulation or an opening drive is open (CON-120, CON-127, CON-204, CON-273).
- **Evidence:** EV-R-20250520-015-a, EV-R-20250711-027-a, EV-R-20240826-004-a, EV-R-20240909-013-b, EV-R-20251111-004-a
- **Counterexamples / exceptions:** EV-R-20251111-007-a ("我無check 到個news", I did not check the news, 2025-11-10).
- **Support timing:** decision-time accounts 1, after the fact 4, posted live 0, on 5 dates · **Period:** 2024-08-23 to 2025-11-10
- **Detail:** KR-0211, KR-0212, KR-0213, KR-0214, KR-0215 ([Stock_Selection.md](Stock_Selection.md)); KR-0710 ([No_Trade_Conditions.md](No_Trade_Conditions.md))
- **Later evidence:** held and extended, seen on three or more dates. News type matters: offerings are judged by price, size and at-the-market terms; capitulation on news is 'hard mode'. For swing longs he now checks gap-up news first. EV-R-20251209-004-a, EV-S-20251209-007-a, EV-R-20251224-010-a, EV-R-20260317-005-a

### KR-0029 · Extreme gap-downs are long candidates; checking the news before shorting them is a late lesson
- **Statement:** "好多時當pre market gap down 超過30% ... 我都會諗可能要諗埋long" (often, when a stock gaps down more than 30% premarket, I also consider the long), and "anything drop 80%, and pre market show strength, i will consider for long". In 2025-10 and 2025-11 he adds that shorting after a 50% to 60% gap-down risks management releasing good news. The lesson is that the news belongs in the decision: he drew it after shorting ZONE at 0.50 without checking ("我無check 到個news", 2025-11-10).
- **Type:** context-dependent
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — the long view is stated on four dates from 2025-01-15; the news check rests on items from 2025-10 and 2025-11 only.
- **Applies when:** gap-downs of roughly 30% or more; **Does not apply / limits:** gap size and news type are not separated in a stated rule (the news-gap cluster CON-120, CON-127, CON-204, CON-273).
- **Evidence:** EV-R-20250116-029-a, EV-R-20250905-024-a, EV-R-20250916-005-a, EV-R-20251111-010-a, EV-R-20251111-007-a
- **Counterexamples / exceptions:** EV-R-20251031-004-a (FMC, 2025-10-30: "low prob for playing bounce in rubblish stock" in a long-term downtrend, so a large drop alone does not make a long).
- **Support timing:** decision-time accounts 2, after the fact 3, posted live 0, on 4 dates · **Period:** 2025-01-15 to 2025-11-10
- **Detail:** KR-0217, KR-0216 ([Stock_Selection.md](Stock_Selection.md)); KR-1122 ([Strategy_Evolution.md](Strategy_Evolution.md))
- **Later evidence:** held and extended, seen on three or more dates. Trigger and stop stated: no selling or opening drive down, buy the first up move, stop at day low. News type limits it: a bankruptcy gap down was an A+ short (16 December). EV-R-20251212-007-a, EV-R-20251212-010-a, EV-R-20251212-014-a, EV-R-20251224-017-a · **Later rules:** KR-1308 ([Support_After_a_Fall.md](Support_After_a_Fall.md))

### KR-0030 · The group leader frames the name, and relative strength picks it
- **Statement:** On theme days a leader serves as the index for its group ("I keep monitoring nvda as index"), and the plan can wait on it: "等nvda bouncy ball break day low, 然後short every thing i can" (wait for NVDA's bouncy-ball day-low break, then short everything I can). Relative strength or weakness against the leader, peers or index picks the name, and among peers that move together he takes the smallest spread.
- **Type:** discretionary judgement
- **Strength:** discretionary
- **Classification:** EXPLICIT · **Confidence:** HIGH — all four cited records are decision-time accounts (2025-01-22 to 2025-04-07), and the detailed principles show the practice from 2024-10 to 2025-11.
- **Applies when:** theme or sector days and index moves; **Does not apply / limits:** whether to trade the strongest name or the laggard is not settled (CON-122, CON-126).
- **Evidence:** EV-R-20250128-016-a, EV-R-20250128-024-a, EV-R-20250123-028-a, EV-R-20250408-007-a
- **Counterexamples / exceptions:** CON-122 (OPEN).
- **Support timing:** decision-time accounts 4, after the fact 0, posted live 0, on 3 dates · **Period:** 2025-01-22 to 2025-04-07
- **Detail:** KR-0228, KR-0229, KR-0230 ([Stock_Selection.md](Stock_Selection.md)); KR-0107 ([Market_Context.md](Market_Context.md))
- **Later evidence:** held and extended, seen on two dates. On a theme day he bought the laggard so as not to chase peers that had already gapped (a swing, not a day trade). A leveraged ETF can replace a wide-spread stock. EV-R-20251204-030-a, EV-R-20251204-027-a, EV-R-20251202-008-a

### KR-0031 · Two routes to a candidate: the premarket list and live discovery
- **Statement:** Names come from the pre-open watchlist, or are found live from Trade Ideas alerts, the 10:30 scan for strong stocks and the gap list, and are checked against the daily afterwards ("today my winning not from pre market"). An empty premarket means waiting for alerts, not forcing a trade ("I keep waiting trade idea to alert me"). Scanner windows carry their own price, float and liquidity floors, so no single universe band exists.
- **Type:** practice
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on several dates (2024-09-13 to 2025-09-23), with scanner settings and pre-open remarks recorded as they happened.
- **Applies when:** every session; **Does not apply / limits:** how much of the S2 check precedes a fast alert entry is UNKNOWN. Switching quickly to the stock that moves is endorsed, churning on dull days is not.
- **Evidence:** EV-R-20250402-005-a, EV-R-20240916-002-a, EV-R-20250603-003-a, EV-S-20250923-009-a, EV-S-20241231-001-b
- **Counterexamples / exceptions:** none recorded against the two routes. They explain CON-023 and CON-300 (a premarket plan versus the premarket being unable to show which stock will run).
- **Support timing:** decision-time accounts 2, after the fact 3, posted live 2, on 5 dates · **Period:** 2024-09-13 to 2025-09-23
- **Detail:** KR-0901 ([Decision_Hierarchy.md](Decision_Hierarchy.md)); KR-0224, KR-0226, KR-0227, KR-0207, KR-0225 ([Stock_Selection.md](Stock_Selection.md)); KR-0121 ([Market_Context.md](Market_Context.md))
- **Later evidence:** held, seen on three or more dates. EV-R-20260130-003-a, EV-R-20260115-008-a, EV-S-20260319-046-a, EV-S-20260319-049-a · **Later rules:** KR-1336 ([Later_Evidence.md](Later_Evidence.md))

### S3 · Session plan: levels, scenarios, alerts, targets

### KR-0035 · Write the plan before the open: levels, scenarios, named triggers and alerts
- **Statement:** The pre-open watchlist carries names, levels, grades and a risk row. Most names carry a grade and levels only; for some he also writes an ‘if X, then Y’ scenario that names the trigger and sets a price alert: "so I alert 2.50 for Second day Breakdown , Trend continuation"; "8.7 area you can draw line in pre market ... so if open bounce to that area ... i would be interested in short". The premarket supplies levels and plans; no premarket execution is documented.
- **Type:** practice
- **Strength:** preference
- **Classification:** OBSERVED · **Confidence:** HIGH — all five cited records were coded as before the decision (2024-08-23 to 2025-05-21), including a pre-session watchlist image.
- **Applies when:** the planned route; **Does not apply / limits:** the discovered route leaves little time for a plan (KR-0031). His charts show which levels he draws far more often than they explain why.
- **Evidence:** EV-R-20240826-007-a, EV-R-20250106-014-a, EV-R-20250107-036-a, EV-R-20241008-017-a, EV-R-20250522-004-a · **Charts:** IMG-79dcf1a0a44b
- **Counterexamples / exceptions:** EV-R-20250603-003-a (a day whose trades came from live alerts, not from the plan).
- **Support timing:** decision-time accounts 5, after the fact 0, posted live 0, on 5 dates · **Period:** 2024-08-23 to 2025-05-21
- **Detail:** KR-0221 ([Stock_Selection.md](Stock_Selection.md)); KR-0813 ([Psychology.md](Psychology.md)); KR-0714 ([No_Trade_Conditions.md](No_Trade_Conditions.md)); KR-0311 ([Entry_Logic.md](Entry_Logic.md))
- **Later evidence:** held and extended, seen on three or more dates. Prepared plans can be two-sided (long above, short below a range). A watchlist sheet also carries a market view and a day-level risk grade. EV-R-20251205-047-a, EV-R-20260130-008-a, EV-R-20260310-010-a, EV-R-20260310-014-a · **Later rules:** KR-1335 ([Later_Evidence.md](Later_Evidence.md))

### KR-0036 · No defined level, no trade
- **Statement:** He wants a trade to have a level from the daily or 15-minute chart, the premarket ("pre market before open, give me 6.12 support") or live structure, and a stock between levels is ignored ("no man land"). When the level and live selling disagree, the level decides where to act: "the chart show $6 is the spot to short, not 6.2x 6.3x !". Choppy bars at a level disqualify it ("好chok ... 會預佢D breakout 唔clean", very choppy, I expect its breakouts not to be clean), though small range scalps in chop are taken on purpose.
- **Type:** disqualifier (a stock between levels)
- **Strength:** preference
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — explicit on several dates. The three sources of levels are the researcher's structure, and how he picks among nearby levels is rarely explained.
- **Applies when:** every entry; **Does not apply / limits:** range scalps use the edges of the range as the levels ([SET-RANGE-SCALP](Setups/SET-RANGE-SCALP.md)).
- **Evidence:** EV-R-20241010-001-c, EV-R-20251021-031-a, EV-S-20251003-001-a, EV-R-20241105-002-a, EV-R-20250502-021-a
- **Counterexamples / exceptions:** EV-R-20250212-011-a (FLNC, a capitulation long taken with "no any support" on the daily; that entry lost); CON-277 (range scalps as a fallback or as a deliberate source of income).
- **Support timing:** decision-time accounts 2, after the fact 3, posted live 1, on 5 dates · **Period:** 2024-10-09 to 2025-10-20
- **Detail:** KR-0708, KR-0705 ([No_Trade_Conditions.md](No_Trade_Conditions.md)); KR-0903 ([Decision_Hierarchy.md](Decision_Hierarchy.md)); KR-0127 ([Market_Context.md](Market_Context.md))
- **Later evidence:** held and extended, seen on three or more dates. A measured-move area, or sheer extension in a range-bound name, can also locate an entry without a chart level. EV-R-20260107-011-a, EV-R-20260130-008-a, EV-R-20260306-010-a, EV-R-20260113-032-a

### KR-0037 · The premarket is read through the daily
- **Statement:** For an opening drive he wants a gap through a daily level in the direction of the daily trend and a premarket that consolidates near its extreme, then he trades the premarket level break. His checklist: "1 gap up/ down , break the daily Support and resistance 2 follow daily trend ... 3 pre market show weakness, can't make any bounce , and consolidation near day low 4 Short the pre market support breakdown". Tight, steady premarket ranges are preferred, and a premarket that is already over-extended ("i hate this open if short bias"), or a missing gap, lowers the candidate.
- **Type:** preference (a checklist for the opening drive)
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — the checklist is stated on 2024-09-20 and used in reviews of several 2025-01 sessions.
- **Applies when:** gappers on the planned route; **Does not apply / limits:** he often misses the opening-drive leg itself (CON-272).
- **Evidence:** EV-R-20240922-001-b, EV-R-20250107-014-a, EV-R-20250106-010-a, EV-R-20250130-005-a, EV-R-20250124-018-a
- **Counterexamples / exceptions:** CON-272 (EXPLAINED).
- **Support timing:** decision-time accounts 4, after the fact 1, posted live 0, on 5 dates · **Period:** 2024-09-20 to 2025-01-28
- **Detail:** KR-0120 ([Market_Context.md](Market_Context.md)); KR-0222, KR-0223 ([Stock_Selection.md](Stock_Selection.md))
- **Later evidence:** held and extended, seen on three or more dates. After a massive gap down, a premarket range with no opening selling supports a long against the gap. A name's own opening habit can replace the premarket structure. EV-R-20251202-003-a, EV-R-20260320-010-a, EV-R-20260310-005-a, EV-R-20260116-005-a

### KR-0038 · Name the target and the room to it before entry
- **Statement:** The target is set in the plan, and the room to it is part of the EV judgement. Mean-reversion trades of any label target the 10 EMA first, then the 20 EMA and VWAP ("the ema 10 $4 dollar away which is good for me to define good capi target"). Continuation and level trades target the next level on the chart. Measured moves and offering prices are occasional targets, and a trade whose target has already been reached is not taken.
- **Type:** practice (default targets)
- **Strength:** preference
- **Classification:** EXPLICIT · **Confidence:** HIGH — targets set before entry are reported in reviews of several dates (2024-11-06 to 2025-06-02) and restated in 2025-10.
- **Applies when:** every planned trade; **Does not apply / limits:** he often exits before the target (KR-0072, KR-0073).
- **Evidence:** EV-R-20250402-011-a, EV-R-20241107-007-a, EV-R-20250426-011-a, EV-R-20250603-016-a, EV-R-20251014-006-a
- **Counterexamples / exceptions:** none recorded of an entry with no target in view; early exits are management questions (KR-0073).
- **Support timing:** decision-time accounts 4, after the fact 1, posted live 0, on 5 dates · **Period:** 2024-11-06 to 2025-10-13
- **Detail:** KR-0400, KR-0401, KR-0402, KR-0403 ([Exit_Logic.md](Exit_Logic.md)); KR-0124 ([Market_Context.md](Market_Context.md))
- **Later evidence:** held and extended, seen on three or more dates. He calls the offering price the target every time on offering news. The expected reward set at entry then governs management: tighter near the target. EV-S-20260211-003-a, EV-S-20251220-003-a, EV-R-20251224-005-a, EV-R-20260421-005-a · **Later rules:** KR-1328 ([Later_Evidence.md](Later_Evidence.md))

### S4 · Live context: the open, the index, time of day

### KR-0040 · The open tests the plan, and live price at the level can veto it
- **Statement:** The open confirms or refuses the daily thesis. "actually this opening range tell me fubo so strong!!! ... all dropping, and fubo just breakdown prior daily bar low, and it can't drop anymore?" turned a short bias into a pass, and later into a long at a level. When price at the level does not do what the plan expects, the plan yields: a pass, a smaller trade, or an alert near the level and another stock. It flips only when the level answers decisively (KR-0075).
- **Type:** context-dependent (override)
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — four decision-time accounts on three dates (2024-12-12, 2025-01-06, 2025-01-08), with more in the detailed principles.
- **Applies when:** the first minutes, and any test of a planned level; **Does not apply / limits:** no sit-out rule for the first minutes is documented.
- **Evidence:** EV-R-20250109-011-a, EV-R-20250109-014-a, EV-R-20241213-017-a, EV-R-20250107-041-a · **Charts:** IMG-51ce659ecd45
- **Counterexamples / exceptions:** EV-R-20251016-014-a (CRML: the daily conviction overrode a refusing open; he opened that day's review with it as "my worst trade"; CC-007).
- **Support timing:** decision-time accounts 4, after the fact 0, posted live 0, on 3 dates · **Period:** 2024-12-12 to 2025-01-08
- **Detail:** KR-0122, KR-0126 ([Market_Context.md](Market_Context.md)); KR-0308 ([Entry_Logic.md](Entry_Logic.md))
- **Later evidence:** held, seen on three or more dates. EV-R-20260310-020-a, EV-R-20251205-050-a, EV-R-20260115-006-a, EV-R-20260418-003-a

### KR-0041 · The index times and vetoes entries; after a shock it frames the stock
- **Statement:** He uses the index situationally. He waited for "spy 真係出red bar 似要跌" (SPY really printing a red bar that looked like falling) before shorting stocks with little tape, and SPY breaking its opening-range high argued against a short. On the panic day of 2025-04-07 he called the "big picture ... the key factor", read the index first and traded stocks by their relation to it; whether index momentum alone is an acceptable trigger is open (CON-021).
- **Type:** optional confirmation (context-dependent)
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — explicit on several dates, but the index appears on a minority of review dates (at least 14 of 187), and its role as a trigger is unresolved.
- **Applies when:** strong index moves, panic days, stocks with little tape; **Does not apply / limits:** a sector leader can take the index's place (KR-0030).
- **Evidence:** EV-R-20250123-029-a, EV-R-20250128-005-a, EV-R-20250408-009-a, EV-R-20250507-008-a
- **Counterexamples / exceptions:** CON-021 (OPEN) and CON-104 (a stock's own daily against an index shock).
- **Support timing:** decision-time accounts 3, after the fact 1, posted live 0, on 4 dates · **Period:** 2025-01-22 to 2025-05-06
- **Detail:** KR-0106, KR-0108 ([Market_Context.md](Market_Context.md)); KR-0306 ([Entry_Logic.md](Entry_Logic.md))
- **Later evidence:** held and extended, seen on two dates. When the index breaks down intraday and on the daily together, he turns the stock search to names that can be shorted on a breakdown. EV-R-20260213-009-a, EV-S-20260607-003-a · **Later rules:** KR-1339 ([Later_Evidence.md](Later_Evidence.md))

### KR-0042 · Time of day: the opening window, then alerts and the 10:30 scan
- **Statement:** Most timed entries fall in the first 30 minutes (20 of the 33 taken trades with a timed entry start before 10:00). Around 10:30 he scans the strongest movers for small ranges at the top, a named playbook from 2025-02-13, and sets alerts, because that form mostly comes later ("去到10:54 alert 先中", the alert only fired at 10:54). He says he normally limits himself to about 10:30 ("i just 10:30 want to end , and check what stock strong and range at top"), with one statement of trading to 1:30.
- **Type:** context-dependent
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — the scan and the window are explicit; the entry-time count covers only 33 timed entries, and the window is contested (CON-083, CON-254).
- **Applies when:** every session; **Does not apply / limits:** multi-day breakouts can break at any time ("如果我只炒頭一個鐘, 好大機率會miss", if I only trade the first hour, I will very likely miss them).
- **Evidence:** EV-R-20250214-012-a, EV-R-20250605-005-a, EV-R-20250607-009-a, EV-R-20250714-012-a, EV-R-20250507-032-a
- **Counterexamples / exceptions:** CON-254 (the preferred late form versus his early finish, OPEN).
- **Support timing:** decision-time accounts 2, after the fact 3, posted live 0, on 5 dates · **Period:** 2025-02-13 to 2025-07-11
- **Detail:** KR-0123 ([Market_Context.md](Market_Context.md)); KR-0313, KR-0314 ([Entry_Logic.md](Entry_Logic.md)); KR-1115, KR-1119 ([Strategy_Evolution.md](Strategy_Evolution.md)); KR-0715 ([No_Trade_Conditions.md](No_Trade_Conditions.md))
- **Later evidence:** held and extended, seen on three or more dates. He describes trading from 9:00 to 2:00 (HKT evening onwards), regrets resting before an 11:52 setup, and reviews many midday and afternoon breakdowns. No 10:30 scan appears. EV-R-20260130-012-a, EV-R-20260226-004-a, EV-S-20260320-068-a, EV-R-20251223-004-a

### S5 · Setup formation at the level

### KR-0045 · Chart first: tape is read inside a chart setup, never instead of it
- **Statement:** "every trade based on the chart first ... no chart no trade": entries come from a chart setup at a known level, and tape is read inside it. Watching tape without a chart setup is how he describes his overtrading ("yesterday is the day watch too much tape again"; "the tape just make me easily over trading").
- **Type:** mandatory condition
- **Strength:** mandatory
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — explicit on three dates (2025-04-02 to 2025-10-05), all after the fact.
- **Applies when:** every entry; **Does not apply / limits:** reading tape at a daily support without a minute chart still uses a level ("I can use daily chart to spot daily support").
- **Evidence:** EV-S-20250925-016-a, EV-S-20250925-019-a, EV-R-20250403-003-a, EV-S-20251005-002-a
- **Counterexamples / exceptions:** none recorded of an accepted tape-only entry; tape-only entries are treated as errors.
- **Support timing:** decision-time accounts 0, after the fact 4, posted live 0, on 3 dates · **Period:** 2025-04-02 to 2025-10-05
- **Detail:** KR-0300, KR-0309 ([Entry_Logic.md](Entry_Logic.md)); KR-0801 ([Psychology.md](Psychology.md))
- **Later evidence:** held, seen on three or more dates. EV-R-20260107-013-a, EV-R-20260107-007-a, EV-S-20260208-002-a, EV-S-20260211-003-a

### KR-0046 · The setup's own structure must form before the trigger
- **Statement:** Each setup family has a qualification that comes before the trigger: a climax for a capitulation; a base of small bars for a bouncy ball ("ASAN i set alert at 11.60 area for bouncy ball opp if it can form bouncy ball a few bar there"); consolidation near the high for a range-at-top breakout ("meet resistacne, set alert -> wait consolidation near top -> breakout long"); a lower high after a turn. Without it the decision is "too early", and the decision is to wait.
- **Type:** mandatory condition for the named setups
- **Strength:** mandatory
- **Classification:** EXPLICIT · **Confidence:** HIGH — reported in reviews of several dates (2025-03-11, 2025-04-15, 2025-04-28) and in passes such as PSKY (CC-020).
- **Applies when:** every named setup ([Setup map](#setup-map)); **Does not apply / limits:** the anticipation variants of KR-0056. Setup labels overlap ([Setup_Taxonomy.md](Setup_Taxonomy.md)).
- **Evidence:** EV-R-20250312-002-a, EV-R-20250607-016-a, EV-R-20250814-016-a, EV-R-20250429-004-a, EV-R-20250416-009-a
- **Counterexamples / exceptions:** the early entries of KR-0056; CON-141.
- **Support timing:** decision-time accounts 3, after the fact 2, posted live 0, on 5 dates · **Period:** 2025-03-11 to 2025-08-13
- **Detail:** KR-0323, KR-0325 ([Entry_Logic.md](Entry_Logic.md)); KR-0713 ([No_Trade_Conditions.md](No_Trade_Conditions.md)); KR-1103 ([Strategy_Evolution.md](Strategy_Evolution.md))
- **Later evidence:** held and extended, seen on three or more dates. Proper consolidation is judged on time (back to the 10/20 EMA) and tightness. A daily backside needs a real break of the prior daily bar low. EV-R-20260319-006-a, EV-S-20260319-056-a, EV-R-20260106-002-a, EV-R-20251212-004-a · **Later rules:** KR-1334 ([Later_Evidence.md](Later_Evidence.md))

### KR-0047 · A capitulation needs a climax, then a turn
- **Statement:** From 2025-07-14 he names volume of about x2 on the bar as the capitulation signal ("now i trade capitualtion , always look for the 2x vol as a signal for me to get in"; "Capitulation must look at Vol !!"), ideally into a daily level after a run of daily bars, with the 10 and 20 EMA and VWAP as targets. Over-extension made of steady small bars is not a capitulation. In very crowded or very large names the volume rise is judged relatively, because x2 rarely prints ("if you wait vol x2, then you will miss", BITF, 2025-10-14). The climax is necessary but not sufficient, and which x2 bar counts is open (CON-285, CON-203).
- **Type:** mandatory condition for full size, except in crowded names
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — explicit on five dates from 2025-07-14 to 2025-10-13, including a remark in the room before the entry ("waiting vol bar x2 ... then i will find spot to long", 2025-09-24).
- **Applies when:** capitulation longs and shorts from 2025-07; **Does not apply / limits:** before 2025-07 the turn signal he names varies (tape, a 1-minute bar break). When price and volume do not peak on one bar he trades smaller rather than passing (KR-0004).
- **Evidence:** EV-R-20250715-016-a, EV-R-20250903-004-a, EV-S-20250924-011-a, EV-R-20251014-006-a, EV-R-20250718-028-a
- **Counterexamples / exceptions:** EV-R-20251015-037-a and EV-R-20251015-042-a (crowded and large names: relative volume, with x2 as the simpler rule for beginners); EV-R-20251010-020-a (GPUS: volume doubled again and the position lost 1k in a second); CC-019 (UAMY, an over-extended drop into support without the climax, against BULL); CON-285 (OPEN).
- **Support timing:** decision-time accounts 1, after the fact 4, posted live 1, on 5 dates · **Period:** 2025-07-14 to 2025-10-13
- **Detail:** KR-1110, KR-1111, KR-1126 ([Strategy_Evolution.md](Strategy_Evolution.md)); KR-0304 ([Entry_Logic.md](Entry_Logic.md))
- **Later evidence:** held and extended, seen on three or more dates. The climax is also read on price (bar about double) and distance from the EMA. News-driven capitulation is a hard mode. A very large company may qualify on over-extension alone. EV-R-20260113-025-a, EV-R-20260312-004-a, EV-R-20260325-015-a, EV-R-20260414-002-a · **Later rules:** KR-1326 ([Later_Evidence.md](Later_Evidence.md)), KR-1341 ([Later_Evidence.md](Later_Evidence.md))

### KR-0048 · Do not chase: a move that has already happened is not entered
- **Statement:** His rule is not to enter once the move is over-extended into a level ("any over extended run into S/R level, don't chase"), the alert came after the flush, the gap has run to the target, or the stock is on Day 3 ("no point for me to chase short in over extended trend"). He waits for the bounce or the next structure, and at an extreme he looks at the other side. When he chases anyway he calls it "fomo" or an "old problem", tied to a daily bias or a move he had just missed (CRML and BITF, 2025-10-15).
- **Type:** disqualifier (over-extended moves)
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated on several dates from 2025-01-02 to 2025-10-15, but all five cited records were posted after the session and three of them are chases he took (CRML, BITF, VSAT).
- **Applies when:** any entry; **Does not apply / limits:** "chase short fast" at the open means speed at a fresh premarket-level break, not a stretched entry (CON-061, KR-0062).
- **Evidence:** EV-R-20250130-036-a, EV-R-20250106-010-a, EV-R-20251016-017-a, EV-R-20251016-020-a, EV-R-20250212-004-a
- **Counterexamples / exceptions:** chases he accepted: EV-R-20250405-017-a (NIO, TAL, IQ: small spread and huge liquidity, "i can chase and out if I want to"), EV-R-20251010-012-a (GPUS, "0.55 chase short", +1.7k), EV-R-20250805-010-a (JOBY, "break pre market and daily resistance chase long"); EV-R-20251016-014-a (CRML, the chase he calls that day's worst trade); CON-251 (a chased long accepted in one case and rejected in another).
- **Support timing:** decision-time accounts 5, after the fact 0, posted live 0, on 4 dates · **Period:** 2025-01-02 to 2025-10-15
- **Detail:** KR-0712 ([No_Trade_Conditions.md](No_Trade_Conditions.md)); KR-0803, KR-0804 ([Psychology.md](Psychology.md)); KR-0116 ([Market_Context.md](Market_Context.md)); KR-0629 ([Risk_Management.md](Risk_Management.md))
- **Later evidence:** held, seen on three or more dates. EV-R-20260311-006-a, EV-S-20260131-032-a, EV-R-20251204-030-a, EV-R-20260325-048-a · **Later rules:** KR-1339 ([Later_Evidence.md](Later_Evidence.md))

### KR-0049 · Shorting a top: from the top itself to the first lower high
- **Statement:** In 2024 he mostly shorted upside capitulations at the top, although he already described waiting for a lower high (EV-R-20241003-004-a, 2024-10-02). From 2025-01-21 he presents the first lower high after a capitulation (ANTI, "this is new setup") and the bounce short after a big up-move and a crash as the ways to wait for the turn. In 2025-10 he restricted them to stocks that are also over-extended on the daily ("如果only intraday over extended , 我唔係太想lower high short", if only intraday over-extended, I don't really want the lower-high short), and on 2025-10-20 he said he cannot short the top.
- **Type:** context-dependent (changed over time)
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — each step is in his words, but ANTI rests on one definition post, one stated win and a few misses.
- **Applies when:** over-extended runners after a capitulation; **Does not apply / limits:** the long mirror (first higher low) is shown once.
- **Evidence:** EV-R-20240827-006-a, EV-R-20240830-007-a, EV-R-20250122-025-a, EV-R-20251008-053-a, EV-R-20251021-016-a
- **Counterexamples / exceptions:** CON-085 (a checklist for good short capitulations in 2025-01 and 2025-07, against "唔識short 個頂", I can't short the top, in 2025-10; OPEN).
- **Support timing:** decision-time accounts 1, after the fact 4, posted live 0, on 5 dates · **Period:** 2024-08-26 to 2025-10-20
- **Detail:** KR-1112, KR-1109, KR-1113 ([Strategy_Evolution.md](Strategy_Evolution.md))
- **Later evidence:** held and extended, seen on three or more dates. Short side opens at backside (daily break of prior bar low). The long mirror, a higher low, recurs. A three-leg intraday run into yesterday's high was still graded A+ short. EV-R-20251212-004-a, EV-R-20260107-003-a, EV-R-20251218-013-a, EV-R-20251218-017-a

### S6 · Trigger decision: trigger, stop, size and execution

### KR-0055 · Wait for the trigger
- **Statement:** The default is to act only when the trigger prints: a level break, a 1- or 2-minute prior-bar break, a tape event at the level, or a fill at the level. Each family has its own default trigger. Asked which touch of a held ask was the entry, he answered in the room: "after the breakout". Before the trigger, the decision is a named wait with an alert (KR-0006).
- **Type:** practice (default)
- **Strength:** preference
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on several dates from 2024-10-07 to 2025-09-24, once in the room during the session (2025-09-24); the others are reviews.
- **Applies when:** every entry; **Does not apply / limits:** the documented anticipation variants (KR-0056).
- **Evidence:** EV-S-20250924-015-a, EV-R-20241119-008-a, EV-R-20241008-018-a, EV-R-20241205-010-a, EV-R-20250109-014-a
- **Counterexamples / exceptions:** EV-R-20250507-008-a (a short "far before the breakdown" on SPY momentum); EV-R-20250528-010-a (PDD: "should be long and risk prior bar low before breakout"); KR-0056.
- **Support timing:** decision-time accounts 4, after the fact 1, posted live 1, on 5 dates · **Period:** 2024-10-07 to 2025-09-24
- **Detail:** KR-0315, KR-0301, KR-0323 ([Entry_Logic.md](Entry_Logic.md))
- **Later evidence:** held and extended, seen on three or more dates. Some entries use no price trigger: starter lots caught into a flush, and a short at the opening bell on a prepared expectation. EV-R-20260311-009-a, EV-R-20260424-010-a, EV-R-20260325-019-a, EV-R-20260113-021-a

### KR-0056 · Entering before the break is a documented variant, not the rule
- **Statement:** He sometimes enters before the break in four situations:
  - inside a tight base with the stop one bar away (building a short at a 2-minute bar high touched by "so many bar");
  - at a held order ("actually I spot the hold ask, and short 4.19 first");
  - in the last seconds before a round-number break ("i even try to add 14.98 14.99 expecting to breakout 15.00");
  - when the index is already moving ("this is the moment, far before the breakdown, but spy dropping so huge already").

  When an early entry is acceptable is one of the five high-impact open questions (CON-141, CON-208).
- **Type:** exception (to KR-0055)
- **Strength:** discretionary
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — the variants are in his words, but the cases are mostly reviews of trades that worked, so selection bias is possible.
- **Applies when:** the four conditions above; **Does not apply / limits:** no stated rule limits how far before the break, or at what size.
- **Evidence:** EV-R-20241213-013-a, EV-R-20250107-027-a, EV-R-20250507-008-a, EV-R-20250508-011-a
- **Counterexamples / exceptions:** CC-009 (CPRI) and CC-010 (IONQ), where the later entry on the turn was the better one.
- **Support timing:** decision-time accounts 2, after the fact 2, posted live 0, on 4 dates · **Period:** 2024-12-12 to 2025-05-07
- **Detail:** KR-0316 ([Entry_Logic.md](Entry_Logic.md))
- **Later evidence:** held and extended, seen on three or more dates. More variants: starter lots in a measured-move area, a short at the open on habit, an early equal-high break ahead of the day-1 high. On a clean, hard-to-fill chart he enters early. EV-R-20260109-008-a, EV-R-20260306-010-a, EV-S-20260529-010-a, EV-R-20260325-021-a · **Later rules:** KR-1321 ([Later_Evidence.md](Later_Evidence.md)), KR-1340 ([Later_Evidence.md](Later_Evidence.md))

### KR-0057 · The stop sits at the trigger structure
- **Statement:** The initial stop is the trigger bar, or one cent beyond the level ("I short so near 14.58/14.59, stop 14.61"; "allow me to use 1min bar low as stop"; "stop only 0.02"), and tight stops are the default. A wider day-low (or day-high) stop is used for strong-news, capitulation and daily or swing setups ("stop loss = day low"); on FUTU he concluded afterwards that such a stop calls for smaller size (KR-0059).
- **Type:** practice
- **Strength:** preference
- **Classification:** EXPLICIT · **Confidence:** HIGH — all four cited records are decision-time accounts (2024-11-14 to 2025-06-02).
- **Applies when:** every entry; **Does not apply / limits:** the realised loss can far exceed the planned stop (KR-0071). Which bar timeframe to use is open (KR-0058).
- **Evidence:** EV-R-20241115-015-a, EV-R-20241119-015-a, EV-R-20250603-016-a, EV-R-20241127-004-a
- **Counterexamples / exceptions:** none recorded of a stop placed away from the trigger structure without a stated reason.
- **Support timing:** decision-time accounts 4, after the fact 0, posted live 0, on 4 dates · **Period:** 2024-11-14 to 2025-06-02
- **Detail:** KR-0608, KR-0607, KR-0609 ([Risk_Management.md](Risk_Management.md)); KR-1104 ([Strategy_Evolution.md](Strategy_Evolution.md))
- **Later evidence:** held and extended, seen on three or more dates. Starter lots into a flush may carry no stop, sized to be sat through, until a doubled-volume bar gives the day low. If price fails to move at once he may cut immediately. EV-R-20251212-004-a, EV-R-20260306-010-a, EV-R-20260312-009-a, EV-R-20260325-031-a · **Later rules:** KR-1327 ([Later_Evidence.md](Later_Evidence.md))

### KR-0058 · One-minute or two-minute bar: no stated rule
- **Statement:** Both bars are used for triggers, initial stops and trails on early and late dates: the 2-minute bar low to "sit whole trend", or when it lies "just 0.01-0.02 below the entry price"; the 1-minute bar for breakout-bar stops and capitulation entries. That split by setup is the researcher's reading; Oliver never states it.
- **Type:** discretionary judgement
- **Strength:** discretionary
- **Classification:** OBSERVED · **Confidence:** MEDIUM — both bars are documented on early and late dates; the split by setup is INFERRED and LOW.
- **Applies when:** every trigger and trail; **Does not apply / limits:** escalation ESC-TB-R-2025-05-b-01 on this point is UNRESOLVED.
- **Evidence:** EV-R-20241017-019-a, EV-R-20250605-007-a, EV-R-20241111-012-a, EV-R-20241114-048-a, EV-R-20241115-009-a
- **Counterexamples / exceptions:** CON-041, CON-084, CON-142 (all OPEN).
- **Support timing:** decision-time accounts 2, after the fact 3, posted live 0, on 5 dates · **Period:** 2024-10-16 to 2025-06-04
- **Detail:** KR-0303 ([Entry_Logic.md](Entry_Logic.md)); KR-1104 ([Strategy_Evolution.md](Strategy_Evolution.md)); KR-0611 ([Risk_Management.md](Risk_Management.md))
- **Later evidence:** held, seen on three or more dates. EV-R-20260227-009-a, EV-R-20260227-012-a, EV-R-20251208-014-a, EV-S-20251220-010-a

### KR-0059 · Put the entry where the stop can be closest; a far stop costs the full size
- **Statement:** He looks for "the lowest risk to trade" and places the entry where the stop can be tightest. If the entry location makes the proper stop too far, his answers are a smaller size with a day-low stop, a quick profit, or sometimes a pass: "because if i risk the proper stop at high 118 , that risk me more than $1".
- **Type:** preference (entry location and size)
- **Strength:** preference
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — in his words on several dates (2024-12-09 to 2025-05-07), but no cited record shows a trade removed for this reason; KR-0320 rates the same rule as a preference, MEDIUM.
- **Applies when:** every entry; **Does not apply / limits:** day-low stops for strong-news and capitulation setups are wide by design and are paired with smaller size (KR-0057).
- **Evidence:** EV-R-20250131-015-a, EV-R-20241210-032-a, EV-R-20241210-014-a, EV-R-20250508-024-a
- **Counterexamples / exceptions:** EV-R-20250212-004-a (a chased short with a tight stop that spiked against him at once).
- **Support timing:** decision-time accounts 3, after the fact 1, posted live 0, on 3 dates · **Period:** 2024-12-09 to 2025-05-07
- **Detail:** KR-0320 ([Entry_Logic.md](Entry_Logic.md)); KR-0612 ([Risk_Management.md](Risk_Management.md))
- **Later evidence:** held and extended, seen on three or more dates. A large potential reward justifies the wider day-low stop over a tighter bar stop, and a small starter size can replace a stop altogether. EV-R-20260306-010-a, EV-R-20260306-013-a, EV-S-20251220-009-a, EV-R-20260321-008-a · **Later rules:** KR-1327 ([Later_Evidence.md](Later_Evidence.md))

### KR-0060 · Size by grade and EV, inside the liquidity cap
- **Statement:** Size follows the grade (A+ means "can I Size very aggressively and hold longer") and the EV at entry, capped by liquidity. Risk is worked out from size and stop distance, not from a fixed "R". In 2025-02 he set a procedure: after an A setup, return to a base of about 1,800 (units not stated), and step up to the 4k, 7k or 14k tier only after a conscious EV check at entry. Unfamiliar, out-of-playbook or unconfirmed trades get test size ("i just play very small size to test").
- **Type:** discretionary judgement (core sizing principle)
- **Strength:** discretionary
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on several dates, with test-size entries reported in reviews (2024-11-11, 2025-03-11).
- **Applies when:** every entry; **Does not apply / limits:** size units ("5k", "7k") are never defined, and no win rate or R multiple can be computed from the records.
- **Evidence:** EV-R-20250307-015-a, EV-R-20250212-024-a, EV-R-20241112-008-a, EV-R-20250312-023-a, EV-R-20241101-031-a
- **Counterexamples / exceptions:** under-sizing A+ trades is a recurring mistake (KR-0089); size on poor days is disputed (CON-062, CON-301).
- **Support timing:** decision-time accounts 2, after the fact 3, posted live 0, on 5 dates · **Period:** 2024-10-31 to 2025-03-11
- **Detail:** KR-0600, KR-0601, KR-0604, KR-0605, KR-0603 ([Risk_Management.md](Risk_Management.md))
- **Later evidence:** held and extended, seen on three or more dates. Short-sale restriction and scarce borrow lower EV. For swings he gives a ladder of equity: 2-3%, 5%, at most 10%, or 20% for large caps. EV-R-20260109-012-a, EV-R-20260110-008-a, EV-R-20251218-018-a, EV-R-20251204-032-a

### KR-0061 · Volume, tape and the index resize a trade; they rarely decide its direction
- **Statement:** Volume is a dial set by family. About x2 is needed for a full-size capitulation (relative volume in crowded names, KR-0047); for a breakout, "Check vol spike or not, if yes -> EV of breakout increased"; volume alone is not enough for a breakdown. Tape and the 1-minute bar break are two ways to time a turn, and tape confirms a trade rather than carrying it, because tape can deceive. Held bids and asks are leaned on with a one-tick stop or traded on their break, and "those opp you can play huge size with tape confimation".
- **Type:** optional confirmation (size modifier)
- **Strength:** preference
- **Classification:** EXPLICIT · **Confidence:** HIGH — explicit on many dates; the trades it describes include the HIVE short sized down for lack of tape (2025-10-20).
- **Applies when:** sizing and timing at the trigger; **Does not apply / limits:** the index can stand in for missing tape (KR-0041).
- **Evidence:** EV-R-20250917-038-a, EV-R-20251021-031-a, EV-R-20250607-016-a, EV-R-20241227-009-a, EV-R-20240926-007-a
- **Counterexamples / exceptions:** CON-140 (tape as a prerequisite versus the bar break as a substitute, EXPLAINED but rated weak); CON-161 (tape versus bar for exits).
- **Support timing:** decision-time accounts 2, after the fact 3, posted live 0, on 5 dates · **Period:** 2024-09-25 to 2025-10-20
- **Detail:** KR-0304, KR-0306, KR-0302, KR-0309, KR-0310 ([Entry_Logic.md](Entry_Logic.md)); KR-0624 ([Risk_Management.md](Risk_Management.md))
- **Later evidence:** held and extended, seen on three or more dates. He often enters only when he can watch the book. A held-ask break he had watched premarket can itself be the trigger for huge size. EV-R-20260321-004-a, EV-R-20260424-012-a, EV-R-20260325-040-a, EV-S-20260127-002-a

### KR-0062 · Speed and fills shape the entry
- **Statement:** The best entry lasts seconds ("基本上就係得幾秒你可以買", basically you have a few seconds to buy). A late fill therefore means a smaller position ("i chase 1.87 so i didn't have huge size"), and a stretched move means no entry. Orders go one tick through the level or one tick inside a held order. Fills fail most on real breaks, under SSR and in fast, wide names. At the open, fresh breaks of premarket levels are taken fast ("opening drive breakdown pre market low chase short fast").
- **Type:** context-dependent (execution constraint)
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — three cited records are decision-time accounts (2024-11-19 to 2025-01-30), and lateness costing size recurs to 2025-09-29.
- **Applies when:** every entry; **Does not apply / limits:** order types are rarely stated.
- **Evidence:** EV-R-20241120-014-a, EV-R-20241210-013-a, EV-R-20250131-008-a, EV-R-20250718-031-a, EV-R-20250930-016-a
- **Counterexamples / exceptions:** none recorded in the detailed principles.
- **Support timing:** decision-time accounts 3, after the fact 2, posted live 0, on 5 dates · **Period:** 2024-11-19 to 2025-09-29
- **Detail:** KR-0317, KR-0318, KR-0319, KR-0311, KR-0312 ([Entry_Logic.md](Entry_Logic.md))
- **Later evidence:** held and extended, seen on three or more dates. When the book is very lopsided, an order at the level will not fill, so he wants to be positioned before the break. EV-R-20251217-035-a, EV-S-20260529-001-a, EV-S-20260131-028-b, EV-R-20251203-005-a

### KR-0063 · Build the position in steps, and add only on a fresh trigger in your favour
- **Statement:** A first entry, sized to his confidence, is followed by the main size at a second trigger that proves the stock: "then i try to long near the pullback low, and break $5 add more". Adds wait for a fresh trigger in the trade's favour. In a flush he scales in, reduces when wrong and adds back when right: "down there buy buy buy , 唔對路, 減減減, 最後一野見對路又再加返" (it didn't look right, so reduce, reduce, reduce; when it finally looked right, add back). No general averaging-down rule exists.
- **Type:** practice
- **Strength:** preference
- **Classification:** OBSERVED · **Confidence:** HIGH — four decision-time trade accounts from 2024-11-14 to 2025-10-09.
- **Applies when:** any position he means to size up; **Does not apply / limits:** short-side constraints limit adds and re-entries on shorts.
- **Evidence:** EV-R-20250109-022-a, EV-R-20241115-006-a, EV-R-20250716-024-a, EV-R-20251010-040-a
- **Counterexamples / exceptions:** repeated entries against a strengthening move, which appear as self-declared mistakes (KR-0089).
- **Support timing:** decision-time accounts 4, after the fact 0, posted live 0, on 4 dates · **Period:** 2024-11-14 to 2025-10-09
- **Detail:** KR-0321 ([Entry_Logic.md](Entry_Logic.md)); KR-0500, KR-0501 ([Trade_Management.md](Trade_Management.md)); KR-0614, KR-0615 ([Risk_Management.md](Risk_Management.md))
- **Later evidence:** held and extended, seen on three or more dates. In a flush he planned starter lots, a second lot lower with no new trigger, then adds only on the turn, the largest last. Add-backs are also made on pullbacks. EV-R-20260312-021-a, EV-R-20260113-038-a, EV-R-20260310-018-a, EV-R-20260325-025-a · **Later rules:** KR-1326 ([Later_Evidence.md](Later_Evidence.md))

### S7 · Manage to exit, with risk

### KR-0070 · One running EV check decides hold, add, reduce or exit
- **Statement:** In the trade he keeps asking whether it is still worth holding at this price and this time. The reaction at the next level, speed, tape, the index, new volume and the stock's refusal to move all feed the answer: "when time go , and the stock still sitting there ... the EV go down a lot !". He explained with CODX, which he had not traded at the open, that a short was still worth holding at 0.70 to 0.65 and no longer at 0.55. He also leaves a trade to free attention for a better one ("I cut so fast clf to make me free to trade MQ").
- **Type:** discretionary judgement
- **Strength:** discretionary
- **Classification:** EXPLICIT · **Confidence:** HIGH — the check is stated on many dates and reported as acted on (2024-11-05, 2025-01-15).
- **Applies when:** any open position; **Does not apply / limits:** in review he grades entry and management separately (KR-0085), so the two stay apart in evaluation even though they are one loop in execution.
- **Evidence:** EV-R-20241212-034-a, EV-R-20251029-035-a, EV-R-20250116-045-a, EV-R-20241106-034-a
- **Counterexamples / exceptions:** closing a working position only because it stalled is on his own list of mistakes (CON-162).
- **Support timing:** decision-time accounts 2, after the fact 2, posted live 0, on 4 dates · **Period:** 2024-11-05 to 2025-10-28
- **Detail:** KR-0511 ([Trade_Management.md](Trade_Management.md)); KR-0905 ([Decision_Hierarchy.md](Decision_Hierarchy.md)); KR-0411 ([Exit_Logic.md](Exit_Logic.md))
- **Later evidence:** held and extended, seen on three or more dates. Fix the potential reward before entry and manage against it. EV falls near the target when the trailing stop is far; far from target it justifies holding. EV-S-20251220-008-a, EV-S-20251220-009-a, EV-S-20260319-062-a, EV-R-20260113-043-a · **Later rules:** KR-1328 ([Later_Evidence.md](Later_Evidence.md))

### KR-0071 · Invalidation exits are taken at once
- **Statement:** A trade is closed as soon as price, time or evidence invalidates it: a broken stop, a trade that should go right away and does not ("for every breakdown, if no momentum I just cut it so fast", said of ROKU, a "tough stock" with a large spread), a level that keeps re-offering against him. He says cutting fast leaves a "Breakeven, small lose, small win, or big win"; the per-share series he adds is made up as an example ("this is just random"), not a record of results. Exits go at market, so in fast, wide or laggy names the realised loss can far exceed the plan ("I can only exit 2.54 for 14000 share").
- **Type:** practice (invalidation)
- **Strength:** mandatory for a broken stop; discretionary for a stall
- **Classification:** EXPLICIT · **Confidence:** HIGH — explicit on many dates, with stop-outs reported in reviews (2024-11-14, 2024-11-19).
- **Applies when:** every position; **Does not apply / limits:** no averaging-down rule exists, and adding against the move appears only as a planned small scale-in or as an admitted mistake (KR-0063).
- **Evidence:** EV-R-20241115-004-a, EV-R-20241120-015-a, EV-R-20241101-021-a, EV-R-20241101-028-a, EV-R-20250117-030-a
- **Counterexamples / exceptions:** first-minute losses well above the planned stop when size exceeded liquidity (KR-0023, KR-0089); EV-R-20250718-024-a (NAK, 2025-07-17: bought at 1.45 and sat hoping for a rebound); CON-162; CON-042.
- **Support timing:** decision-time accounts 2, after the fact 3, posted live 0, on 4 dates · **Period:** 2024-10-31 to 2025-01-16
- **Detail:** KR-0410, KR-0412 ([Exit_Logic.md](Exit_Logic.md)); KR-0613, KR-0618, KR-0619 ([Risk_Management.md](Risk_Management.md)); KR-0508 ([Trade_Management.md](Trade_Management.md))
- **Later evidence:** held and extended, seen on three or more dates. In a capitulation, small starter lots carried no price stop until a 2x volume bar printed, sized to sit through further fall. A one or two tick pullback is not invalidation. EV-S-20260131-028-a, EV-R-20260113-042-a, EV-S-20260211-003-a, EV-R-20260325-031-a · **Later rules:** KR-1328 ([Later_Evidence.md](Later_Evidence.md)), KR-1329 ([Later_Evidence.md](Later_Evidence.md))

### KR-0072 · Default exit: bank the speed, split the position, trail the bar
- **Statement:** His most frequent exit is into speed: he banks a sudden spike or flush, and leaves when fast turns slow ("when it go up fast and slow i take all"). Partial exits take the first portion at the first target and leave the rest on the prior 2-minute (sometimes 1-minute) bar or the next level. He also trims on an early pullback ("I long 800 share breakout 115 Cut 400 when it pullback to 115.09 Hold 400 until 2min bar low break"). Break-even stops are rare, and reducing is endorsed when the trade stalls or the size is too heavy, not on every favourable leg (CON-163).
- **Type:** practice (behavioural default)
- **Strength:** preference
- **Classification:** OBSERVED · **Confidence:** HIGH — five decision-time trade accounts from 2024-09-25 to 2025-10-08.
- **Applies when:** winning positions; **Does not apply / limits:** whether to bank or hold is unresolved (KR-0073).
- **Evidence:** EV-R-20250123-009-a, EV-R-20240926-014-a, EV-R-20241119-018-a, EV-R-20251009-009-a, EV-R-20241112-011-a
- **Counterexamples / exceptions:** EV-R-20241112-011-a is the one break-even stop in his own trades; KR-0073.
- **Support timing:** decision-time accounts 5, after the fact 0, posted live 0, on 5 dates · **Period:** 2024-09-25 to 2025-10-08
- **Detail:** KR-0405, KR-0407, KR-0408 ([Exit_Logic.md](Exit_Logic.md)); KR-0611, KR-0616 ([Risk_Management.md](Risk_Management.md)); KR-0503, KR-0502 ([Trade_Management.md](Trade_Management.md))
- **Later evidence:** held and extended, seen on three or more dates. Partials also go at 10 EMA, 20 EMA and VWAP, and size can be added back. Choose between momentum exit, 1-minute and 2-minute bar by the reward still left. EV-R-20260130-011-a, EV-R-20260424-011-a, EV-S-20260131-028-c, EV-R-20260113-037-a · **Later rules:** KR-1330 ([Later_Evidence.md](Later_Evidence.md))

### KR-0073 · Holding winners versus banking the first spike is unresolved
- **Statement:** He teaches holding winners, for example on one unusual held bid: "If win , don’t sell early ... If lose , 30 bid 穿， cut immediately" (if the 30 bid breaks, cut immediately). He names reasons to stay in: sustained volume, a fast move that does not retrace, an unusual hold bid, room on the daily, the index still moving his way, 2-minute bars holding, and the bar rather than the tape deciding a trend exit. The documented behaviour stays on the quick-exit side through 2025-11, and "can't hold" is the weakness he names most often (32 of the 86 taken trades with a recorded mistake).
- **Type:** discretionary judgement (contradicted)
- **Strength:** discretionary
- **Classification:** CONTRADICTED · **Confidence:** HIGH — the tension is documented in his own words on many dates, during sessions as well as in reviews.
- **Applies when:** every winning trade; **Does not apply / limits:** his stated reconciliations are split exits, the setup grade and the daily room, and the one stated exception (a blow-off far from the bar-low stop) does not cover most of the exits he regrets.
- **Evidence:** EV-S-20250821-001-a, EV-R-20241002-003-a, EV-R-20250208-021-a, EV-R-20250715-006-a
- **Counterexamples / exceptions:** CON-160, CON-161, CON-205, CON-250 (OPEN); CC-005 (SMR, a held break against a random exit on consecutive days).
- **Support timing:** decision-time accounts 3, after the fact 1, posted live 1, on 4 dates · **Period:** 2024-10-01 to 2025-08-21
- **Detail:** KR-0416, KR-0406, KR-0409 ([Exit_Logic.md](Exit_Logic.md)); KR-0806 ([Psychology.md](Psychology.md)); KR-0628 ([Risk_Management.md](Risk_Management.md))
- **Later evidence:** held and extended, seen on three or more dates. A further reconciliation: set the potential reward before entry, then keep the bar stop while far from it and tighten near it. He calls a 1-minute stop too tight on big movers. EV-R-20260227-012-a, EV-R-20260313-005-a, EV-R-20260410-006-a, EV-R-20260214-008-a · **Later rules:** KR-1328 ([Later_Evidence.md](Later_Evidence.md))

### KR-0074 · Re-enter only on a fresh trigger, and stop when breaks keep failing
- **Statement:** After an exit or a miss, a new entry needs a new trigger in the same thesis: a new base, range, flat top, first lower high or x2 volume bar. After a miss he sometimes still enters late, at smaller size (ATYR 1.14 after 1.12, BYND 1.87 after 1.85), and re-entries are often smaller ("第二次突破0.6200 買少一半", on the second break of 0.6200 I bought half as much). Repetition stops when breaks keep failing or the move is old: "今日既問題係day 3 再gap down ... 其實好唔應該再short" (today's problem was Day 3 gapping down again ... I really should not have shorted again).
- **Type:** practice; warning against stale repeats
- **Strength:** preference
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — re-entries on fresh triggers are reported on several dates (2025-07-07, 2025-07-09, 2025-08-13).
- **Applies when:** the thesis survives an exit or a miss; **Does not apply / limits:** short-side constraints limit re-entries on shorts.
- **Evidence:** EV-R-20250710-023-a, EV-R-20250708-016-a, EV-R-20250814-034-a, EV-R-20241024-021-a, EV-R-20250925-039-a
- **Counterexamples / exceptions:** EV-R-20250329-022-a (WOLF: "i did short every breakdown, but almost every breakdown with some kind of failness", a loop that ran on); EV-R-20250917-016-a (ATYR) and EV-R-20250930-016-a (BYND), late entries after a miss; CON-164.
- **Support timing:** decision-time accounts 3, after the fact 2, posted live 1, on 5 dates · **Period:** 2024-10-23 to 2025-09-25
- **Detail:** KR-0322 ([Entry_Logic.md](Entry_Logic.md)); KR-0504, KR-0505 ([Trade_Management.md](Trade_Management.md)); KR-0720 ([No_Trade_Conditions.md](No_Trade_Conditions.md))
- **Later evidence:** held, seen on three or more dates. EV-R-20260130-011-a, EV-R-20251223-003-a, EV-R-20260113-038-a, EV-R-20251217-029-a

### KR-0075 · Flip only when a level answers
- **Statement:** He flips when a level decisively holds or rejects against the position. On QBTS (2024-12-12) a short under the 4.20 hold ask became a long when the bar would "fight the hold ask again ... only pullback to 4.16 , 4.17 and hold"; on UPS, "去到上一日support 反手" (at the prior day's support, flip). A failed signal on its own removes or shrinks the trade but does not create the opposite one: "但佢唔會令到我想立即去long 呢隻股票, 除非佢係capi" (but it does not make me want to go long this stock at once, unless it is a capitulation).
- **Type:** practice
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — three flips described from decision time (2024-09-06, 2024-12-12, 2025-01-31) and an explicit statement of the limit.
- **Applies when:** price at a level against the position; **Does not apply / limits:** some flips are written into the plan in advance.
- **Evidence:** EV-R-20241213-021-a, EV-R-20250201-003-a, EV-R-20240909-001-a, EV-R-20240926-008-a
- **Counterexamples / exceptions:** none recorded of a flip without a level or a capitulation.
- **Support timing:** decision-time accounts 3, after the fact 1, posted live 0, on 4 dates · **Period:** 2024-09-06 to 2025-01-31
- **Detail:** KR-0506 ([Trade_Management.md](Trade_Management.md)); KR-1002 ([Discretionary_Reasoning.md](Discretionary_Reasoning.md)); KR-0308 ([Entry_Logic.md](Entry_Logic.md))
- **Later evidence:** held, seen on one date. EV-R-20260321-016-a, EV-R-20260311-009-a, EV-R-20260310-020-a

### KR-0076 · Halts and news change the exit
- **Statement:** His three halt cases differ. He left RCKT before a halt ("rckt trying to halt at 2.70 , so that i out all"); he held half of NFE into one with a plan for the reopen ("if go up immediately, then hold, and stop at halt open price / if go down immediately, then cut it"); and he held PTIX through one and sold after the reopen. Strong news justifies holding on a day-low stop ("also the hold should usd the day low ... because this is strong news"). Good-news risk caps shorts after extreme gap-downs (KR-0029), and an offering price can act as a magnet target.
- **Type:** context-dependent
- **Strength:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — halts are documented in 2025-05 only, and the news items are few.
- **Applies when:** halts, strong news, offerings; **Does not apply / limits:** no rule covers news that arrives mid-trade beyond giving up when the market reads the news against him.
- **Evidence:** EV-R-20250516-024-a, EV-R-20250528-004-a, EV-R-20250516-021-a, EV-R-20241210-022-a
- **Counterexamples / exceptions:** EV-R-20250520-014-a (PTIX, long at 8.9, held through the 10.00 halt and sold at 10.20 after the reopen).
- **Support timing:** decision-time accounts 2, after the fact 2, posted live 0, on 3 dates · **Period:** 2024-12-09 to 2025-05-27
- **Detail:** KR-0413, KR-0414, KR-0404 ([Exit_Logic.md](Exit_Logic.md))
- **Later evidence:** held and extended, seen on three or more dates. Hold at most a third into a halt, only with an average well below the halt price. Three halts down normally bounce. Offering-news dips bounce easily, so no short-only bias there. EV-R-20251203-011-b, EV-R-20251203-006-a, EV-R-20251224-010-a, EV-R-20260130-019-a · **Later rules:** KR-1324 ([Later_Evidence.md](Later_Evidence.md))

### KR-0077 · Intraday by default; overnight holds are the newest and thinnest change
- **Statement:** Positions are intraday by default, and no close-of-day rule is documented. Swing was "呢個係學緊既方向" (a direction I am learning) in 2024-12 and "i don't know how I can play swing trading" in 2025-08. Only in the last two weeks of 2025-11 does he hold overnight as one more playbook ("my swing trading style also very short timeframe ... but at least I over night them"; "swing provide better EV"), conditional on an early profit and a day-low stop.
- **Type:** context-dependent (evolving)
- **Strength:** context-dependent
- **Classification:** CONTEXT_DEPENDENT · **Confidence:** MEDIUM — explicit on four dates, but the practice rests on about two weeks at the end of the training period.
- **Applies when:** high-beta names that work at once, from 2025-11; **Does not apply / limits:** too thin to model as a stage branch; whether it persists can be tested on the holdout.
- **Evidence:** EV-R-20241205-011-a, EV-R-20250805-013-a, EV-R-20251122-002-a, EV-R-20251125-009-a
- **Counterexamples / exceptions:** CON-082 (OPEN).
- **Support timing:** decision-time accounts 0, after the fact 4, posted live 0, on 4 dates · **Period:** 2024-12-04 to 2025-11-24
- **Detail:** KR-0509, KR-0510 ([Trade_Management.md](Trade_Management.md)); KR-1123 ([Strategy_Evolution.md](Strategy_Evolution.md)); KR-0630 ([Risk_Management.md](Risk_Management.md))
- **Later evidence:** held and extended, seen on three or more dates. Swing was a fallback while day trading did not pay; set aside by March, to return after a big market fall with a new theme. Swings exit on the daily chart. EV-R-20251204-030-a, EV-R-20251205-062-a, EV-R-20251204-060-a, EV-S-20260320-027-a · **Later rules:** KR-1333 ([Later_Evidence.md](Later_Evidence.md))

### S8 · Review and adaptation

### KR-0085 · Review every session in writing, with separate grades for idea and management
- **Statement:** Most sessions get a written review that includes missed trades ("this missed trade will become my database"). Ideas and management are graded apart ("idea A+. trade management C"), and losing days get a deeper review, sometimes on video or as a replay.
- **Type:** practice
- **Strength:** preference
- **Classification:** OBSERVED · **Confidence:** HIGH — the review channel itself is the observed practice across the training period; the cited statements run from 2024-09-06 to 2025-02-25.
- **Applies when:** after every session; **Does not apply / limits:** the reviews are also the main evidence base of this reconstruction, so their emphasis shapes it.
- **Evidence:** EV-R-20250226-029-a, EV-R-20240909-014-a, EV-R-20240914-001-a, EV-R-20241018-002-a
- **Counterexamples / exceptions:** none recorded in the detailed principles.
- **Support timing:** decision-time accounts 0, after the fact 4, posted live 0, on 4 dates · **Period:** 2024-09-06 to 2025-02-25
- **Detail:** KR-0822 ([Psychology.md](Psychology.md)); KR-0512 ([Trade_Management.md](Trade_Management.md)); KR-1004 ([Discretionary_Reasoning.md](Discretionary_Reasoning.md))
- **Later evidence:** held and extended, seen on three or more dates. Reviews lapsed around April 2026: he says he was too lazy about journalling and trading. In June he says he is inclined to drop the weekend review. EV-R-20260109-002-a, EV-R-20251216-003-a, EV-R-20260410-010-a, EV-R-20260421-012-a

### KR-0086 · Judge the process, not the P&L
- **Statement:** "this pre market I just told myself : I don't need to make money ... follow plan= successful day". A result is split into skill and luck ("I think I win just because of luck ... may be 5050") and judged against what the market allowed. Win rate is de-emphasised in favour of holding winners and reward against risk ("win rate 我不嬲都好少理同check", I have never paid much attention to the win rate or checked it).
- **Type:** practice (evaluation stance)
- **Strength:** preference
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on separate dates from 2024-08-26 to 2025-11-24, including a pre-open note he reported afterwards (2025-03-06).
- **Applies when:** evaluating a decision or a day; **Does not apply / limits:** he qualifies it: it holds only for losses within a share of the account, and it assumes a real edge.
- **Evidence:** EV-R-20250307-004-a, EV-R-20241018-014-a, EV-R-20240827-011-a, EV-R-20251125-018-a, EV-S-20250927-008-a
- **Counterexamples / exceptions:** CON-022 (choosing setups by which ones currently make money; EXPLAINED as a regime-level, not trade-level, use of outcomes).
- **Support timing:** decision-time accounts 1, after the fact 4, posted live 0, on 5 dates · **Period:** 2024-08-26 to 2025-11-24
- **Detail:** KR-0812, KR-0825, KR-0826 ([Psychology.md](Psychology.md))
- **Later evidence:** held, seen on two dates. EV-S-20251220-006-a, EV-S-20251220-003-a, EV-S-20260613-025-a

### KR-0087 · A pass names its missing condition; misses are graded by cause
- **Statement:** A pass states what was missing and stands after the stock moves: PSKY had no climax ("price 沒有super big green and green ... so I didn't short any capitulation"), and the trade he took later was "this time is short the breakdown". Misses are accepted when his rule said wait, the trade needed a chase or it was outside the playbook. They are criticised when he was absent, slow or lazy ("but why I missed , because im lazy"); not being at the screen is the most common stated cause.
- **Type:** practice (decision-quality review)
- **Strength:** preference
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — explicit on several dates, but only 7 rejected-trade records exist, and 45 of 95 missed-trade records give no cause.
- **Applies when:** reviewing passes and misses; **Does not apply / limits:** passes are under-recorded compared with taken trades.
- **Evidence:** EV-R-20250814-016-a, EV-R-20250814-029-a, EV-R-20240926-020-a, EV-R-20250131-038-a, EV-R-20250611-010-a
- **Counterexamples / exceptions:** none recorded of a pass he regraded because of the outcome.
- **Support timing:** decision-time accounts 2, after the fact 3, posted live 0, on 4 dates · **Period:** 2024-09-25 to 2025-08-13
- **Detail:** KR-0717, KR-0719 ([No_Trade_Conditions.md](No_Trade_Conditions.md)); KR-0805, KR-0819 ([Psychology.md](Psychology.md))
- **Later evidence:** held and extended, seen on three or more dates. Misses also come from no shares to borrow, a platform update, and attention on another name. He calls leaving DCH for another stock a big mistake. EV-R-20260311-006-a, EV-R-20260319-006-a, EV-R-20251209-003-a, EV-R-20260130-015-a · **Later rules:** KR-1332 ([Later_Evidence.md](Later_Evidence.md))

### KR-0088 · The review changes the next session
- **Statement:** "比起review 咩trade 賺錢, 我覺得更有效的是留意現在什麼setup 最易賺錢" (rather than reviewing which trades made money, it is more effective to watch which setup currently makes money most easily) sets the playbook. Misses change the scanners and the watch scope: the 10:30 strong-stock scan, and a wider watch than Day 1 and Day 2 after PONY. Fixes are designed habits and deliberate practice rather than reminders ("please make the habit after entry , check the Vol !!!!!"), and he studies other traders' named methods, tests them and credits them.
- **Type:** practice
- **Strength:** preference
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — the feedback is stated on several dates from 2025-02 to 2025-09, all in reviews; some remedies had not taken hold by 2025-11.
- **Applies when:** after each session and each run of sessions; **Does not apply / limits:** which stage a given change feeds is the researcher's mapping.
- **Evidence:** EV-R-20250305-006-a, EV-R-20250214-012-a, EV-R-20250507-024-a, EV-R-20250715-009-a, EV-S-20250927-012-a
- **Counterexamples / exceptions:** remedies for early exits that did not visibly take hold (KR-0073).
- **Support timing:** decision-time accounts 0, after the fact 5, posted live 0, on 5 dates · **Period:** 2025-02-13 to 2025-09-27
- **Detail:** KR-0907 ([Decision_Hierarchy.md](Decision_Hierarchy.md)); KR-1117, KR-1105 ([Strategy_Evolution.md](Strategy_Evolution.md)); KR-0238 ([Stock_Selection.md](Stock_Selection.md)); KR-0823 ([Psychology.md](Psychology.md)); KR-0514 ([Trade_Management.md](Trade_Management.md))
- **Later evidence:** held, seen on three or more dates. EV-R-20251204-035-a, EV-R-20251205-068-a, EV-S-20260319-066-a, EV-R-20251205-062-a

### KR-0089 · Check against the named recurring errors
- **Statement:** The errors he names most often about himself are:
  - not holding winners;
  - overtrading, tied to stocks outside the playbook, non-easy names, tape without a chart, and boring or laggy days ("1 Not focus on easy stock , 2 Over trading");
  - chasing over-extended moves;
  - size too large for the stock's liquidity ("I lost big in BMBL, slippage ... but this just only because i take too much size");
  - a stubborn direction bias ("don't be too stubborn ... bull and bear can earn ... pig lose");
  - in the other direction, under-sizing or cutting A+ trades.
- **Type:** practice (self-diagnosis used as a check)
- **Strength:** preference
- **Classification:** EXPLICIT · **Confidence:** HIGH — each error is named on several separate dates, in posts made after the session.
- **Applies when:** premarket self-checks and reviews; **Does not apply / limits:** the remedies he names had not all taken hold by the end of the period.
- **Evidence:** EV-R-20241010-001-e, EV-R-20250220-008-a, EV-R-20250208-028-a, EV-R-20251016-033-a, EV-R-20250212-004-a
- **Counterexamples / exceptions:** none needed; KR-0073 holds the unresolved tension behind the first error.
- **Support timing:** decision-time accounts 1, after the fact 4, posted live 0, on 5 dates · **Period:** 2024-10-09 to 2025-10-15
- **Detail:** KR-0806, KR-0800, KR-0804, KR-0816 ([Psychology.md](Psychology.md)); KR-0626, KR-0627, KR-0628 ([Risk_Management.md](Risk_Management.md)); KR-0513 ([Trade_Management.md](Trade_Management.md))
- **Later evidence:** held and extended, seen on three or more dates. Named errors also include a stop too tight for the reward (TTD, HUMA) and dropping a working name after one leg (DCH). EV-R-20260107-013-a, EV-R-20260313-005-a, EV-R-20260325-036-a, EV-R-20260227-009-a

## Setup map

Facts from [Setup_Encyclopedia.md](Setup_Encyclopedia.md) and the setup entries. Every setup is also governed by KR-0036 (a level), KR-0046 (structure first), KR-0055 (the trigger) and KR-0057 (the stop); the last column names the master rules specific to each setup.

| Family | Setup | Direction | Core trigger, in a few words | Governing master rules |
|---|---|---|---|---|
| Reversal | [SET-CAPITULATION](Setups/SET-CAPITULATION.md) | either | accelerating bars, price and volume about x2 (relative volume in crowded names), far from the 10/20 EMA and VWAP; trade the turn | KR-0047, KR-0038 |
| Reversal | [SET-CAPITULATION-SHORT](Setups/SET-CAPITULATION-SHORT.md) | short | short the top when tape shows a seller, or the first 1-minute bar-low break | KR-0047, KR-0049 |
| Reversal | [SET-CAPITULATION-LONG](Setups/SET-CAPITULATION-LONG.md) | long | buy the turn after a volume climax, ideally into daily support: a holding bid, or a failed 2-minute prior-bar-low break | KR-0047, KR-0038, KR-0016 |
| Reversal | [SET-DAILY-OVEREXTENDED-TURN](Setups/SET-DAILY-OVEREXTENDED-TURN.md) | either | after the prior daily bar low breaks ("back side"), trade the day with the turn: failed drive, lower high, breakdowns | KR-0026, KR-0027 |
| Reversal | [SET-ANTI](Setups/SET-ANTI.md) | either | the first low-volume lower high after a capitulation and a big pullback | KR-0049 |
| Reversal | [SET-BOUNCE-SHORT](Setups/SET-BOUNCE-SHORT.md) | short | a bounce stalling at resistance in a stock that has turned; enter at the lower high or its breakdown, stop at the high | KR-0049, KR-0026 |
| Reversal | [SET-REVERSAL-PATTERN](Setups/SET-REVERSAL-PATTERN.md) | either | repeated failure at one level: double top or bottom, head and shoulders, 123 low | KR-0036 |
| Continuation break | [SET-BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md) | either | small bars stalled against a level that cannot bounce or pull back, then the break | KR-0046, KR-0024 |
| Continuation break | [SET-BOUNCY-BALL-SHORT](Setups/SET-BOUNCY-BALL-SHORT.md) | short | weak bounce or flat base above support, then the support break; gap-downs and daily over-extended names only | KR-0024, KR-0019 |
| Continuation break | [SET-BOUNCY-BALL-LONG](Setups/SET-BOUNCY-BALL-LONG.md) | long | tight hold under the high, often a held ask, then the breakout with volume | KR-0061, KR-0025 |
| Continuation break | [SET-BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md) | short | break of a watched support in a weak stock with "huge potential" | KR-0028, KR-0026, KR-0074 |
| Continuation break | [SET-DAY-LOW-BREAKDOWN](Setups/SET-DAY-LOW-BREAKDOWN.md) | short | first break of the day low after a failed bounce; repeated breaks only in back-side stocks | KR-0074, KR-0026 |
| Continuation break | [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md) | long | break of resistance with volume and a lifting tape, stop under the breakout bar | KR-0028, KR-0061, KR-0063 |
| Continuation break | [SET-RANGE-AT-TOP-BREAKOUT](Setups/SET-RANGE-AT-TOP-BREAKOUT.md) | long | tight base at the high after a strong move, broken with volume; found by the 10:30 scan | KR-0042, KR-0061 |
| Multi day | [SET-MULTIDAY-BREAKOUT](Setups/SET-MULTIDAY-BREAKOUT.md) | either | daily break after a strong Day 1 and a quiet Day 2; intraday entry timed to the daily level | KR-0027, KR-0071 |
| Multi day | [SET-SECOND-DAY-PLAY](Setups/SET-SECOND-DAY-PLAY.md) | either | Day-1 levels map Day 2; break of the Day-1 low or high | KR-0027, KR-0035 |
| Continuation pullback | [SET-PULLBACK-LONG](Setups/SET-PULLBACK-LONG.md) | long | fast pullback into support in an uptrend that holds or reclaims a false break; never in a back-side stock | KR-0024, KR-0063 |
| Continuation pullback | [SET-SUPPORT-LONG](Setups/SET-SUPPORT-LONG.md) | long | a known support holds: rejection, failed-breakdown reclaim, gap into daily support | KR-0025, KR-0075 |
| Opening | [SET-OPENING-DRIVE](Setups/SET-OPENING-DRIVE.md) | either | break of a premarket level at the open when the daily and premarket agree | KR-0037, KR-0062 |
| Opening | [SET-OPENING-DRIVE-FAILED](Setups/SET-OPENING-DRIVE-FAILED.md) | either | an opening drive that stalls at a level, faded on the 1- or 2-minute prior-bar break | KR-0040, KR-0026 |
| Opening | [SET-OPENING-RANGE-BREAK](Setups/SET-OPENING-RANGE-BREAK.md) | either | break of the range built in the first minutes | KR-0040, KR-0024 |
| Range | [SET-RANGE-SCALP](Setups/SET-RANGE-SCALP.md) | either | buy the bottom and sell or short the top of a post-move range, small size, low grade | KR-0005, KR-0036 |

<!-- later-evidence:start map -->
**Added after the freeze:** [SET-TRAPPED-GAP](Setups/SET-TRAPPED-GAP.md) (opening, short, confidence LOW). A strong day draws in buyers, and the next day the stock opens just under the price where they probably have their stops; he shorts at the open. Governing rules: KR-1320 ([Later_Evidence.md](Later_Evidence.md)) and KR-0037.
<!-- later-evidence:end map -->

## Stable versus changed

Dates are US trading dates. The enduring core is daily context first, an easy, in-play and tradable stock, a trigger at a structural level and a stop at the trigger structure (KR-1100 to KR-1105 in [Strategy_Evolution.md](Strategy_Evolution.md)). ‘Enduring’ means stated or applied in at least three separate months; the split is the researcher's classification.

| Item | Status | Dated evidence of stability or change | Detail |
|---|---|---|---|
| Daily first, right stock, adapt, stop at the trigger structure | Stable | stated or applied from 2024-09 to 2025-11 | KR-1100 to KR-1104 |
| Long/short balance | Changed with the regime and access | short-heavy 2024-09 to 2024-11; deliberate push to longs from 2024-10-28; long-heavy from 2025-06; SSR and broker tilt from 2025-08; "later will change" (2025-07-09) | KR-1106, KR-1107; KR-0016 |
| Daily over-extended names | Added, then refined | "outside my playbook" (2024-09-13); back-side definition adopted 2024-12-31 to 2025-01-06; front side still beyond him (2025-09-25, 2025-10-07) | KR-1108, CON-080; KR-0026 |
| Capitulation direction | Changed with the regime | mostly short-the-top in 2024, mostly long-the-bottom in 2025; "唔識short 個頂" (I can't short the top, 2025-10-20) | KR-1109, CON-085; KR-0049 |
| Volume x2 as the capitulation trigger | Added, hardened, then qualified | explicit from 2025-07-14; over-extension is not capitulation (2025-10); relative volume for crowded names (2025-10-14) | KR-1110, KR-1111; KR-0047 |
| Lower-high turn (ANTI) | Added, then narrowed | named 2025-01-21 (the lower-high idea appears from 2024-09-30); restricted to daily over-extended names 2025-10-07 | KR-1112; KR-0049 |
| Bouncy-ball short | Conditions tightened | after failures and a strong market, 2024-10 to 2025-09 (CON-100 for 2025-02) | KR-1113 |
| Range-at-top and the 10:30 scan | Added | named 2025-02-13; live use 2025-06-04 | KR-1115; KR-0042 |
| Tiered size with an EV check | Added | 2025-02-11 | KR-0601; KR-0060 |
| Daily loss budget | Added, then tightened | "max stop" row from 2025-04-29; drawdown stop 2025-11-12; about 200 USD cap 2025-11-24 | KR-0617, KR-1124; KR-0010 |
| Daily and multi-day setups | Added | 2025-05-06; the Day 1, Day 2, Day 3 view restated 2025-09-25 | KR-1116; KR-0027 |
| News handling | Became standing practice | standing check from 2025-06; numbered gap cases (2025-10) and the lesson, after a ZONE short, to check the news before shorting a 50%+ gap-down (2025-11) | KR-0211, KR-1114, KR-1122; KR-0028, KR-0029 |
| Trading window | Thin, possibly loosening | 10:30 limit restated 2025-06-04 and 2025-07-11, with trading to 1:30 in company | KR-1119, CON-083; KR-0042 |
| Overnight holds | Newest, thin | 2025-11-21 and 2025-11-24 | KR-1123, CON-082; KR-0077 |
| Setup labels | None abandoned | "capi short" last used 2024-12-26 and "easy play" 2025-01-30, while the ideas continue under other words | KR-1120 |

The latest documented view (2025-09 to 2025-11) is the newest training-period state, not a final one: long-leaning ("now is the capi era"), capitulation longs on x2 volume (relative volume in crowded names) with EMA and VWAP targets, back-side bounce shorts on daily over-extended names, numbered gap cases, a small fixed loss cap and overnight holds as a new playbook (KR-1121 to KR-1126).

<!-- later-evidence:start stable -->
### Since December 2025

From [Strategy_Evolution.md](Strategy_Evolution.md), section ‘Later evidence’. His last review post is dated 24 April 2026; May and June hold only answers to students. ‘Not seen’ does not mean given up.

| Item | By June 2026 | Detail |
|---|---|---|
| Daily first, easy and in-play stock, adapt, wait for a sign of the turn | Held | KR-1100 to KR-1103 |
| Stop at the trigger structure | Held; the width now has a reason, the reward still open | KR-1104, KR-1327 |
| Daily over-extended names | Firmer: the back side starts when the daily bar breaks the prior daily bar low | KR-1108, KR-1338 |
| Capitulation on doubled volume, mostly long | Held; small first lots may go in earlier | KR-1109, KR-1110, KR-1326 |
| Bouncy-ball short | Loosened: neither gap down nor stretched daily run is required | KR-1113, CON-405 |
| News | Refined: type and price of an offering, and who is trapped by the gap | KR-1114, KR-1320, KR-1322 |
| Trading window | No fixed end is stated any more | KR-1119, CON-040 |
| Swing and overnight holds | Used in early December 2025, put aside by March 2026, with a condition for the return | KR-1123, KR-1333, CON-082 |
| Relative volume in crowded names, 10:30 scan, stage model, "capi era" | Not seen | KR-1111, KR-1115, KR-1117, KR-1125 |
<!-- later-evidence:end stable -->

## Open questions and live contradictions

The first five are the high-impact questions of [Exceptions_and_Contradictions.md](Exceptions_and_Contradictions.md). ‘Testable on the holdout’ means that sessions after the framework freeze could settle the question if Oliver describes the decisions concerned. The table keeps the questions as they stood at the freeze; the answers follow below it.

| # | Question | Master rules | Register entries | What would settle it | Testable on the holdout |
|---|---|---|---|---|---|
| 1 | When does he bank a spike, and when does he hold on the bar stop? | KR-0072, KR-0073 | CON-160, CON-250, CON-205, CON-044 | For each exit, the distance to the bar-low stop, whether volume held up, the daily room and his own label; then test whether the blow-off condition separates praised holds from regretted exits. | yes |
| 2 | When is an entry before the trigger acceptable? | KR-0055, KR-0056 | CON-141, CON-208, CON-239 | For each early entry, the invalidation distance, the tape at the level and the index state, compared with entries that waited. | yes |
| 3 | 1-minute or 2-minute bar for the trigger and the stop? | KR-0057, KR-0058 | CON-041, CON-084, CON-142 | The timeframe he names, tagged with stock speed (low float or large cap), setup and side. | yes |
| 4 | Day 1 or Day 2 after a daily turn? | KR-0026, KR-0027 | CON-005, CON-081, CON-102, CON-212, CON-284 | Daily-turn trades classified by day count and trigger (a fresh failure at the top, or a chase), with results. | yes |
| 5 | Which x2 volume bar is the capitulation, and what marks the right side of the V? | KR-0047 | CON-203, CON-285 | Bar-by-bar volume multiples and the entry bar on capitulation longs, read from the charts. | yes, where charts are posted |
| 6 | Which news gaps are tradable for a capitulation or an opening drive? | KR-0028, KR-0029 | CON-120, CON-127, CON-204, CON-273 | News type, gap size and daily support for each news-gap trade. | yes |
| 7 | Where does "Short every possible setup" end? | KR-0026, KR-0074 | CON-286, CON-164, CON-087 | Day count and extension at each repeated short, and any stopping point he states. | yes |
| 8 | Is the daily loss cap kept? | KR-0010, KR-0012 | CON-042 | The cap grade on each losing day and whether he stopped at it. | yes |
| 9 | On poor days, is "smaller" about risk or share count? | KR-0011, KR-0018, KR-0060 | CON-062, CON-043, CON-301 | Size statements on dull days, with stock price and stop distance. | yes |
| 10 | When to stop: the clock, the opportunity or fatigue? | KR-0012, KR-0042 | CON-040, CON-083, CON-254, CON-302 | Stated stop times and their reasons. | yes |
| 11 | Is index momentum alone an accepted trigger? | KR-0041, KR-0056 | CON-021 | Index-led entries and the grade he gives them. | yes |
| 12 | Which outranks the other: a regime that vetoes a side, or a stock's one-sided daily ("short every possible setup")? Found while condensing; no conflicting case is documented, so no CON entry. | KR-0019, KR-0026 | none | Sessions in a strong one-way market with a back-side name on the list, and what he traded. | yes |
| 13 | How much of the candidate check precedes a fast alert entry on the discovered route? | KR-0001, KR-0031 | none | Live room remarks timed against the entries they explain. | partly |
| 14 | Do overnight holds persist after 2025-11? | KR-0077 | CON-082, CON-263 | Statements and trades with overnight holds. | yes |
| 15 | When does relative volume replace the x2 rule? He judged x2 relatively in crowded or very large names (BITF: "if you wait vol x2, then you will miss"). | KR-0047, KR-0060 | CON-202 | For each capitulation entry without x2, the name's usual volume, its float and the multiple at the turn. | yes, where charts are posted |
| 16 | What is the four-stage market model of 2025-10-23? | KR-0015 | escalation ESC-TB-R-2025-10-b-03 | A direct reading of the original post and image; this is training material, not a holdout question. | no |

<!-- later-evidence:start questions -->
### What the later months answered

The holdout was opened after the freeze. The statuses come from the review of the 53 contradictions that were open at that time ([Exceptions_and_Contradictions.md](Exceptions_and_Contradictions.md), section ‘Later evidence’).

| # | Answer by June 2026 | Status |
|---|---|---|
| 1 | The reward still open decides: far from the target he keeps the bar stop, near it he takes profit (KR-1328). His own early exits go on. | settled |
| 2 | Two variants are now described: small first lots in a flush (KR-1326) and an entry over a shared pullback high (KR-1340). No rule covers all early entries (CON-141, CON-208). | partly |
| 3 | Both bars are still in use. The width follows the reward, not a fixed time frame (KR-1327; CON-041, CON-084, CON-142). | open |
| 4 | Both days are attacked: a first red day on TPET, day-2 plans elsewhere (CON-005, CON-081, CON-212, CON-284). | open |
| 5 | Doubled volume is needed but not enough; a turn confirms it. A second doubled bar can follow (CON-203, CON-285). | leans |
| 6 | News makes a flush harder, it does not forbid it. For an offering the price in the headline decides (CON-120, CON-127, CON-204; KR-1322, KR-1326). | settled |
| 7 | He shorts each fresh setup and does not chase a leg that has run. Where the day count ends is not stated (CON-286). | leans |
| 8 | No new evidence on the loss cap (CON-042). | open |
| 9 | On a dull list he tells the room to defend. He does not say whether that means fewer shares or less risk (CON-301). | open |
| 10 | No 10:30 limit is stated; he trades while setups last and regrets resting early (CON-040, CON-083, CON-254). He agrees that trading is tiring, without a rule for stopping (CON-302). | leans |
| 11 | The index picks the search, the stock's own break triggers (CON-021, KR-1339). | leans |
| 12 | No case of this conflict was recorded. A very strong open drive does override a daily bias (CON-402). | open |
| 13 | A scanner hit is a candidate, never the entry (KR-1336). How much he checks before a fast entry is still not described. | partly |
| 14 | No. He used swings while day trading did not pay and had put them aside by March 2026 (CON-082, KR-1333). | settled |
| 15 | One case: IBM, a very large company, was bought as stretched enough, with small size and without a climax (CON-401). | open |
| 16 | Read in the original screenshot (IMG-5d1f064ec92f): the market keeps moving through stages 1 to 4, each with its own playbook. In a strong stage 2 he names breakout long and pullback long. Once over-extended: the front-side short, which he says he still cannot do, or the back side after the turn, as bounce short or breakdown short, with the 20 EMA as reward. Stages 1, 3 and 4 are not described. | answered in part |
<!-- later-evidence:end questions -->

### CON-330 · Rule 1, "Find Easy and In play stock", versus grade-C scalps in names that are "not very inplay"
- **Position A:** "1 Find Easy and In play stock to trade" is his first rule, which he broke for two days, with losses (2024-10-09, EV-R-20241010-001-a, EV-R-20241010-001-d); "this big picture and choosing the right stock is the key" (2025-01-28, EV-R-20250130-013-a). [Stock_Selection.md](Stock_Selection.md) types it as a mandatory condition (KR-0200).
- **Position B:** "WRD chart form bouncy ball, but not very inplay , just grade C scalp" (2025-04-28, EV-R-20250429-018-a). C setups traded at very small size still added up to a profit on 2025-03-20, which he put down to luck (EV-R-20250321-031-a). Names that are not in play, or that he dislikes, are downgraded rather than banned (KR-0711).
- **Possible explanation:** grade and size. "In play" sets the grade, and the grade sets size and holding (KR-0005), so a name that is not in play falls to C size rather than off the list. Rule 1 governs where size goes, not whether a small scalp is allowed. Oliver does not state this reconciliation; it follows from his own definition of grades.
- **Status:** EXPLAINED (confidence MEDIUM). Consequence here: KR-0021 is marked preference, not mandatory.

### CON-331 · Five mandatory links versus news and other disqualifiers that also remove a trade
- **Position A:** KR-0909 in [Decision_Hierarchy.md](Decision_Hierarchy.md) and KR-1001 in [Discretionary_Reasoning.md](Discretionary_Reasoning.md) list five gates (a tradable stock, the permitted side, a level, the setup's trigger, the loss budget) and count the kind of news among the preferences and dials.
- **Position B:** news removed technically valid trades. On ZONE the news and gap size overrode an intraday short he still called technically fine (EV-R-20251111-004-a; CC-002), and MCRB was not shorted because of the M&A news (2024-09-06, EV-R-20240909-013-b). [No_Trade_Conditions.md](No_Trade_Conditions.md) types news as a disqualifier (KR-0710), as it does a late entry (KR-0712) and chop (KR-0705); the conflict table in Discretionary_Reasoning.md also lets the news win.
- **Possible explanation:** two kinds of gate. The five links are conditions whose absence removes a trade. Disqualifiers remove it when present, and their force depends on the setup: news helps a breakout long and counts against a capitulation (CON-120). Both remove trades; only the first kind applies to every setup. The difference is between documents and their use of ‘mandatory’, not inside Oliver's method.
- **Status:** EXPLAINED (confidence MEDIUM). This rulebook names both kinds in KR-0002. Their strength differs and is given in each rule, because not every gate is documented as removing the trade every time.

## Cross-reference map

| Stage | Master rules | Detailed documents and KR ranges |
|---|---|---|
| Across the chain | KR-0001 to KR-0006 | [Decision_Hierarchy.md](Decision_Hierarchy.md) KR-0900 to KR-0909; [Discretionary_Reasoning.md](Discretionary_Reasoning.md) KR-1000 to KR-1006; [Exceptions_and_Contradictions.md](Exceptions_and_Contradictions.md) KR-1200, KR-1201 |
| S0 Trader state and loss budget | KR-0010 to KR-0012 | [Risk_Management.md](Risk_Management.md) KR-0617, KR-0620 to KR-0625; [Psychology.md](Psychology.md) KR-0802, KR-0807, KR-0808, KR-0817 to KR-0821; KR-0902; KR-1124 |
| S1 Regime and playbook | KR-0015 to KR-0020 | [Market_Context.md](Market_Context.md) KR-0100 to KR-0109; [No_Trade_Conditions.md](No_Trade_Conditions.md) KR-0700 to KR-0704; [Strategy_Evolution.md](Strategy_Evolution.md) KR-1102, KR-1106, KR-1107, KR-1117, KR-1125; Psychology.md KR-0814, KR-0816 |
| S2 Candidate | KR-0021 to KR-0031 | [Stock_Selection.md](Stock_Selection.md) KR-0200 to KR-0238; Market_Context.md KR-0110 to KR-0119; No_Trade_Conditions.md KR-0706 to KR-0711; Strategy_Evolution.md KR-1100, KR-1101, KR-1108, KR-1116, KR-1122 |
| S3 Session plan | KR-0035 to KR-0038 | Market_Context.md KR-0120, KR-0124, KR-0127; Stock_Selection.md KR-0221 to KR-0223; [Entry_Logic.md](Entry_Logic.md) KR-0311; [Exit_Logic.md](Exit_Logic.md) KR-0400 to KR-0404; No_Trade_Conditions.md KR-0708, KR-0714; Psychology.md KR-0813 |
| S4 Live context | KR-0040 to KR-0042 | Market_Context.md KR-0106 to KR-0108, KR-0121 to KR-0126; Entry_Logic.md KR-0306 to KR-0308, KR-0312 to KR-0314; Stock_Selection.md KR-0226 to KR-0229; No_Trade_Conditions.md KR-0715; Strategy_Evolution.md KR-1115, KR-1119 |
| S5 Setup formation | KR-0045 to KR-0049 | Entry_Logic.md KR-0300, KR-0323, KR-0325; No_Trade_Conditions.md KR-0705, KR-0712, KR-0713, KR-0717, KR-0720; Strategy_Evolution.md KR-1103, KR-1108 to KR-1113; [Setup_Encyclopedia.md](Setup_Encyclopedia.md), [Setup_Taxonomy.md](Setup_Taxonomy.md) |
| S6 Trigger decision | KR-0055 to KR-0063 | Entry_Logic.md KR-0301 to KR-0322; Risk_Management.md KR-0600 to KR-0609, KR-0612, KR-0614, KR-0615; [Trade_Management.md](Trade_Management.md) KR-0500, KR-0501 |
| S7 Manage to exit | KR-0070 to KR-0077 | Exit_Logic.md KR-0400 to KR-0416; Trade_Management.md KR-0502 to KR-0511; Risk_Management.md KR-0610, KR-0611, KR-0613, KR-0616, KR-0618, KR-0619, KR-0630; Strategy_Evolution.md KR-1123 |
| S8 Review and adaptation | KR-0085 to KR-0089 | Psychology.md KR-0800 to KR-0806, KR-0812, KR-0822 to KR-0828; Trade_Management.md KR-0512 to KR-0514; Risk_Management.md KR-0626 to KR-0629; No_Trade_Conditions.md KR-0717 to KR-0719; Stock_Selection.md KR-0238; Strategy_Evolution.md KR-1105, KR-1117 |
| Terms | all | [Trading_Glossary.md](Trading_Glossary.md) (151 entries, including Cantonese execution words) |
| Cases | all | [Comparative cases](../03_Visual_Library/Comparative_Cases/README.md), CC-001 to CC-028 |

## Limitations of the reconstruction

- **Retrospective weight.** 1,597 of Oliver's 2,310 evidence records are retrospective. Only 97 of his 2,186 dated records were posted in the premarket or regular session of the trading day; the rest were written after the close, including 392 of the 435 that describe the decision state. The share of decision-time accounts varies by month, from 7 of 164 dated items in 2025-05 to 120 of 257 in 2025-01.
- **Outcomes are mostly missing.** 503 of 656 trade records have no documented result, so no rule here says how often anything works, and no win rate, R multiple or P&L figure is implied.
- **Reported wins are not a win rate.** Among taken trades with a stated result, wins outnumber losses 99 to 26, because he chooses what to review and often reports losses only as a day total. His own figures are far lower: "my win rate only 3x%" (2025-05-06, EV-R-20250507-045-a), then "now my win rate become 40-50%" for one recent month (2025-09-27, EV-S-20250927-005-a), up from the "around 30-35%" he had assumed (S-20250927-011). A setup shown here with several wins and no loss, such as the bouncy ball (8 and 0), had losses he mentions only in passing: "many loss from bouncy ball short chinese name" (EV-R-20241010-001-d).
- **Passes are under-recorded.** Only 7 rejected-trade records exist, so the gates (KR-0002) are tested mainly against taken trades and stated reasons.
- **The comparative pairs were chosen where Oliver explained a difference.** Counts such as the higher timeframe dominating 7 of 28 pairs describe his explanations, not his trading.
- **The assembly is the researcher's.** The stage order, the gate and dial split, the precedence order and the strength labels are INFERRED from partial sequences. EV is ordinal, and size units ("5k", "7k") are never defined.
- **The latest items are thin.** The swing, gap-case, news-check and market-stage items of 2025-10 and 2025-11 rest on weeks, not months, of material.
- **Tested on unseen cases, with a modest gain.** In 34 cases from the holdout, two readers with this framework named his side in 28 and 27 cases, and a reader without it in 23. With 34 cases that difference can be chance (p = 0.39). The framework helped more with waiting than with direction, and it was weak at supports after a hard fall. See [Holdout_Evaluation.md](../06_Validation/Holdout_Evaluation.md).
- **Charts.** Most chart readings come from chart records made by other agents. For this page one image was viewed directly (IMG-79dcf1a0a44b, the 2025-05-21 pre-session watchlist).
- **Students.** Student statements count only where Oliver confirms or corrects them; student self-reports of FOMO or panic are not used as evidence of his method.
- **Dates in the setup index.** [Setup_Encyclopedia.md](Setup_Encyclopedia.md) lists first dates before the training window for some setups (2019 for SET-CAPITULATION and SET-DAILY-OVEREXTENDED-TURN, 2024-05-13 for SET-CAPITULATION-SHORT). They are historical example trades from slides Oliver posted in the student room (S-20241214-002: his own May 2024 capitulation examples and 2019 examples he credits to another trader), not sessions in the archive. The index notes this under its table.

## Related documents

- [Decision_Hierarchy.md](Decision_Hierarchy.md) and [Discretionary_Reasoning.md](Discretionary_Reasoning.md): the stage order, precedence, reasoning chains and grading.
- [Exceptions_and_Contradictions.md](Exceptions_and_Contradictions.md): the contradiction register, the exceptions catalogue and the ranked open questions.
- [Strategy_Evolution.md](Strategy_Evolution.md): the month-by-month timeline and the latest documented view.
- Topic documents: [Market_Context.md](Market_Context.md), [Stock_Selection.md](Stock_Selection.md), [Entry_Logic.md](Entry_Logic.md), [Exit_Logic.md](Exit_Logic.md), [Trade_Management.md](Trade_Management.md), [Risk_Management.md](Risk_Management.md), [No_Trade_Conditions.md](No_Trade_Conditions.md), [Psychology.md](Psychology.md), [Trading_Glossary.md](Trading_Glossary.md).
- Setups: [Setup_Encyclopedia.md](Setup_Encyclopedia.md), [Setup_Taxonomy.md](Setup_Taxonomy.md) and the 23 entries in `Setups/` (22 frozen, one added later).
- [Comparative cases](../03_Visual_Library/Comparative_Cases/README.md); [RESEARCH_SCHEMA.md](../00_Control/RESEARCH_SCHEMA.md).
