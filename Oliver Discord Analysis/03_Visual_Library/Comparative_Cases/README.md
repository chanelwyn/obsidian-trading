---
title: "Comparative cases: method, index and recurring variables"
type: visual_library
status: draft
version: 0.1
phase: 5
task_id: P5-CONTRAST
generated_by: contrastive-analyst (content); 07_Scripts/build_comparative_cases.py (links, index tables)
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, visual-library, comparative-cases]
---
# Comparative cases

## Purpose and scope

This folder pairs historical cases that look alike but differ in the decision taken or in the outcome, and isolates the contextual variable that separates each pair. For every pair it asks what changed the decision, which condition was missing, which signal dominated, what invalidated the thesis, and whether the difference was recognisable with decision-time information only. The recurring variables at the end of this file feed the decision framework.

All cases come from the training period (trading dates 2024-08-19 to 2025-11-13). They were chosen before the later period (ET dates from 2025-12-01) was opened; comparable later decisions at a support are in [Support_After_a_Fall.md](../../02_Methodology/Support_After_a_Fall.md). The existing rulebook and monthly summaries were not used.

28 pairs in 8 categories. Recognisable beforehand (decision-time information only): YES 21, PARTLY 7. Confidence that the named variable separates the pair: MEDIUM 22, HIGH 5, LOW 1.

## Method

1. **Candidate search.** Leads came from the 22 setup entries in [02_Methodology/Setups](../../02_Methodology/Setup_Encyclopedia.md), especially their example, counterexample and contradiction sections, and from the trade and chart digests (`trades_digest.tsv`, `charts_digest.tsv`) queried with `07_Scripts/query.py`.
2. **Pair criteria.** Both sides share a setup or a chart picture and differ in decision (taken, rejected or missed; early or late; grade or size) or in outcome. Both sides must be documented in Oliver's own messages. Same-day pairs are preferred; pairs across dates are labelled ‘researcher-made’ in the confidence reason.
3. **Verification.** Every quote was checked against `01_Data/Messages.jsonl`; every trade, evidence and chart ID was resolved with `07_Scripts/query.py`; every chart on both sides was viewed before it was described. Chart links point to the original images in the archive; no image was copied.
4. **Decision-time versus afterwards.** Each case keeps what was visible before the decision apart from what happened afterwards. Most decision-time descriptions come from reviews posted after the session, so they are retrospective accounts of the decision state; the ‘Support timing’ line gives the temporal classes of the cited evidence and the posting time in US Eastern time.
5. **Recognisable beforehand.** YES: the separating variable was observable with information available at the decision. PARTLY: some of it was. NO: only outcome information separates the cases. The verdict uses no outcome information.
6. **Classification and confidence** apply to the claim that the named variable separates the pair, not to the trade result. HIGH is used only where Oliver states the variable on two or more separate dates; LOW where one side's evidence is thin.
7. **Case order.** Case A is the better outcome (similar setups), the valid entry, the earlier entry, the successful breakout or reversal, the taken trade, the higher-conviction trade, or the better decision. Case B is the other side.

**Limits.** Pairs were chosen where Oliver explained a difference, so pairs separated only by luck are under-represented, and no pair received a NO verdict. Amounts and sizes are often unstated. Only seven rejected-trade records exist in the training set.

## Category index

| Category | Pairs | IDs |
|---|---|---|
| [Similar setups with different outcomes](Similar_Setups_Different_Outcomes.md) | 5 | CC-001 to CC-005 |
| [Valid versus invalid entries](Valid_vs_Invalid_Entries.md) | 3 | CC-006 to CC-008 |
| [Early versus late entries](Early_vs_Late_Entries.md) | 4 | CC-009 to CC-012 |
| [Successful versus failed breakouts](Breakouts_Successful_vs_Failed.md) | 4 | CC-013 to CC-016 |
| [Successful versus failed reversals](Reversals_Successful_vs_Failed.md) | 3 | CC-017 to CC-019 |
| [Taken versus rejected opportunities](Taken_vs_Rejected.md) | 3 | CC-020 to CC-022 |
| [High versus low conviction](High_vs_Low_Conviction.md) | 3 | CC-023 to CC-025 |
| [Decision quality versus outcome](Decision_Quality_vs_Outcome.md) | 3 | CC-026 to CC-028 |

No category was skipped: each has at least three defensible pairs.

## Summary table

| ID | Category | Pair | Dominant signal | Recognisable beforehand | Confidence |
|---|---|---|---|---|---|
| [CC-001](Similar_Setups_Different_Outcomes.md#cc-001--ogn-versus-arvn-two-gap-down-opening-drive-shorts-on-the-same-morning) | Similar setups with different outcomes | OGN versus ARVN: two gap-down opening-drive shorts on the same morning | Daily support location, confirmed by the premarket structure. | YES | HIGH |
| [CC-002](Similar_Setups_Different_Outcomes.md#cc-002--hims-versus-zone-shorting-an-opening-drive-up-into-premarket-resistance-after-a-gap-down) | Similar setups with different outcomes | HIMS versus ZONE: shorting an opening drive up into premarket resistance after a gap down | News and gap size overrode an intraday short he still called technically fine ("actually 技術上intraday 咁short 無乜問題"). | YES | MEDIUM |
| [CC-003](Similar_Setups_Different_Outcomes.md#cc-003--envx-versus-tdoc-and-vtrs-gap-down-names-read-as-short-every-bouncy-ball) | Similar setups with different outcomes | ENVX versus TDOC and VTRS: gap-down names read as ‘short every bouncy ball’ | Daily room to target. | YES | MEDIUM |
| [CC-004](Similar_Setups_Different_Outcomes.md#cc-004--qbts-versus-rr-day-3-bounce-shorts-after-a-daily-turn) | Similar setups with different outcomes | QBTS versus RR Day 3: bounce shorts after a daily turn | Higher-timeframe extension overrode a textbook 2-minute picture. | YES | MEDIUM |
| [CC-005](Similar_Setups_Different_Outcomes.md#cc-005--smr-on-consecutive-days-a-held-break-versus-a-random-exit) | Similar setups with different outcomes | SMR on consecutive days: a held break versus a random exit | Exit discipline. | PARTLY | MEDIUM |
| [CC-006](Valid_vs_Invalid_Entries.md#cc-006--can-versus-nak-dip-buys-into-support-two-days-apart) | Valid versus invalid entries | CAN versus NAK: dip buys into support two days apart | Prior strength plus the volume and price climax at support. | YES | MEDIUM |
| [CC-007](Valid_vs_Invalid_Entries.md#cc-007--rzlv-versus-crml-the-first-turn-short-of-a-daily-over-extended-runner) | Valid versus invalid entries | RZLV versus CRML: the first-turn short of a daily over-extended runner | The intraday trigger and entry location, not the daily thesis. | YES | MEDIUM |
| [CC-008](Valid_vs_Invalid_Entries.md#cc-008--kulr-versus-geo-capitulation-shorts-at-an-opening-spike) | Valid versus invalid entries | KULR versus GEO: capitulation shorts at an opening spike | Daily context (day count and news). | YES | MEDIUM |
| [CC-009](Early_vs_Late_Entries.md#cc-009--cpri-a-short-into-the-rally-versus-a-short-on-the-1-minute-break-after-the-top) | Early versus late entries | CPRI: a short into the rally versus a short on the 1-minute break after the top | The 1-minute bar break after the high. | YES | MEDIUM |
| [CC-010](Early_vs_Late_Entries.md#cc-010--ionq-capitulation-shorts-before-the-turn-versus-the-short-on-the-turn) | Early versus late entries | IONQ: capitulation shorts before the turn versus the short on the turn | The 1-minute bar-low break at the turn. | YES | HIGH |
| [CC-011](Early_vs_Late_Entries.md#cc-011--qsi-shorting-the-first-push-into-the-premarket-high-versus-the-more-extended-second-push) | Early versus late entries | QSI: shorting the first push into the premarket high versus the more extended second push | Degree of extension above the morning range, read together with the bid. | PARTLY | MEDIUM |
| [CC-012](Early_vs_Late_Entries.md#cc-012--rgti-the-lower-high-entry-he-missed-versus-the-later-entries-he-took) | Early versus late entries | RGTI: the lower-high entry he missed versus the later entries he took | Remaining room in the down leg. | YES | MEDIUM |
| [CC-013](Breakouts_Successful_vs_Failed.md#cc-013--fubo-the-first-5-break-versus-the-re-entry-after-a-shallow-pullback) | Successful versus failed breakouts | FUBO: the first $5 break versus the re-entry after a shallow pullback | The shallow ("weak") pullback after the first failure. | PARTLY | MEDIUM |
| [CC-014](Breakouts_Successful_vs_Failed.md#cc-014--tlry-the-fake-break-of-06200-versus-the-second-break-and-the-retest) | Successful versus failed breakouts | TLRY: the fake break of 0.6200 versus the second break and the retest | The retest holding 0.6200 as support. | PARTLY | MEDIUM |
| [CC-015](Breakouts_Successful_vs_Failed.md#cc-015--gpus-an-over-extended-leg-into-5-versus-a-small-range-near-the-top) | Successful versus failed breakouts | GPUS: an over-extended leg into 5 versus a small range near the top | Extension of the leg into a round number. | YES | MEDIUM |
| [CC-016](Breakouts_Successful_vs_Failed.md#cc-016--wolf-the-260-premarket-high-break-versus-the-consolidation-long-after-the-spike) | Successful versus failed breakouts | WOLF: the 2.60 premarket-high break versus the consolidation long after the spike | A level with stops above it, his stated reason for A. | PARTLY | MEDIUM |
| [CC-017](Reversals_Successful_vs_Failed.md#cc-017--fubo-the-daily-turn-that-failed-on-8-january-versus-the-one-that-worked-on-10-january) | Successful versus failed reversals | FUBO: the daily turn that failed on 8 January versus the one that worked on 10 January | Relative strength or weakness in the first minutes against the daily bias. | YES | HIGH |
| [CC-018](Reversals_Successful_vs_Failed.md#cc-018--gpus-a-capitulation-long-into-daily-support-versus-a-bounce-long-on-the-first-volume-spike) | Successful versus failed reversals | GPUS: a capitulation long into daily support versus a bounce long on the first volume spike | Daily support under the climax. | PARTLY | MEDIUM |
| [CC-019](Reversals_Successful_vs_Failed.md#cc-019--bull-versus-uamy-a-capitulation-long-versus-an-over-extended-drop-into-support) | Successful versus failed reversals | BULL versus UAMY: a capitulation long versus an over-extended drop into support | Price and volume x2 at the low. | YES | HIGH |
| [CC-020](Taken_vs_Rejected.md#cc-020--psky-the-capitulation-short-he-rejected-versus-the-turn-short-he-took) | Taken versus rejected opportunities | PSKY: the capitulation short he rejected versus the turn short he took | The turn (the prior-bar-low break) after a top without a climax. | YES | HIGH |
| [CC-021](Taken_vs_Rejected.md#cc-021--open-the-short-he-refused-above-vwap-versus-the-backside-short-at-the-bid) | Taken versus rejected opportunities | OPEN: the short he refused above VWAP versus the backside short at the bid | The backside, triggered by the failure to bounce off the 3.90 bid. | YES | MEDIUM |
| [CC-022](Taken_vs_Rejected.md#cc-022--uamy-versus-fmc-the-waterfall-long-he-took-versus-the-one-he-refused-nine-days-later) | Taken versus rejected opportunities | UAMY versus FMC: the waterfall long he took versus the one he refused nine days later | The absence of a climax, once bias no longer overrode it. | YES | MEDIUM |
| [CC-023](High_vs_Low_Conviction.md#cc-023--cyph-versus-rr-a-day-2-pattern-traded-large-versus-a-sudden-idea-graded-c) | High versus low conviction | CYPH versus RR: a Day-2 pattern traded large versus a sudden idea graded C | The Day-2 context. | YES | MEDIUM |
| [CC-024](High_vs_Low_Conviction.md#cc-024--kulr-versus-wrd-the-easiest-capitulation-short-versus-a-lucky-one-at-small-size) | High versus low conviction | KULR versus WRD: the easiest capitulation short versus a lucky one at small size | Liquidity: it capped the size whatever the chart showed. | YES | MEDIUM |
| [CC-025](High_vs_Low_Conviction.md#cc-025--bull-versus-dvlt-two-a-capitulation-longs-on-one-day-ranked-by-the-daily) | High versus low conviction | BULL versus DVLT: two A+ capitulation longs on one day, ranked by the daily | The daily chart, by his statement. | PARTLY | LOW |
| [CC-026](Decision_Quality_vs_Outcome.md#cc-026--apld-versus-ionq-a-good-breakdown-idea-that-lost-versus-a-b--breakdown-that-won) | Decision quality versus outcome | APLD versus IONQ: a good breakdown idea that lost versus a B- breakdown that won | Extension at entry, which he names as the reason for B's lower grade. | YES | MEDIUM |
| [CC-027](Decision_Quality_vs_Outcome.md#cc-027--edu-versus-pdd-a-confirmed-capitulation-long-half-stopped-versus-a-bounce-long-he-credits-half-to-luck) | Decision quality versus outcome | EDU versus PDD: a confirmed capitulation long, half stopped, versus a bounce long he credits half to luck | The capitulation flush and the tape at the low. | YES | MEDIUM |
| [CC-028](Decision_Quality_vs_Outcome.md#cc-028--asts-versus-crml-a-wrong-thesis-that-still-made-money-versus-a-right-thesis-that-lost) | Decision quality versus outcome | ASTS versus CRML: a wrong thesis that still made money versus a right thesis that lost | Entry location and profit-taking, which decided the result whether or not the thesis was right. | YES | MEDIUM |

## Recurring separating variables

Each pair was coded against the variables below. "Separates" counts every pair where the variable is one of the named separating variables; ‘Dominant’ counts pairs where it was the dominant signal.

| Code | Variable | Separates (pairs) | Dominant in |
|---|---|---|---|
| V1 | Higher-timeframe location and room: where price sits on the daily or 15-minute chart (gap onto or through support, room to the next level, day count and extension of the multi-day move) | CC-001, CC-003, CC-004, CC-006, CC-008, CC-017, CC-018, CC-022, CC-023, CC-024, CC-025 (11) | CC-001, CC-003, CC-004, CC-008, CC-018, CC-023, CC-025 (7) |
| V2 | Extension at entry and entry location: chasing an extended leg versus entering at a planned level, a tight base or a structural point with nearby risk | CC-001, CC-004, CC-005, CC-007, CC-011, CC-012, CC-013, CC-015, CC-016, CC-026, CC-028 (11) | CC-007, CC-011, CC-012, CC-015, CC-026, CC-028 (6) |
| V3 | Climax confirmation: price and volume roughly x2 into the high or low before a reversal entry | CC-006, CC-018, CC-019, CC-020, CC-021, CC-022, CC-027 (7) | CC-006, CC-019, CC-022, CC-027 (4) |
| V4 | Turn trigger versus anticipation: a bar-low break, a lower high or the backside versus fading a move still in progress | CC-007, CC-009, CC-010, CC-018, CC-020, CC-021 (6) | CC-009, CC-010, CC-020, CC-021 (4) |
| V5 | Grade and size follow decision-time context, not the result | CC-023, CC-024, CC-025, CC-026, CC-027 (5) | none (it describes his grading) |
| V6 | Liquidity and tape: a visible seller or bid, spread, fill quality, exit liquidity | CC-002, CC-008, CC-011, CC-021, CC-024, CC-026 (6) | CC-024 (1) |
| V7 | Execution independent of the thesis: exit discipline, chasing, profit-taking, size after losses | CC-005, CC-008, CC-010, CC-014, CC-025, CC-026, CC-027, CC-028 (8) | CC-005, CC-028 (2, CC-028 shared with V2) |
| V8 | Opening and premarket behaviour against expectation: relative strength or weakness, lows that hold | CC-001, CC-017 (2) | CC-017 (1) |
| V9 | Catalyst, news and gap size | CC-002, CC-008, CC-022 (3) | CC-002 (1) |
| V10 | Proof of the level: a shallow pullback, a retest that holds, stops above a known level, versus a first or mid-air break | CC-013, CC-014, CC-016 (3) | CC-013, CC-014, CC-016 (3) |

What this suggests for the decision framework (INFERRED from the pattern of pairs, MEDIUM):

- **The higher timeframe decides more pairs than any intraday signal (V1).** In seven pairs the 2-minute picture was equally good on both sides and the daily or 15-minute location separated them.
- **Entry location is the most common execution-level separator (V2).** The same thesis won or lost depending on whether the entry chased an extended move (CRML, IONQ 2024-11-18, GPUS 2025-05-05) or came at a planned level or base.
- **Reversals need a climax and a turn (V3 with V4).** The x2 climax is named on five dates, but the GPUS loss on 2025-10-09 met it and still failed; the turn (right side of the V) and a daily level were the missing parts (CON-285).
- **Early versus late is not itself a variable.** The later entry was better in CC-009, CC-010 and CC-011 and the earlier one in CC-012; in each case a trigger or the remaining room decided.
- **His grades follow the decision, not the P&L (V5).** Losing trades with good decisions keep their grade (APLD, EDU), and winning trades with weak decisions are marked down (IONQ, PDD, RR, WRD).

## Thin evidence

- No successful pattern-based reversal (123 low, head and shoulders, double top) with documented execution exists in the training set; the UAMY 123 low is described after the loss (EV-R-20251022-013-a).
- No losing multi-day breakout and no failed bouncy-ball long with documented execution were found, so those setups have no contrast pair here.
- Only seven rejected-trade records exist in the training set; the taken-versus-rejected category rests on three pairs.
- P&L amounts and position sizes are often unstated, and size units ("7k", "15k", "38k") are never given.

## Contradictions

### CON-284 · ‘I earn on Day 2’ versus a very strong first-day-turn bias
- **Position A:** his edge on over-extended runners is Day 2, because the Day-1 turn is hard to catch: "好多時, 我賺既係佢地既day 2 ... 呢個day 1 turn 我係賺唔到 ... day 1 turn 好難捉" (often what I earn is their Day 2 ... this Day-1 turn I cannot make money on ... the Day-1 turn is hard to catch) (RR, 2025-09-25). EV-R-20250925-031-a
- **Position B:** "I have Very Strong bias short ... I saw so many time, first day turn, 90% going down" (CRML, 2025-10-15, lost through a chase), and RZLV on 2025-09-11, a first-turn short he called "the pecfect picture daily capi + opening drive failed short" (won). EV-R-20251016-003-a, EV-R-20250912-020-a
- **Possible explanation:** the Day-1 turn works only with a fresh failure trigger at the top (RZLV) and fails when chased (CRML; CC-007, CC-028), which may be what ‘hard to catch’ means. Not stated by Oliver. Related to the day-count question in the taxonomy (CON-005).
- **Status:** OPEN.
- **Later evidence:** still open. TPET shows a strong first-day short bias; day-2 plans continue. He does not restate that day 1 is hard to catch. EV-R-20260305-013-a, EV-S-20260205-003-c

### CON-285 · ‘Wait for volume x2’ versus a loss taken on volume x2
- **Position A:** "如果只打最best capitulation, 可以等到vol x2 之後先嘗試出手" (if I only play the best capitulations, I can wait for volume x2 before trying) (NAK, 2025-07-17); "price and vol spike x2 ... then target ema 20" (2025-10-08). EV-R-20250718-028-a, EV-R-20251009-022-a
- **Position B:** on GPUS (2025-10-09) he went long after the first volume-doubling bar ("我留意到vol x2 ... 開始打反彈"), and a second x2 flush hit him: "仆街 vol 再x2 ... 一秒輸1k". EV-R-20251010-017-a, EV-R-20251010-020-a, EV-R-20251010-025-a
- **Possible explanation:** x2 is necessary but not sufficient. He names the right side of the V as the missing piece on the same evening (EV-R-20251010-025-a) and as an explicit condition on 2025-10-30 (EV-R-20251031-006-a); the winning GPUS trade four days later also had a daily support under the flush (CC-018).
- **Status:** OPEN.
- **Later evidence:** leans to one side (x2 is needed but not enough). On RERE and the later IBRX lots doubled volume is followed by a turn or break trigger and a level for the stop; the first two IBRX lots came before the doubled bar. A stated day-low stop sits under the x2 bar. EV-R-20260312-009-a, EV-R-20260325-031-a, EV-R-20260325-030-a

### CON-286 · ‘Short every setup’ versus "don't chase shorting in day 3"
- **Position A:** once the daily has turned, short every setup: "FUBO daily 決定了Short every possible setup" (2025-01-10); "if you spot stock over extended, and turn , you can just stupidly short every breakdown" (PSKY, 2025-08-13); "for every bouncy ball , I just try short it" (ENVX, 2024-10-31). EV-R-20250111-003-a, EV-R-20250814-042-a, EV-R-20241101-003-a
- **Position B:** "anyway, today lesson summary : don't chase shorting in day 3 over extended down move" (RR, 2025-09-25). EV-R-20250926-019-a
- **Possible explanation:** day count and room. Position A cases were early in the down move with daily room; RR was Day 3 with the move already extended on the daily and 15-minute charts (CC-004). Oliver does not state where ‘every setup’ ends. Related: CON-006, CON-215.
- **Status:** OPEN.
- **Later evidence:** leans to one side (Short each fresh setup; never chase an extended leg). Once daily history and a gap down agree, he shorts every pop or breakdown (TPET). After an extended drive he waits for a bounce. Where day count ends this is unstated. EV-R-20260305-013-a, EV-R-20260305-019-a, EV-R-20260319-006-a, EV-R-20260311-006-a

### CON-287 · A capitulation short praised versus a capitulation short called idiotic
- **Position A:** "我覺得最易係KULR capi short ... daily capi" (I think the easiest was the KULR capitulation short) (2024-12-26), entered because "4.45 have seller". EV-R-20241227-006-a, EV-R-20241227-009-a
- **Position B:** "capi 逆勢咁short 仲要full size 真係好on9" (shorting a capitulation against the trend, at full size too, was really idiotic) (GEO, 2024-11-06). EV-R-20241107-015-a
- **Possible explanation:** context and size. KULR was a multi-day daily capitulation with a seller on the tape, traded as a scalp of seconds; GEO was Day 1 of a news move, shorted at full size without confirmation (CC-008).
- **Status:** EXPLAINED.

## Escalations and open issues

- **methodology-researcher:** CON-284 and CON-286 bear on the definitions of [SET-DAILY-OVEREXTENDED-TURN](../../02_Methodology/Setups/SET-DAILY-OVEREXTENDED-TURN.md), [SET-BOUNCE-SHORT](../../02_Methodology/Setups/SET-BOUNCE-SHORT.md) and [SET-ANTI](../../02_Methodology/Setups/SET-ANTI.md) (day count); CON-285 bears on the entry criteria of [SET-CAPITULATION-LONG](../../02_Methodology/Setups/SET-CAPITULATION-LONG.md).
- **methodology-researcher (data quality):** the TDOC and VTRS trade records for 2025-02-27 (TRD-20250227-TDOC-01, TRD-20250227-VTRS-01) carry status "unclear" although no execution is documented (CC-003).
- **advanced-chart-reviewer:** none needed. The TLRY fake break cannot be located on the compressed full-session chart (CC-014), but the text carries the contrast.
- **Open:** GPUS 2025-10-13 entry time (CC-018); DVLT's daily chart and result (CC-025); the HIMS catalyst and execution status (CC-002); IONQ 2024-11-18 execution status (CC-026).

## Related documents

- [Setup_Encyclopedia.md](../../02_Methodology/Setup_Encyclopedia.md), [Setup_Taxonomy.md](../../02_Methodology/Setup_Taxonomy.md), [No_Trade_Conditions.md](../../02_Methodology/No_Trade_Conditions.md)
- [Entry_Logic.md](../../02_Methodology/Entry_Logic.md), [Exit_Logic.md](../../02_Methodology/Exit_Logic.md), [Risk_Management.md](../../02_Methodology/Risk_Management.md), [Psychology.md](../../02_Methodology/Psychology.md)
- [RESEARCH_SCHEMA.md](../../00_Control/RESEARCH_SCHEMA.md)
