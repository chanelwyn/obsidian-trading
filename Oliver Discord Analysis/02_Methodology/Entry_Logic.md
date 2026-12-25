---
title: Entry Logic
type: methodology
status: final
version: 1.0
phase: 5
task_id: P5-ENTRY
generated_by: methodology-researcher
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, methodology]
---
# Entry Logic

## Purpose and scope

This is the cross-setup view of how Oliver gets into a trade: what he accepts as confirmation, which signal wins when signals disagree, when he enters, how the order is placed, how starter size, adds and re-entries work, and how entries differ between setup families. The setup-specific conditions, triggers and timing are in the 22 entries under [Setups/](Setups/) (sections 9-12 of each). This document links to them rather than restating them. Related material lives elsewhere: stops and sizing in [Risk_Management.md](Risk_Management.md); daily and intraday context in [Market_Context.md](Market_Context.md); waiting and passes in [No_Trade_Conditions.md](No_Trade_Conditions.md); exits in [Exit_Logic.md](Exit_Logic.md), which is being written in parallel.

Conventions:

- Training material only (US Eastern trading dates before 2025-12-01). Classification and confidence follow `00_Control/RESEARCH_SCHEMA.md`. Original wording is kept in quotes, with English glosses for Cantonese.
- **Support timing** counts the cited evidence records by temporal class:
  - *decision-time accounts* = `PRE_DECISION` or `DURING_EXECUTION`;
  - *after the fact* = `POST_OUTCOME` or `RETROSPECTIVE`.

  Almost every decision-time account is Oliver's own description, in the next day's review, of what he saw or did at the time. *Posted live* counts the records of either class whose message was posted in the premarket or regular session it discusses (the live room or a same-session post). The lines are computed by `07_Scripts/fill_support_timing.py`.
- Data limits:
  - Of 288 taken trades in `01_Data/Trades.jsonl`, 219 have at least one entry record, 120 have an entry price, 33 have a first-entry time (most read approximately from charts) and 24 have more than one entry.
  - Order types are stated for a handful of trades only.
  - Counts below always give their denominator.
- This is research into a documented method, not advice.

## Summary

1. Entries start from a chart setup at a level identified in advance. Tape is read inside that setup, not instead of it: "no chart no trade" (KR-0300).
2. The trigger takes one of four forms: a level break, a prior-bar break on the 1- or 2-minute chart, a tape event at the level, or a fill at the level. For turns, tape and the 1-minute bar break are alternative ways to time the same entry (KR-0301 to KR-0303).
3. When signals conflict, the evidence shows this order: the daily chart decides the side, the drawn level decides where, and live price and tape at the level decide whether and when. Live price and tape can reverse the plan. Volume and tape quality decide size (KR-0307, KR-0308).
4. Volume is a dial with a different setting per family. About x2 is needed for a full-size capitulation entry. It raises the expected value of a breakout. It is not enough on its own for a breakdown (KR-0304).
5. At entry, VWAP and EMAs mostly serve as targets. The index or group leader confirms the entry and can stand in for missing tape. Held bids and asks are traded both ways: lean on them with a one-tick stop, or trade their break (KR-0305, KR-0306, KR-0310).
6. Timing:
   - the premarket supplies levels and if-then plans, and no premarket execution is documented;
   - 19 of the 33 timed entries came in the first 30 minutes;
   - later entries come from alerts on levels, range-at-top forms and re-shorts after a flush.

   (KR-0311 to KR-0314)
7. Waiting for the trigger is the default. Entering before the break is a documented variant tied to:
   - a tight base with the stop one bar away;
   - an index already moving;
   - a held order at the level;
   - the last seconds before a break.

   (KR-0315, KR-0316, CON-141)
8. Speed matters: the best entries last seconds, a late fill means a smaller position, and a stretched move means no entry (KR-0317).
9. Mechanics:
   - the price is one tick through the level or one tick inside a held order;
   - fills fail most on real breaks, in short-restricted stocks and in fast, wide names;
   - the entry is placed where the stop can be closest.

   (KR-0318 to KR-0320)
10. The first leg's size reflects confidence. Adds and re-entries need a fresh trigger in the same thesis, never the old price chased back (KR-0321, KR-0322). The family comparison, the entry chain and a revision of hierarchy stages 6 to 9 are in KR-0323 to KR-0325.

## Principles

### 1. Confirmation: what counts and what dominates

### KR-0300 · Chart first: the entry comes from a chart setup at a known level, and tape is read inside it
- **Statement:** Every documented entry starts from a chart setup and a level identified before the trigger. Level 2 and time and sales come in only once a chart setup is in place.
  - Asked whether he trades from the tape, he answered "every trade based on the chart first ... no chart no trade" and "no chart setup, i don't even want to watch closely on the tape ... the tape just make me easily over trading".
  - The AIIO sequence he described in the room the same morning runs from chart to tape: "i check the gap up stock in trade idea / and see flat line / that interest me / then i check the tape / saw hold ask / then become my main watch".
  - The chart need not be a minute chart. At a daily support he can "直接睇盤" (read the tape directly) without the minute chart, because "tape is tape ... 當中唔涉及圖表timeframe" (it does not involve a chart timeframe).
- **Type:** mandatory condition (practice)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated on 2025-09-25 and 2025-10-04 in answers to students and shown in one live-room sequence (2025-09-26); his diagnosis of overtrading from the tape (2025-04-02) agrees. All are 2025 statements.
- **Applies when:** any entry; **Does not apply / limits:** the "chart" can be the daily chart and a daily level, and nothing says how much structure is enough. Related: KR-0801 in [Psychology.md](Psychology.md); KR-0708 (‘no defined level, no trade’) in [No_Trade_Conditions.md](No_Trade_Conditions.md).
- **Evidence:** EV-S-20250925-016-a, EV-S-20250925-019-a, EV-S-20250926-009-a, EV-S-20251005-002-a, EV-S-20251005-004-a, EV-R-20250403-003-a
- **Counterexamples / exceptions:** none found (searched Oliver's text for "tape" near "chart", "no chart" and "only tape"). Impulsive entries without a planned level exist, and he presents them as mistakes: SMR "雙底我無諗, 沖左入去" (double bottom, I didn't think, just rushed in; EV-R-20250128-012-a).
- **Support timing:** decision-time accounts 0, after the fact 6, posted live 1, on 4 dates · **Period:** 2025-04-02 to 2025-10-05

### KR-0301 · Four trigger families: level break, bar break, tape event, fill at the level
- **Statement:** Across the setup entries, the entry itself is one of four events. Most setups have one primary trigger and one alternative (section 4).
  1. **Level break.** Price trades through a level drawn in advance (premarket high or low, day low, opening range, daily level, round number). He enters at the break or one tick beyond: BEKE "I short the breakdown pre market low"; UPS "I short the turn 117 breakdown"; "1.51 long" for a 1.50 breakout.
  2. **Bar break.** The prior 1- or 2-minute bar's high or low breaks once the setup has formed: "1min bar low break is the best timing"; "break above 2min prior bar high long"; "just learn lance short prior bar breakdown".
  3. **Tape event at the level.** A held bid or ask that gives way or keeps holding, a big bid crushed, or green prints at a low. Examples: "i long when all green print hitting huge ask, and the ask become small"; "一開市我一見到個bid 企到上25, 我直接long" (at the open, as soon as I saw the bid standing above 25, I went long directly); "2.15 Huge ask and keep refreshing ... here short".
  4. **Fill at the level, without a break.** An order placed into resistance or support: PONY "I short in this area ... and risk lower high 8.66"; "just put bid on bottom and ask on top of the range".
- **Type:** practice (structural finding)
- **Classification:** OBSERVED · **Confidence:** HIGH — each form appears in taken trades on many separate dates from 2024-08 to 2025-10, recorded in the setup entries. The grouping into four is the researcher's.
- **Applies when:** intraday entries; **Does not apply / limits:** entries made on the daily chart alone are not documented as a separate trigger. The daily-level trigger "I would try when break prior daily bar low, then short it" (SNDK) is a hindsight statement (EV-R-20251114-006-a).
- **Evidence:** EV-R-20241008-018-a, EV-R-20250131-014-a, EV-S-20250927-014-a, EV-R-20241113-004-a, EV-R-20250828-008-a, EV-R-20250912-025-a, EV-R-20250708-009-a, EV-R-20241205-010-a, EV-R-20250917-028-a, EV-R-20250426-009-a, EV-R-20250321-028-a
- **Counterexamples / exceptions:** entries with no named trigger:
  - the SMR double bottom (EV-R-20250128-012-a);
  - an SES capitulation scalp he called "明顯唔係D 咩good setup" (clearly not a good setup; EV-R-20250708-016-a).
- **Support timing:** decision-time accounts 5, after the fact 6, posted live 0, on 11 dates · **Period:** 2024-10-07 to 2025-09-27

### KR-0302 · Tape and the bar break are two ways to time the same turn
- **Statement:** For turns after a capitulation or over-extension, Oliver presents tape reading and the bar break as alternatives.
  - 2024-11-13: "if you don't know how to catch from tape / just read 1 min bar low break as entry / and 1 min bar high for stop"; and "if you don't know how to read tape / ... if something capi, breakdown 1 min bar low always is my entry".
  - 2025-10-29: "when you see price already over extended, and then vol capitulate / if you don't know watch the tape to get in, i think high chance that the bottom already in".
  - The tape gets him in earlier and nearer the extreme. TNYA: "the late buy point is break 1.02 / the fastest buy point is 0.99". The bar break comes once the extreme is in, with the stop at the other end of the bar.
  - Both forms appear in his own trade accounts: CPRI "then I try another 1min bar break around 20.8x area" (bar break); KULR "I short 4.43 area because 4.45 have seller" (tape).
- **Type:** optional confirmation (alternative triggers)
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on 2024-11-13 and 2025-10-29, nearly a year apart. Originals R-20241114-037..039, R-20241114-048/049 and R-20251030-005/006 opened. The TNYA fast-versus-late example is from 2024-12-17, and the CPRI (2024-11-14) and KULR (2024-12-26) trade accounts show both forms in use.
- **Applies when:** turns; **Does not apply / limits:**
  - When buying into a flush at support, before any turn bar exists, he treats tape as a prerequisite rather than an alternative (CON-140).
  - For level breaks, the level is the trigger and tape sets size and holding.
- **Evidence:** EV-R-20241114-036-a, EV-R-20241114-048-a, EV-R-20251030-005-a, EV-R-20241218-018-a, EV-R-20241113-004-a, EV-R-20241115-006-a, EV-R-20241227-009-a
- **Counterexamples / exceptions:** CON-140. Also CON-206 and CON-208 in [SET-CAPITULATION-SHORT](Setups/SET-CAPITULATION-SHORT.md) and [SET-CAPITULATION-LONG](Setups/SET-CAPITULATION-LONG.md): tape entries at the extreme versus waiting for the right side of the V.
- **Support timing:** decision-time accounts 2, after the fact 5, posted live 0, on 6 dates · **Period:** 2024-11-12 to 2025-10-29

### KR-0303 · The trigger bar is a 1- or 2-minute bar, and no stated rule chooses between them
- **Statement:** Of 68 training-period Oliver messages that name a 1- or 2-minute bar (searched with `show.py`), 45 name the 2-minute bar and 23 the 1-minute bar. Both are used for entries and for stops.
  - **The 1-minute bar** is tied to:
    - fast turns: "1min bar low break is the best timing" (IONQ); "1 min bar low break as entry";
    - the opening-bar tactic he copied from a third-party room: "1min bar break high ... but need the first 1 min bar is range bar or red bar";
    - a long-side preference stated once in a WOLF review: "for the long side, i like to use 1 min bar". There the context is reading and holding the leg, so it may concern stops rather than entries.
  - **The 2-minute bar** is tied to bases and confirmation:
    - "wait for breakout 2 min bar high to confirm" (OKLO);
    - the SES base where "2.35 2 min bar high form so many bar the same high";
    - CORT "the breakdown 2 min prior bar low, can't push lower alert me to long";
    - KDP "break above 2min prior bar high long";
    - WULF "long the 2 min bar high break";
    - NIO, taken because the "2min bar low just 0.01-0.02 below the entry price".
- **Type:** discretionary judgement
- **Classification:** INFERRED · **Confidence:** LOW — the counts are message mentions, not trades. The split by speed is the researcher's reading of about 14 items, and no statement explains the choice.
- **Applies when:** bar-break triggers; **Does not apply / limits:** trailing stops on 1- or 2-minute bars are a separate question (CON-041 in [Risk_Management.md](Risk_Management.md)).
- **Evidence:** EV-R-20241113-004-a, EV-R-20241114-036-a, EV-R-20250912-014-a, EV-R-20250522-037-a, EV-R-20241119-008-a, EV-R-20250107-027-a, EV-R-20250402-018-a, EV-R-20250828-008-a, EV-R-20250708-014-a, EV-R-20250605-007-a
- **Counterexamples / exceptions:** CON-142.
- **Support timing:** decision-time accounts 4, after the fact 6, posted live 0, on 10 dates · **Period:** 2024-11-12 to 2025-09-11

### KR-0304 · Volume is a dial whose setting depends on the setup family
- **Statement:** Volume confirmation is not one rule.
  1. **Capitulation and other turns.** A volume bar of about x2 to x3 is the signal to start looking for the entry and the condition for full size: "now i trade capitualtion , always look for the 2x vol as a signal for me to get in"; "no kidding, vol x2 is so important / this is huge signal for me". In the room on 2025-09-24 he wrote "waiting vol bar x2 ... then i will find spot to long". Without it he waits or trades small (KR-0713 in [No_Trade_Conditions.md](No_Trade_Conditions.md); KR-0624 in [Risk_Management.md](Risk_Management.md)).
  2. **Breakouts.** Volume on the break raises the expected value and is a reason to hold: "Check vol spike or not, if yes -> EV of breakout increased"; "this telling you : Hold it". Whether it is required is CON-252.
  3. **Breakdowns.** A break "with vol" sets his short mindset (LYFT). A big-volume breakdown that cannot fall was the bottoming bar for KSS: "Big Vol Breakdown / 但都跌唔落" (but still could not fall). See CON-240.

  He frames it as probability: price and volume expansion should normally come on the same bar, "有就最好 ... 無就睇情況sizing adjust" (best if present ... if not, adjust sizing to the situation).
- **Type:** optional confirmation (size and holding modifier); mandatory for full-size capitulation entries
- **Classification:** EXPLICIT · **Confidence:** HIGH — the capitulation rule was stated on 2025-07-14, 2025-09-02 and 2025-09-24 (the last in the room). The breakout rule was stated on 2025-06-06 and the probability framing on 2025-10-14. Originals R-20250925-008/009 and R-20250607-016 opened.
- **Applies when:** capitulation, breakout and breakdown entries; **Does not apply / limits:**
  - No threshold other than "x2" is stated.
  - How to tell the final x2 bar from an earlier one is open (CON-203 in [SET-CAPITULATION](Setups/SET-CAPITULATION.md)).
  - In crowded large stocks, x2 is judged relatively (CON-202).
- **Evidence:** EV-R-20250715-016-a, EV-R-20250903-004-a, EV-R-20250925-008-a, EV-S-20250924-011-a, EV-R-20250607-016-a, EV-R-20250607-020-a, EV-R-20250213-007-a, EV-R-20250703-005-a, EV-R-20241127-022-a, EV-S-20251014-013-a
- **Counterexamples / exceptions:** the first x2 bar can be early:
  - NAK: "capi vol, 總會來到" (the real capitulation volume always comes later; EV-R-20250718-026-a);
  - GPUS: "vol 再x2" (volume doubled again), which cost about 1k in a second (EV-R-20251010-020-a).
- **Support timing:** decision-time accounts 1, after the fact 9, posted live 1, on 8 dates · **Period:** 2024-11-26 to 2025-10-14

### KR-0305 · VWAP and moving averages at entry: reference lines, rarely triggers
- **Statement:** At entry, VWAP and the 10 and 20 EMAs mostly measure distance and set the first target: "far away from ema vwap" is one of the points of a good capitulation, and "long the 2 min bar high break and target ema" is a typical plan.
  - **As entry references**, three forms are documented:
    - the first pullback to VWAP that holds (LYFT: "the first time pullback to VWAP and hold ... I long 13 and set stop 12.98");
    - price keeping EMA10, EMA20 and VWAP after a break (BYND);
    - a base waiting for the 10 EMA to catch up before the break (WBD: "hold range just at high, waiting 10 ema come ... then breakout").
  - **As filters**, they appear through rules he attributes to Lance: "if above vwap, don't short it unless it really capitulate", and Lance's low-float breakout list with "Hold above VWAP".

  The fuller treatment is KR-0124 in [Market_Context.md](Market_Context.md).
- **Type:** optional confirmation
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — the target use recurs on many dates; the entry-reference uses rest on three examples and the filter on two Lance attributions.
- **Applies when:** pullback longs, capitulation targets, short filters above VWAP; **Does not apply / limits:** no entry on a moving-average cross is documented, and no EMA lengths other than 10 and 20.
- **Evidence:** EV-R-20250725-005-a, EV-R-20250708-014-a, EV-R-20250213-013-a, EV-R-20251020-012-a, EV-R-20250912-029-a, EV-R-20250722-006-a, EV-R-20250401-010-a
- **Counterexamples / exceptions:** none found (searched "vwap", "ema" and "moving average" in the entry and reading digests).
- **Support timing:** decision-time accounts 2, after the fact 5, posted live 0, on 7 dates · **Period:** 2025-02-12 to 2025-10-17

### KR-0306 · The index or group leader confirms the entry and can stand in for tape
- **Statement:** A move in the index or the group leader serves as confirmation and timing:
  - NVDA: "等nvda bouncy ball break day low, 然後short every thing i can" (wait for NVDA's bouncy ball to break the day low, then short everything I can);
  - Chinese names: "when fxi break day high ... I know all chinese can run higher";
  - RGTI: "take all profit and turn to long because a) 9.2 is the daily support b) that moment spy turn".

  When the stock itself gave nothing to read, he waited for the index: "無乜盤睇, 但都係等到spy 真係出red bar 似要跌我先去做short" (there was not much tape to read, but I still waited until SPY really printed a red bar that looked like dropping before I shorted). With SPY "dropping so huge already" he shorted OGN and RGTI "very very earily ... far before the breakdown" (KR-0316).
- **Type:** optional confirmation
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — five dates from 2024-12-09 to 2025-05-06, all in reviews. Originals R-20250123-028..030 and R-20250507-007..012 opened. The market-level framing is in KR-0106 and KR-0107 in [Market_Context.md](Market_Context.md).
- **Applies when:** index-driven days and groups with a clear leader; **Does not apply / limits:** stocks moving on their own news. How far the index can override the stock's own chart is not stated.
- **Evidence:** EV-R-20250128-016-a, EV-R-20241210-029-a, EV-R-20250507-007-a, EV-R-20250123-029-a, EV-R-20250507-008-a, EV-R-20250507-012-a, EV-R-20250405-008-a
- **Counterexamples / exceptions:** none found (searched "spy", "nvda", "fxi" and "index" in the entry and reading digests).
- **Support timing:** decision-time accounts 3, after the fact 4, posted live 0, on 5 dates · **Period:** 2024-12-09 to 2025-05-06

### KR-0307 · Conflicting signals: the daily permits, the level locates, live price and tape decide, volume and tape size
- **Statement:** In the documented conflicts the signals do different jobs, in this order:
  1. **The daily chart decides which side is allowed** and how much room there is (KR-0110 and KR-0126 in [Market_Context.md](Market_Context.md)). An intraday signal against it is passed or traded small.
  2. **The drawn level decides where** the entry can be. ARVN: "after market open, first arvn selling come out, but the chart show $6 is the spot to short, not 6.2x 6.3x !".
  3. **Live price action and tape at the level decide whether and when.** They can override both the order book's display and the planned direction (KR-0308).
  4. **Volume and tape quality decide size, not direction:**
     - HIVE "actually no tape here, i just short the break ... that's why I only short 5k";
     - CORZ "i don't actually like the tape ... all play small";
     - "those opp you can play huge size with tape confimation".

  A failed signal does not by itself switch him to the other side. When SFIX failed although "tape 超弱, seller 超強" (the tape was super weak and the sellers super strong), it made him drop the stock or trade it smaller. "但佢唔會令到我想立即去long 呢隻股票, 除非佢係capi" (but it would not make me want to go long this stock immediately, unless it capitulates).
- **Type:** discretionary judgement
- **Classification:** INFERRED · **Confidence:** MEDIUM — the ranking is the researcher's synthesis of explicit statements on more than ten dates. Oliver never states an order of signals.
- **Applies when:** a planned setup meets a contrary signal; **Does not apply / limits:** news shocks and halts are not covered. For index shocks overriding a stock's own daily, see CON-104 in [Market_Context.md](Market_Context.md).
- **Evidence:** EV-R-20250502-021-a, EV-R-20251021-031-a, EV-R-20250307-011-a, EV-R-20250917-038-a, EV-R-20240926-007-a, EV-R-20250501-053-a, EV-R-20250107-041-a
- **Counterexamples / exceptions:** on VSAT, CRML and BITF a strong daily short bias led him to chase at the open, away from the level; he called these mistakes (EV-R-20251016-020-a; KR-0629 in [Risk_Management.md](Risk_Management.md)).
- **Support timing:** decision-time accounts 3, after the fact 4, posted live 0, on 7 dates · **Period:** 2024-09-25 to 2025-10-20

### KR-0308 · When price does not do what the plan expects, the plan yields, and sometimes flips
- **Statement:** The strongest override in the training material is price at the level failing to do what the setup predicts, read together with the tape.
  - **QBTS (2024-12-12).** He shorted 4.19 under a 4.20 "hold ask" and expected a quick push "back to 4.10 or day low". Then: "this pullback not even touch4.10 alert me ... only pullback to 4.16 , 4.17 and hold / this really make me thinking 4.20 hold ask will be break / and when attacking 4.20, I help to attack also". He called this "where I made most money from".
  - **SNAP (2025-04-30).** After a failed 2-minute breakdown a 2.49 "big ask" appeared: "everyone should be scared and short more or sell / but the tape is just buy buy buy buy / ok / i all in" (long).
  - **QSI (2025-01-06).** "this is where I m ready to crush and add full size / but but but it hold bid and bounce fast", so the add was not made.
  - **KSS (2024-11-26).** Repeated day-low breaks that "換黎green print 跌唔落" (got green prints and could not fall) turned into a bounce-long area: "Buyer hold and 食哂D red print" (the buyer held and ate all the red prints).
- **Type:** context-dependent (override)
- **Classification:** EXPLICIT · **Confidence:** HIGH — four sessions on four dates, each in his own words with the reasoning at the moment; originals for QBTS, SNAP, QSI and KSS opened. All are review accounts.
- **Applies when:** the market's reaction at the level contradicts the plan; **Does not apply / limits:** a flip needs positive evidence for the other side (absorption, green prints, a failed break). A merely weak reaction leads to dropping or downsizing (SFIX, KR-0307). In these four cases the override pointed to the long side.
- **Evidence:** EV-R-20241213-013-a, EV-R-20241213-017-a, EV-R-20241213-021-a, EV-R-20241213-026-a, EV-R-20250501-053-a, EV-R-20250501-055-a, EV-R-20250107-041-a, EV-R-20241127-016-a, EV-R-20241127-025-a
- **Counterexamples / exceptions:**
  - SFIX: the tape agreed with his short and the trade still failed (EV-R-20240926-007-a).
  - KSS: the big-volume breakdown bar pointed the wrong way (EV-R-20241127-022-a).
- **Support timing:** decision-time accounts 6, after the fact 3, posted live 0, on 4 dates · **Period:** 2024-11-26 to 2025-04-30

### KR-0309 · Tape can deceive, so it confirms rather than carries a trade
- **Statement:** Oliver documents two ways the tape misleads:
  - **Displayed size can be fake:** "呢D ACB 全部都係假.. 唔會有成交hit 呢D bid" (these ACB quotes are all fake ... no trades will hit these bids); "琴日有好多呢D 假tape, 搞到我狂輸" (yesterday there was a lot of this fake tape, it made me lose heavily); "my eyes didn't train for excluding the ACB exchange".
  - **A genuine read can still fail:** SFIX 2.45 (KR-0307).

  Together with KR-0300, this explains why tape works as confirmation and size inside a chart setup, not as a stand-alone reason. That link is inference.
- **Type:** caution (that it rules out tape-only entries is researcher inference)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — two dates (2024-09-25 and 2025-01-13); originals R-20250114-007/008/013/014 and R-20240926-007/008 opened.
- **Applies when:** Level 2 reading in thin or manipulated names; **Does not apply / limits:** no rule for recognising fake quotes is given beyond naming the venue (ACB).
- **Evidence:** EV-R-20250114-003-a, EV-R-20250114-007-a, EV-R-20250114-008-a, EV-R-20250114-013-a, EV-R-20240926-007-a
- **Counterexamples / exceptions:** none found (searched "fake", "假", "ACB" and "ecn").
- **Support timing:** decision-time accounts 0, after the fact 5, posted live 0, on 2 dates · **Period:** 2024-09-25 to 2025-01-13

### KR-0310 · "Hold bid" and "hold ask": lean on the held order with a one-tick stop, or trade its break
- **Statement:** A "hold bid" or "hold ask" is a price where a large or refreshing order keeps absorbing prints. Oliver trades it two ways.
  - **Lean on it.**
    - Short one tick under a held ask: QBTS "I spot the hold ask, and short 4.19 first"; AIIO "2.15 Huge ask and keep refreshing ... here short , only risk 0.02".
    - Buy one tick above a held bid: for RR's 2.78 "crazy hold bid", the screenshot of his homework post gives the ideal case as long 2.79 and a flip to short at 2.77.
  - **Trade its break.**
    - "find hold bid at support to short breakdown" (ORCL plan);
    - "pre market spot the hold ask 2.50 / then long the open breakout 2.50" (AIIO);
    - "AIIO bouncy ball at high hold ask breakout".

  In the room on 2025-08-21 he gave the management for a held-bid long and a recognition cue:
  - management: "If win , don't sell early / If lose , 30 bid 穿, cut immediately" (if the 30 bid is broken, cut immediately);
  - recognition: "Unusual hold mean 10 times vol than average / Because this is unusual that mean the buyer is unusual bigger than normal ... big buyer may indicate bigger move".
- **Type:** optional confirmation and trigger
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — used on six dates from 2024-09-13 to 2025-09-26, plus one live explanation. The "10 times" cue is stated once. The video on "hold bid , refresh ecn, hunt order" he proposed on 2024-12-14 is not in the archive.
- **Applies when:** a single price is defended repeatedly on Level 2 and time and sales; **Does not apply / limits:** fake quotes (KR-0309). Beyond the "10 times" cue, nothing says how long the hold must last.
- **Evidence:** EV-R-20241213-013-a, EV-R-20250917-028-a, EV-R-20250117-001-b, EV-R-20240914-010-a, EV-R-20250928-010-a, EV-R-20250928-010-b, EV-R-20250925-014-a, EV-S-20250821-001-a, EV-S-20250821-003-a, EV-S-20250821-007-a, EV-S-20241215-001-a
- **Counterexamples / exceptions:**
  - RR 2.78: by the same screenshot he tried many shorts against the held bid and was stopped at 2.80 many times (EV-R-20250117-001-b).
  - NAKA: "好多次個big bid 會drop 一野落0.05" (many times the big bid would drop 0.05 at once; EV-R-20250917-033-a). A held bid can vanish.
- **Support timing:** decision-time accounts 2, after the fact 9, posted live 3, on 8 dates · **Period:** 2024-09-13 to 2025-09-26

### 2. Entry timing

### KR-0311 · Premarket: levels, bias and if-then plans, with no documented premarket execution
- **Statement:** The premarket supplies the levels and the plan for the open, not the entry:
  - "8.7 area you can draw line in pre market ... so if open bounce to that area ... i would be interested in short" (QBTS);
  - premarket names that move sideways are "首選, 因為佢地有pre market high 用黎做breakout" (first choice, because they have a premarket high to use for the breakout; FUTU);
  - HIVE "pre market before open, give me 6.12 support";
  - AIIO "pre market spot the hold ask 2.50";
  - ECX "this pre market always tell the direction you should hold".

  No premarket execution by Oliver is documented. Every Oliver message posted in the ET premarket that mentions a long or a short is a review of the previous session. The one premarket opportunity he names, he missed: QBTS on 2025-03-20, "i still missed it in pre market".
- **Type:** practice
- **Classification:** OBSERVED · **Confidence:** MEDIUM — the planning use is stated on many dates. The absence of premarket entries is a search result (`show.py` over Oliver's messages posted in the PRE phase), not a statement.
- **Applies when:** session preparation; **Does not apply / limits:**
  - One chart reading puts the CHPT short at about 09:29 (TRD-20240906-CHPT-01, approximate).
  - Premarket watchlists and chart preferences: KR-0221 and KR-0222 in [Stock_Selection.md](Stock_Selection.md); the premarket read through the daily: KR-0120 in [Market_Context.md](Market_Context.md).
- **Evidence:** EV-R-20250106-014-a, EV-R-20241210-005-a, EV-R-20251021-031-a, EV-R-20250928-010-a, EV-R-20250329-006-a, EV-R-20250321-002-a
- **Counterexamples / exceptions:** none found in the search described.
- **Support timing:** decision-time accounts 3, after the fact 3, posted live 0, on 6 dates · **Period:** 2024-12-09 to 2025-10-20

### KR-0312 · The open: fresh breaks of premarket levels are taken fast, but only at the level
- **Statement:** At 09:30 the plan's first trigger is usually a premarket level:
  - "opening drive breakdown pre market low chase short fast / these are my high EV play" (UPS plan, written before the open);
  - "case 1 opening drive 一開就short breakdown" (short the breakdown as soon as it opens).

  Speed does not mean entering anywhere. ARVN: "the chart show $6 is the spot to short, not 6.2x 6.3x !". He had shorted the first prints and "lose big".

  Conditions he gives for the opening minutes:
  - on crash gap-downs, the room tactic of the first 1-minute bar-high break needs "the first 1 min bar is range bar or red bar";
  - when the stock opens the wrong way, he sets an alert near the level for later and switches stock;
  - a late NYSE open, or a broker that "一開波幾秒拎唔到貨" (could not get stock for a few seconds after the open), delays the entry.

  Setup detail: [SET-OPENING-DRIVE](Setups/SET-OPENING-DRIVE.md), [SET-OPENING-DRIVE-FAILED](Setups/SET-OPENING-DRIVE-FAILED.md), [SET-OPENING-RANGE-BREAK](Setups/SET-OPENING-RANGE-BREAK.md).
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — the UPS plan is described in the review as made before the open (2025-01-30); the other items are reviews of sessions from 2024-12-09 to 2025-10-15, and each condition rests on one or two cases.
- **Applies when:** opening-drive, opening-range and gap plays; **Does not apply / limits:**
  - "Chase" here means a fresh break, not an extended move (CON-061 in [Psychology.md](Psychology.md)).
  - The first-bar condition is a third-party tactic he was studying.
- **Evidence:** EV-R-20250131-008-a, EV-R-20251005-061-a, EV-R-20250502-021-a, EV-R-20250502-022-a, EV-R-20250912-014-a, EV-R-20251016-008-a, EV-R-20250226-017-a, EV-R-20241210-009-a
- **Counterexamples / exceptions:** CRML and BITF (2025-10-15). With a daily short bias he chased the low of day at the open and lost 700, "on9 trade" (a daft trade; EV-R-20251016-020-a).
- **Support timing:** decision-time accounts 2, after the fact 6, posted live 0, on 7 dates · **Period:** 2024-12-09 to 2025-10-15

### KR-0313 · Where the documented entry times fall
- **Statement:** Of 288 taken trades, 33 have a recorded first-entry time, most read approximately from chart marks. Their distribution:
  - 1 at about 09:29;
  - 12 at 09:30-09:39;
  - 7 at 09:40-09:59;
  - 6 at 10:00-10:29;
  - 4 at 10:30-11:59;
  - 3 at 12:00 or later.

  So 19 of the 33 came in the first 30 minutes and 26 before 10:30. This agrees with his stated session shape (an opening window, then a 10:30 scan; KR-0123 in [Market_Context.md](Market_Context.md)) and with the chart times in the setup entries.
- **Type:** practice (descriptive count)
- **Classification:** OBSERVED · **Confidence:** LOW — 33 of 288 is a small, non-random sample. Times are recorded where a chart or a message gives them, which favours charted opening trades.
- **Applies when:** describing when he enters; **Does not apply / limits:** the sample says nothing about which hours work better.
- **Evidence:** EV-R-20250912-020-a, EV-R-20241227-009-a, EV-R-20250607-009-a, EV-R-20250708-014-a · **Trades:** TRD-20250911-RZLV-01 (about 09:39), TRD-20241226-KULR-01 (09:43:51), TRD-20250707-WULF-01 (about 09:42), TRD-20250606-RXRX-01 (10:56:04), TRD-20241107-NIO-03 (12:24)
- **Counterexamples / exceptions:** not applicable.
- **Support timing:** decision-time accounts 3, after the fact 1, posted live 0, on 4 dates · **Period:** 2024-12-26 to 2025-09-11

### KR-0314 · After 10:30: alerts at levels, range-at-top forms and re-shorts after a flush
- **Statement:** Later entries come from four sources:
  - **Alerts set on daily or multi-day levels**, which fire whenever price gets there: "去到10:54 alert 先中, 我先去望返" (the alert only hit at 10:54, then I went back to look; RXRX). He adds "佢地隨時任何一個時間點突破 ... 如果我只炒頭一個鐘, 好大機率會miss" (they break out at any time ... if I only trade the first hour I will very likely miss).
  - **Range-at-top breakouts**, which "多數都係10:30 後" (mostly come after 10:30).
  - **The re-short of an over-extended flush** once it has bounced and based, "so good pattern for the 10:30-12:00" (ELBM).
  - **Afternoon range scalps**: "我scalp 到3點" (I scalped until 3 o'clock; OPEN).

  He normally sizes down later in the session and often stops around 10:30 (KR-0621 and CON-040 in [Risk_Management.md](Risk_Management.md)). That is the documented tension with these later forms (CON-254 in [SET-RANGE-AT-TOP-BREAKOUT](Setups/SET-RANGE-AT-TOP-BREAKOUT.md)).
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated on 2025-05-06, 2025-05-19, 2025-06-06 and 2025-10-15, all in reviews.
- **Applies when:** strong stocks basing at the high, multi-day levels, digested flushes; **Does not apply / limits:** opening setups.
- **Evidence:** EV-R-20250607-009-a, EV-R-20250507-032-a, EV-R-20250520-016-a, EV-R-20251016-076-a, EV-R-20250714-009-a
- **Counterexamples / exceptions:** on 2024-10-14 he switched off around 11:00 and missed two easy trades (EV-R-20241015-002-a).
- **Support timing:** decision-time accounts 1, after the fact 4, posted live 0, on 5 dates · **Period:** 2025-05-06 to 2025-10-15

### KR-0315 · Waiting for the trigger is the default
- **Statement:** The documented default is to name the trigger in advance and wait for it to print:
  - "after the breakout" — his answer in the room when asked which of AIIO's many 1.95 hold-ask touches was the entry;
  - "i still need to wait $5 key level for signal ... if really stand above $5";
  - "等佢form lower high" (wait for it to form a lower high);
  - "i still wait for breakout 2 min bar high to confirm me back side";
  - "even want to take capi, still have to wait for the V turn";
  - "don't fucking stupid buying every turn".

  The losses he puts down to entering before the trigger:
  - the front-side shorts of 2024-09-30: "I keep shorting front side lost a lot / because the stock did't capitulate";
  - the GPUS bottom buys of 2025-10-09, after which he restated Lance's "right side of the V".

  How a wait is written down (named trigger plus alert) is KR-0714, and the "too early" cases are KR-0713, both in [No_Trade_Conditions.md](No_Trade_Conditions.md).
- **Type:** practice (strong default, with the anticipation exceptions of KR-0316)
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on more than six dates from 2024-09-30 to 2025-10-09, including one live answer (AIIO, 10:26 ET). Originals S-20250924-015, R-20241001-014/015, R-20241113-004/005 and R-20250402-026/027 opened.
- **Applies when:** every setup with a defined trigger; **Does not apply / limits:** the variants in KR-0316.
- **Evidence:** EV-S-20250924-015-a, EV-R-20250109-014-a, EV-R-20250814-025-a, EV-R-20241119-008-a, EV-R-20241113-012-a, EV-R-20250402-026-a, EV-R-20241001-014-a, EV-R-20251010-025-a
- **Counterexamples / exceptions:** KR-0316 and CON-141.
- **Support timing:** decision-time accounts 3, after the fact 5, posted live 1, on 8 dates · **Period:** 2024-09-30 to 2025-10-09

### KR-0316 · Entering before the break: a documented variant with recognisable conditions
- **Statement:** Oliver sometimes enters before the trigger prints. Every documented case has at least one of four conditions:
  1. **A tight base with the stop one bar away:**
     - SES "the final short is 2.35 2 min bar high form so many bar the same high / i build position 2.34 expecting to break down 2.30 since it already bouncy and lower high";
     - PDD "should be long and risk prior bar low before breakout";
     - RGTI's "3 bar hold small range just above the breakout level".
  2. **An external driver already moving.** OGN and RGTI were shorted "very very earily and expect to breakdown ... far before the breakdown, but spy dropping so huge already", "so i got huge size".
  3. **A held order at the level:**
     - QBTS shorted at 4.19 under the 4.20 hold ask;
     - PONY "i even try to add 14.98 14.99 expecting to breakout 15.00 / normally strong stock, so easy to break whole number".
  4. **The last seconds before a break.** Reviewing his easy-money trades, he notes "好多時隻股票都係未break, 亦即係可以我買完後2秒先breakout" (often the stock has not broken yet, i.e., I buy and it breaks out two seconds later).

  Planning ahead is a different matter. "如果唔預期呢下, miss左就Gg" (if you do not anticipate this, once you miss it, it is game over; RZLV case 1) is about having the opening-drive scenario prepared, not about entering early.
- **Type:** discretionary judgement (exception to KR-0315)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — eight cases on seven dates from 2024-12-12 to 2025-07-16, all reviews. The four-condition grouping is the researcher's.
- **Applies when:** the stop can sit one bar or one tick away, or the market is already moving; **Does not apply / limits:**
  - Turns without a visible extreme: CON-206 and CON-208 in the capitulation entries.
  - PONY's 15.00 did not break at once ("15.00 meet the seller").
- **Evidence:** EV-R-20250107-027-a, EV-R-20250528-010-a, EV-R-20250717-031-a, EV-R-20250507-008-a, EV-R-20250507-012-a, EV-R-20241213-013-a, EV-R-20250508-011-a, EV-R-20241226-011-a, EV-R-20251005-063-a
- **Counterexamples / exceptions:** the losses from entering before the trigger in KR-0315; CON-141.
- **Support timing:** decision-time accounts 2, after the fact 7, posted live 0, on 8 dates · **Period:** 2024-12-12 to 2025-09-16

### KR-0317 · Speed: the best entry lasts seconds; lateness costs size, and a stretched move costs the trade
- **Statement:** He describes good entries as brief:
  - quoting Lance, "Best opp 可以比你買入既時間點, 係好撚短" (the best opportunity gives you a damn short time to buy);
  - NAK: "睇返tape 1.00 呢個位, 基本上就係得幾秒你可以買" (looking back at the tape at 1.00, you basically had only a few seconds to buy);
  - VKTX: "一break 就行左好遠 ... 睇多兩眼慢左就miss 左" (once it broke it ran far ... look twice, you are slow and it is missed);
  - "Im still too slow to change stock".

  The cost of lateness is graded:
  - **A few cents late means a smaller position:** ATYR "i only chase 1.14, so i didn't buy huge size , only 4800 share"; BYND "1.85 is the perfect spot ... but i chase 1.87 so i didn't have huge size".
  - **A stretched move means no entry:** KR-0712 in [No_Trade_Conditions.md](No_Trade_Conditions.md); KR-0803 in [Psychology.md](Psychology.md).
  - **A slow reaction after entry means the entry was probably wrong:** KR-0613 in [Risk_Management.md](Risk_Management.md).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated about sessions on five dates (2024-11-04, 2025-07-17, 2025-08-28, 2025-09-16, 2025-09-29), all in reviews written after the outcome; no in-session record. Originals R-20241105-005..007, R-20250718-031/032 and R-20250917-016/017 opened.
- **Applies when:** fast stocks and fresh breaks; **Does not apply / limits:** slow, tight names. RXRX was "又慢 ... 又無spread 又無slippage ... 唔需要快撚到錯過一秒個價就已經走撚錯" (slow ... no spread, no slippage ... you do not need to be so fast that missing one second means the price is gone).
- **Evidence:** EV-R-20250718-021-a, EV-R-20250718-031-a, EV-R-20241105-006-a, EV-R-20250829-004-a, EV-R-20250917-016-a, EV-R-20250930-016-a
- **Counterexamples / exceptions:** RXRX (EV-R-20250607-014-a), as above.
- **Support timing:** decision-time accounts 0, after the fact 6, posted live 0, on 5 dates · **Period:** 2024-11-04 to 2025-09-29

### 3. Entry mechanics

### KR-0318 · Order price: one tick through the level or one tick inside a held order; order type rarely stated
- **Statement:** The documented entry prices sit one tick beyond the trigger or one tick inside the defending order:
  - "1.51 long" for a 1.50 breakout;
  - AIIO "just long .96 / .97" over a 1.95 flat top, and 2.51 on the 2.50 open breakout ("By luck ... but this case I don't mind long .52");
  - NU "I short so near 14.58/14.59, stop 14.61" under the 14.60 premarket high;
  - QBTS 4.19 under the 4.20 hold ask;
  - GPUS "I short 0.5600 not 0.5500" after a 0.56 alert.

  Order types are stated rarely:
  - a resting limit: "I put ask 2.51 qubt short", after which it "一下spike 到2.54" (spiked to 2.54 at once);
  - resting orders at range edges: "just put bid on bottom and ask on top of the range";
  - a market order at the open (FUTU, 2024-12-09): "由於我立即mkt long, 佢都係比94.5 我, 所以我秒斬了" (since I went long at market immediately, it filled me at 94.5, so I cut it in a second). He added later that even at 94.5 the trade was positive EV.

  Whether he normally uses marketable limits, stop orders or hot keys is UNKNOWN.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — prices in his own trade accounts on seven dates; order types on three dates only.
- **Applies when:** level and tape entries; **Does not apply / limits:** bar-break entries rarely state the fill.
- **Evidence:** EV-S-20250927-014-a, EV-S-20250924-017-a, EV-S-20250928-005-a, EV-R-20241115-015-a, EV-R-20241213-013-a, EV-R-20251010-057-a, EV-R-20241120-014-a, EV-R-20250321-028-a, EV-R-20241210-013-a
- **Counterexamples / exceptions:** none found (searched Oliver's messages for ‘limit order’, "market order", "mkt", "hot key", "route", "stop order", "fill" and "execut").
- **Support timing:** decision-time accounts 5, after the fact 4, posted live 1, on 9 dates · **Period:** 2024-11-14 to 2025-10-09

### KR-0319 · Fills shape the entry: real breaks, short restrictions, slippage and late opens
- **Statement:** Oliver often reports that the fill, not the read, decided the trade.
  - **The real break can be the hardest moment to fill.** ZI: "so tough to fill share / second breakout, I can't get fill ... when it real breakdown day low, I can't fill any share"; most of the profit came "from the first breakdown".
  - **Short-side constraints.** "6.10 bouncy ball look good, but impossible to fill due to SSR mode ... not even small size.., cant fill at all" (SSR is the short-sale price restriction). "the short side, always keep can't fill, or CS no share to short some time" (CS is his broker).
  - **Slippage in fast names.** VSAT "I chase the short ... give me the low execute price ... and it spike 0.2-0.3 in 1 sec". MQ "all green print suddenly fill all my order and not only up 0.01 ... it always up 0.03-0.05". APLD "cant fill, and hit the lowest bid, then stop loss".
  - **At the open.** A broker that could not fill for a few seconds, and late NYSE opens (KR-0312).

  These explain his preference for liquid names, and for longs when size matters (KR-0602, KR-0606 and KR-0623 in [Risk_Management.md](Risk_Management.md); KR-0204 in [Stock_Selection.md](Stock_Selection.md)).
- **Type:** context-dependent (execution constraint)
- **Classification:** EXPLICIT · **Confidence:** HIGH — eight dates from 2024-11-05 to 2025-09-15, as reports of what happened rather than hindsight rules; originals for ZI (R-20241114-028..034) and ALTS (R-20250903-009..011) opened.
- **Applies when:** thin, fast, short-restricted or hard-to-borrow names; **Does not apply / limits:** liquid names. In NU he "可以輕鬆出入2萬股" (could easily get in and out of 20k shares) without slippage (EV-R-20241115-031-a).
- **Evidence:** EV-R-20241114-029-a, EV-R-20250903-009-a, EV-R-20250916-011-a, EV-R-20250212-004-a, EV-R-20241106-016-a, EV-R-20250416-004-a, EV-R-20241210-009-a, EV-R-20250226-017-a
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 1, after the fact 7, posted live 0, on 8 dates · **Period:** 2024-11-05 to 2025-09-15

### KR-0320 · The entry is placed where the stop can be closest
- **Statement:** Among valid entries he picks the one nearest its invalidation:
  - "So I find the lowest risk to trade" (XPEV, 2024-12-09);
  - NIO was taken because the "2min bar low just 0.01-0.02 below the entry price / then long it and trust the min bar low for stop";
  - AIIO "here short , only risk 0.02";
  - PONY "lower high near to 15.00 short again, risk 15.01".

  When the fill puts the proper stop too far away, he takes a quick profit, cuts size or passes. UPS: "quite bad fill so i take profit very fast". The stop rules are KR-0608 and KR-0612 in [Risk_Management.md](Risk_Management.md).
- **Type:** preference
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — five dates from 2024-12-09 to 2025-09-16; the XPEV and NIO originals opened.
- **Applies when:** choosing among entry points of one setup; **Does not apply / limits:** day-low stops for capitulation and daily setups are wider by design (KR-0609 in [Risk_Management.md](Risk_Management.md)).
- **Evidence:** EV-R-20241210-032-a, EV-R-20250605-007-a, EV-R-20250917-028-a, EV-R-20250508-024-a, EV-R-20250131-015-a
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 4, after the fact 1, posted live 0, on 5 dates · **Period:** 2024-12-09 to 2025-09-16

### KR-0321 · Starter size and adds: the first leg reflects confidence, and adds wait for the next trigger
- **Statement:** The first entry's size reflects his confidence at that moment, and the add comes on the next trigger.
  - **GPUS (2025-10-09):** "頭一隻leg 0.5000 因為我仲係岩岩比佢炸完有陰影下, 只玩左2萬股 ... 第二下加到5萬股" (the first leg at 0.5000 was only 20k shares because I still felt the shadow of having just been blown out ... the second time I added up to 50k).
  - **TLRY (2025-07-09):** "0.6200 開市後突破 i go huge / about 70k", then "第二次突破0.6200 買少一半, about 38k" (on the second break of 0.6200 I bought half as much).
  - **QSI:** he was ready "to crush and add full size", and held back when the bid held.
  - **CAN:** the knife-catch shows the reverse order, "buy buy buy , 唔對路, 減減減, 最後一野見對路又再加返" (not right, so reduce, reduce, reduce; when it finally looked right, added back).

  Adds in the trade's favour are KR-0614, test size KR-0603, and adding against the move KR-0615, all in [Risk_Management.md](Risk_Management.md).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — four sessions (2025-01-06, 2025-07-09, 2025-07-15, 2025-10-09), all review accounts; share counts are given for two.
- **Applies when:** setups that offer a second trigger; **Does not apply / limits:** no fixed starter fraction is stated.
- **Evidence:** EV-R-20251010-040-a, EV-R-20250710-019-a, EV-R-20250710-023-a, EV-R-20250107-041-a, EV-R-20250716-024-a
- **Counterexamples / exceptions:** full size on the first trigger is also documented: TLRY's first break; ATYR "I long huge size at bottom" (EV-R-20250916-008-a).
- **Support timing:** decision-time accounts 5, after the fact 0, posted live 0, on 4 dates · **Period:** 2025-01-06 to 2025-10-09

### KR-0322 · Re-entry needs a fresh trigger in the same thesis, not the old price
- **Statement:** After an exit he re-enters when the setup produces a new trigger in the same direction:
  - PONY "lower high near to 15.00 short again, risk 15.01";
  - WOLF "i long again this flat breakout";
  - PSKY "second short is to short breakdown again";
  - CPRI "then I try another 1min bar break around 20.8x area" after a failed first attempt;
  - MNSO and JBLU "short again" on later day-low breaks;
  - TLRY's second 0.62 break;
  - SES "0.82 唔對路就走哂, 再急跌去到0.80 再long" (got out completely when it was not right, then long again when it dropped sharply to 0.80);
  - after a flush, "let them pullback and bouncy ball ... then you can play short side again" (ELBM).

  Without a new structure he does not chase back:
  - WWR "didn't chase back";
  - NFE "4.3 去到2.5 都無彈過一次 ... 我真係唔想再2.5 追short" (from 4.3 to 2.5 without a single bounce ... I really did not want to chase the short again at 2.5).

  The waiting rule after a miss is KR-0720 in [No_Trade_Conditions.md](No_Trade_Conditions.md). Repeated entries in one-sided daily states are KR-0112 in [Market_Context.md](Market_Context.md).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — re-entries on eight separate dates in his own trade accounts; originals for SES (R-20250708-016/017) and TLRY (R-20250710-019..024) opened.
- **Applies when:** the thesis is intact and a new level, base or bar break forms; **Does not apply / limits:** a stop-out at the same level with no new structure, or an extended move.
- **Evidence:** EV-R-20250508-024-a, EV-R-20250522-025-a, EV-R-20250814-034-a, EV-R-20241115-006-a, EV-R-20240925-002-a, EV-R-20241031-007-a, EV-R-20250710-023-a, EV-R-20250708-016-a, EV-R-20251016-076-a, EV-R-20251021-046-a, EV-R-20250516-018-a
- **Counterexamples / exceptions:** UNCY "may be these two circle point I will consider chase long again given the weak pullback" (EV-R-20250611-012-a), where the "chase" is a fresh trigger after a weak pullback. The repeated ACHR shorts into strength were a mistake (KR-0615).
- **Support timing:** decision-time accounts 7, after the fact 4, posted live 0, on 11 dates · **Period:** 2024-09-24 to 2025-10-20

### 4. Entry logic by setup family

The table compares the default entry of each family. Each row condenses sections 9-12 of the linked setup entries, which carry the evidence. The grouping follows the five families named for this task plus the range scalp.

| Family | Setup entries | Default trigger | What he waits for first | Role of volume and tape | Typical timing | Open issues |
|---|---|---|---|---|---|---|
| Reversal at an extreme | [SET-CAPITULATION](Setups/SET-CAPITULATION.md), [-LONG](Setups/SET-CAPITULATION-LONG.md), [-SHORT](Setups/SET-CAPITULATION-SHORT.md), [SET-ANTI](Setups/SET-ANTI.md), [SET-BOUNCE-SHORT](Setups/SET-BOUNCE-SHORT.md), [SET-REVERSAL-PATTERN](Setups/SET-REVERSAL-PATTERN.md) | Bar break of the turn (1-minute bar low or high, 2-minute prior bar), or tape at the extreme; ANTI shorts the lower high or its breakdown; the bounce short sells into resistance or the lower high | The climax (price and volume x2), the right side of the V, the first lower high; for bounce shorts, a big up-move followed by a crash | Volume x2 is the signal to look and the condition for full size; tape is the earlier alternative to the bar break (KR-0302) | After the climax; the window lasts seconds; no clock rule | Top or bottom versus the turn (CON-206, CON-208); which x2 bar (CON-203) |
| Continuation break | [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md), [SET-BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md), [SET-DAY-LOW-BREAKDOWN](Setups/SET-DAY-LOW-BREAKDOWN.md), [SET-BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md), [-LONG](Setups/SET-BOUNCY-BALL-LONG.md), [-SHORT](Setups/SET-BOUNCY-BALL-SHORT.md), [SET-RANGE-AT-TOP-BREAKOUT](Setups/SET-RANGE-AT-TOP-BREAKOUT.md) | One tick through the level, or the prior-bar break once the base has formed; adds and re-entries on later breaks | A bias formed beforehand and a defined level; a base (bouncy ball or tight range) when the move into the level is stretched; the break rather than a touch | Volume on the break raises expected value (breakouts) or is mixed (breakdowns); a held ask that gives way or a big bid crushed | Premarket-level breaks at the open; range-at-top breakouts mostly after 10:30 | Inside the base or on the break (CON-231, CON-239); is volume required (CON-252, CON-240); base or chase (CON-230, CON-236) |
| Pullback and support | [SET-PULLBACK-LONG](Setups/SET-PULLBACK-LONG.md), [SET-SUPPORT-LONG](Setups/SET-SUPPORT-LONG.md) | Reclaim after a false breakdown of support; hold at a reference line with a 2-minute bar-low stop; break of the pullback high; tape-timed buys into a flush | A strong trend, a clear support area and the pullback's failure to break it | Buying tape is confirmation; for the knife-catch, tape reading is a prerequisite (CON-140) | The first pullback, mostly in the first hour | Fast versus weak pullback (CON-262) |
| Opening | [SET-OPENING-DRIVE](Setups/SET-OPENING-DRIVE.md), [SET-OPENING-DRIVE-FAILED](Setups/SET-OPENING-DRIVE-FAILED.md), [SET-OPENING-RANGE-BREAK](Setups/SET-OPENING-RANGE-BREAK.md) | Premarket level broken at 09:30 ("chase short fast"); the prior-bar break after a failed drive; the opening-range edge | Gap and premarket agreeing with the daily; the drive failing at a level; a clear range edge | Held bid or ask at the level (AIIO 2.50, Unity 25); volume rising on the range break | The first 5-30 minutes | The opening leg he often misses (CON-272); crash gap-downs (CON-273) |
| Multi-day | [SET-DAILY-OVEREXTENDED-TURN](Setups/SET-DAILY-OVEREXTENDED-TURN.md), [SET-MULTIDAY-BREAKOUT](Setups/SET-MULTIDAY-BREAKOUT.md), [SET-SECOND-DAY-PLAY](Setups/SET-SECOND-DAY-PLAY.md) | The intraday break of the daily or Day-1 level, a failed opening drive or a bar break in the new direction; alerts at the level | The daily turn (first break of the prior daily bar low), or Day 2's behaviour at the Day-1 levels | A 1-minute bar break "with high vol"; Day-1 volume as background | At the open for gap cases; whenever the alert fires for multi-day levels | Day 1 or Day 2 as attack day (CON-102 in [Market_Context.md](Market_Context.md)) |
| Range | [SET-RANGE-SCALP](Setups/SET-RANGE-SCALP.md) | Resting orders at both edges | A visible range with both edges | None documented | After the opening move, or in the afternoon | Low-grade fallback or deliberate income (CON-277) |

### KR-0323 · Each family has its own default trigger and its own reason to wait
- **Statement:** Across the families:
  - **Reversals** wait for evidence that the move has ended (x2 volume, a turn bar, a lower high), then enter on the first sign of the new direction.
  - **Continuation breaks** enter on the break itself. They wait only when the move into the level is already stretched, and then a base is required first.
  - **Pullbacks** enter at support once the pullback fails to break it, or on the break of the pullback high.
  - **Opening setups** act on premarket levels within minutes.
  - **Multi-day setups** put alerts on the daily level and enter when the intraday break comes, at any time of day.

  The common thread is a named level or bar with the stop at that structure (KR-0608 in [Risk_Management.md](Risk_Management.md)).
- **Type:** practice (structural finding)
- **Classification:** INFERRED · **Confidence:** MEDIUM — a summary of sections 11-12 of the 22 setup entries, each with its own evidence. The family grouping is the researcher's.
- **Applies when:** comparing entries across setups; **Does not apply / limits:** setups combine (for example a daily turn entered through a failed opening drive), so a trade can carry two families' logic.
- **Evidence:** EV-R-20241114-036-a, EV-R-20250402-018-a, EV-R-20250718-035-a, EV-R-20250122-036-a, EV-S-20250924-015-a, EV-R-20250416-009-a, EV-R-20250117-005-a, EV-R-20241115-017-a, EV-R-20250131-008-a, EV-R-20250607-016-a, EV-R-20240826-007-a, EV-R-20250321-028-a
- **Counterexamples / exceptions:** within-family variants are listed in the table's last column.
- **Support timing:** decision-time accounts 4, after the fact 8, posted live 1, on 12 dates · **Period:** 2024-08-23 to 2025-09-24

### 5. From observation to action at entry

### KR-0324 · The entry chain: plan, structure, trigger, size, execution, immediate check
- **Statement:** Rebuilt from his worked examples, a documented entry runs in six steps:
  1. **A plan written before the move:** the stock, the level, the scenario and the trigger, usually with an alert. Examples: "if xxx, then xxx" (KR-0714 in [No_Trade_Conditions.md](No_Trade_Conditions.md)); "i wait CAN if it can form bouncy ball at near 0.98, then i would take breakout long, this is my pre market ideal plan".
  2. **Structure forms at the level:** a base, a turn bar, a lower high, a failed breakdown or a climax bar.
  3. **The trigger prints:** a level break, bar break, tape event or fill at the level (KR-0301).
  4. **Size is set at that moment** from grade and confirmation: volume, tape and index (KR-0304, KR-0306; KR-0600 and KR-0624 in [Risk_Management.md](Risk_Management.md)).
  5. **Execution:** the price one tick through or inside (KR-0318), the stop at the trigger structure (KR-0608), the entry with the closest stop (KR-0320).
  6. **Immediate check:** the move should come at once, or he cuts or reduces (KR-0613). If price contradicts the plan, the plan yields (KR-0308).

  Four worked chains:
  - **HIVE, 2025-10-20:** news and daily, then a short bias, then the 6.12 premarket support, then the short of the break at 6.10. With no tape confirmation, he shorted only 5k.
  - **AIIO, 2025-09-26:** the gap-up list, then a flat line, then the premarket hold ask at 2.50, then the open breakout, long at 2.51.
  - **SERV, 2025-02-14:** the plan was a base near 14 and then a short. It broke without a base, so he let it go. Later the flush held and he went "long very aggressively for the break 13.30".
  - **QBTS, 2024-12-12:** a bounce into a hold ask, a short at 4.19, the expected push failed, and he joined the attack on 4.20.
- **Type:** practice (structural finding)
- **Classification:** INFERRED · **Confidence:** MEDIUM — the step order is consistent across the four worked chains and his written checklists (APLS, 2024-09-20; the pullback sequence, 2025-01-16; the RXRX playbook, 2025-06-06). Oliver never writes the chain as one list.
- **Applies when:** planned entries; **Does not apply / limits:** impulsive entries (KR-0300 counterexamples) and pure range scalps skip step 2.
- **Evidence:** EV-R-20250716-005-a, EV-R-20240922-001-b, EV-R-20250117-005-a, EV-R-20250607-016-a, EV-R-20251021-031-a, EV-S-20250926-009-a, EV-R-20250928-010-a, EV-R-20250218-006-a, EV-R-20250218-012-a, EV-R-20250218-018-a, EV-R-20241213-013-a, EV-R-20241213-026-a
- **Counterexamples / exceptions:** SMR "沖左入去" (rushed in; EV-R-20250128-012-a).
- **Support timing:** decision-time accounts 5, after the fact 7, posted live 1, on 8 dates · **Period:** 2024-09-20 to 2025-10-20

### KR-0325 · Stages 6 to 9 of the candidate hierarchy, revised for entries
- **Statement:** The candidate order (6 setup recognition, 7 confirmation, 8 risk assessment, 9 execution) fits the entry evidence with three changes.
  - **(a) Confirmation splits into three parts.**
    - Pre-trigger qualification (the climax volume, the base, the lower high) belongs to setup recognition, because without it the setup does not yet exist (KR-0713).
    - The trigger itself is the act of confirmation and coincides with execution.
    - Post-entry validation belongs to trade management: momentum at once, tape after entry, "this telling you : Hold it" (KR-0613).
  - **(b) Risk assessment is not a later, separate step.** The trigger structure defines the stop (KR-0608). The stop distance decides whether the entry is affordable before the order goes in (KR-0612, KR-0320). Size is set in the same moment from the strength of confirmation (KR-0624). Once the plan is in place, stages 7 to 9 are one decision.
  - **(c) Waiting is a stage outcome, not a failure.** At stage 6 the documented output is often ‘named trigger plus alert, then switch stock’ (KR-0714).

  Proposed order for the entry part:
  1. 6, plan and level (if-then, alert);
  2. 6a, structure forms;
  3. 7-9, trigger, stop and size, and execution, as one decision;
  4. 10, immediate validation.

  An override path from live price and tape stays open throughout (KR-0308).
- **Type:** discretionary judgement (framework proposal)
- **Classification:** INFERRED · **Confidence:** MEDIUM — each change rests on principles above or on Risk_Management principles with their own evidence; the restructuring itself is the researcher's.
- **Applies when:** building the Decision_Hierarchy (task P5-DH); **Does not apply / limits:** stages 1-5 and 10-12 are outside this document.
- **Evidence:** EV-R-20250718-035-a, EV-R-20250607-020-a, EV-R-20250605-007-a, EV-R-20250131-015-a, EV-S-20251014-013-a, EV-R-20250402-024-a, EV-R-20250312-002-a, EV-R-20251016-008-a
- **Counterexamples / exceptions:** the anticipation variants (KR-0316), where execution comes before the trigger prints.
- **Support timing:** decision-time accounts 4, after the fact 4, posted live 0, on 8 dates · **Period:** 2025-01-30 to 2025-10-15

## Contradictions

### CON-140 · Tape as a prerequisite versus the bar break as a substitute
- **Position A:** tape is a skill required before some entries. "接飛刀前, 你要知道本身隻野係強 ... 你要知道咩位係明確support ... 你要知道盤點打" (before catching a falling knife you must know the stock is strong ... which level is clear support ... how to read and play the order book; CAN, 2025-07-15). The OPEN knife-catch starts with spotting "一個seller 用緊同一個ECN 不斷壓個ask 落黎" (one seller using the same ECN to keep pressing the ask down). EV-R-20250716-025-a, EV-R-20250716-036-a
- **Position B:** those who cannot read tape can enter on the 1-minute bar break (2024-11-13, 2025-10-29). EV-R-20241114-036-a, EV-R-20241114-048-a, EV-R-20251030-005-a
- **Related:** a student asked whether tape confirmation is needed before a premarket-range breakdown short (EV-S-20250105-020-a), and no answer is in the archive. HIVE shows a breakdown short taken without tape, at small size (EV-R-20251021-031-a).
- **Possible explanation:** a setup difference.
  - Buying into a falling flush at support, before any turn bar exists, has no bar trigger, so tape is the only timing tool.
  - After a capitulation the turn bar exists, so the bar break can stand in.
  - For breakdowns the level is the trigger and tape sets size.

  Oliver supplies part of the basis: the bar entry is for those who do not read tape, and it comes later, when the bottom is probably already in or very near (EV-R-20251030-005-a). The full three-way split is researcher inference.
- **Status:** EXPLAINED (skill level and setup difference; LOW confidence in the full split).

### CON-141 · Wait for the break versus enter before it
- **Position A:** wait for the trigger (KR-0315): "after the breakout"; "don't fucking stupid buying every turn"; the front-side losses of 2024-09-30. EV-S-20250924-015-a, EV-R-20250402-026-a, EV-R-20241001-014-a
- **Position B:** enter before it (KR-0316): SES "i build position 2.34 expecting to break down"; OGN and RGTI "very very earily"; PONY at 14.98-14.99; PDD "risk prior bar low before breakout". EV-R-20250107-027-a, EV-R-20250507-008-a, EV-R-20250508-011-a, EV-R-20250528-010-a
- **Setup-level versions:** CON-206 and CON-208 (capitulation tops and bottoms), CON-231 (bouncy ball), CON-239 (breakdown).
- **Possible explanation:**
  - Position A covers turns and stretched moves where the extreme is not yet in.
  - Position B covers bases and held levels where the stop is one bar or one tick away, or where the index is already moving.
  - The deciding variable looks like how close and how clear the invalidation is, not the setup name.

  Oliver never states this. The early-entry cases are all reviews of trades that worked or nearly worked, so selection bias is possible.
- **Status:** OPEN.
- **Later evidence:** still open. Early entries (resting bid, starter lots, short at the open) and waiting for reclaim or bounce both recur. He says a clean chart makes him enter as early as possible; no boundary covers all cases. EV-R-20251204-022-a, EV-R-20260325-019-a, EV-R-20260311-006-a, EV-S-20260529-010-a

### CON-142 · A 1-minute or a 2-minute trigger bar
- **Position A:** "1min bar low break is the best timing" and "1 min bar low break as entry" (2024-11-12 and 2024-11-13); "for the long side, i like to use 1 min bar" (2025-05-21). EV-R-20241113-004-a, EV-R-20241114-036-a, EV-R-20250522-037-a
- **Position B:** 2-minute bars as entry triggers and confirmation: OKLO "wait for breakout 2 min bar high to confirm" (2024-11-18), CORT (2025-04-01), WULF (2025-07-07), KDP (2025-08-27). EV-R-20241119-008-a, EV-R-20250402-018-a, EV-R-20250708-014-a, EV-R-20250828-008-a
- **Possible explanation:** either of two, and neither is stated:
  - **speed:** the 1-minute bar for fast turns and the opening bar, the 2-minute bar for bases and slower confirmation;
  - **evolution:** 1-minute mentions fall from 11 in 2024-H2 to 5 in 2025-H2, while 2-minute mentions stay higher (18, 17, 10).

  CON-041 in [Risk_Management.md](Risk_Management.md) asks the same question for trailing stops.
- **Status:** OPEN.
- **Later evidence:** still open. Later entries use both: the break of a 1-minute prior bar high on IBM, a 2-minute prior bar high on IBRX. He states no rule for choosing. EV-R-20260424-010-a, EV-R-20260325-032-a

## Open questions and evidence gaps

1. **Order types and routing.** They are stated for three trades only (KR-0318). Whether marketable limits, stop orders or hot keys are his normal practice is UNKNOWN.
2. **Premarket execution.** None is documented (KR-0311). Whether he ever trades the premarket move itself, as the missed QBTS case suggests, is UNKNOWN.
3. **Recognising a held order.** The only stated cue is "10 times vol than average" (KR-0310). The video on "hold bid, refresh ecn, hunt order" he proposed on 2024-12-14 is not in the archive. See `08_Intermediate/Synthesis/P5-ENTRY/escalations.md` (ESC-DB-S-02-01).
4. **Telling the final x2 volume bar from an earlier one** (CON-203) and **when anticipation is acceptable** (CON-141): no rule is stated.
5. **The 1- or 2-minute trigger bar** (CON-142): the reason for the choice is not stated.
6. **Entry times are thin.** Only 33 of 288 taken trades have a recorded time, so performance by time of day cannot be assessed (KR-0313).
7. **Tape confirmation before premarket-range breakdowns.** The student question of 2025-01-05 (EV-S-20250105-020-a) has no answer in the archive. ESC-TB-S-2025-01-a-03 remains UNRESOLVED (another tape question deferred to a monthly review that does not appear).
8. **No starter fraction is stated** (KR-0321). Size at entry depends on grade, confirmation and recent results, and the rules for these are in [Risk_Management.md](Risk_Management.md).
9. **Selection bias.** The cases that illustrate early entries, re-entries and overrides come from reviews he chose to write. The archive records few failed versions of the same tactics.

<!-- later-evidence:start topic -->
## Later evidence (December 2025 to June 2026)

The rules above were frozen on evidence up to 30 November 2025. They were compared with the later months through the 60 master rules ([Holdout_Rule_Check.md](../06_Validation/Holdout_Rule_Check.md)); a rule that is not listed here gained nothing new. New rules: [Later_Evidence.md](Later_Evidence.md), [Support_After_a_Fall.md](Support_After_a_Fall.md).

| Rules here | What the later months add | Source |
|---|---|---|
| KR-0311 | **Through KR-0035.** Prepared plans can be two-sided (long above, short below a range). A watchlist sheet also carries a market view and a day-level risk grade. | EV-R-20251205-047-a, EV-R-20260130-008-a, EV-R-20260310-010-a, EV-R-20260310-014-a |
| KR-0306 | **Through KR-0041.** When the index breaks down intraday and on the daily together, he turns the stock search to names that can be shorted on a breakdown. | EV-R-20260213-009-a, EV-S-20260607-003-a |
| KR-0313, KR-0314 | **Through KR-0042.** He describes trading from 9:00 to 2:00 (HKT evening onwards), regrets resting before an 11:52 setup, and reviews many midday and afternoon breakdowns. No 10:30 scan appears. | EV-R-20260130-012-a, EV-R-20260226-004-a, EV-S-20260320-068-a, EV-R-20251223-004-a |
| KR-0323, KR-0325 | **Through KR-0046.** Proper consolidation is judged on time (back to the 10/20 EMA) and tightness. A daily backside needs a real break of the prior daily bar low. | EV-R-20260319-006-a, EV-S-20260319-056-a, EV-R-20260106-002-a, EV-R-20251212-004-a |
| KR-0304 | **Through KR-0047.** The climax is also read on price (bar about double) and distance from the EMA. News-driven capitulation is a hard mode. A very large company may qualify on over-extension alone. | EV-R-20260113-025-a, EV-R-20260312-004-a, EV-R-20260325-015-a, EV-R-20260414-002-a |
| KR-0315, KR-0301, KR-0323 | **Through KR-0055.** Some entries use no price trigger: starter lots caught into a flush, and a short at the opening bell on a prepared expectation. | EV-R-20260311-009-a, EV-R-20260424-010-a, EV-R-20260325-019-a, EV-R-20260113-021-a |
| KR-0316 | **Through KR-0056.** More variants: starter lots in a measured-move area, a short at the open on habit, an early equal-high break ahead of the day-1 high. On a clean, hard-to-fill chart he enters early. | EV-R-20260109-008-a, EV-R-20260306-010-a, EV-S-20260529-010-a, EV-R-20260325-021-a |
| KR-0320 | **Through KR-0059.** A large potential reward justifies the wider day-low stop over a tighter bar stop, and a small starter size can replace a stop altogether. | EV-R-20260306-010-a, EV-R-20260306-013-a, EV-S-20251220-009-a, EV-R-20260321-008-a |
| KR-0304, KR-0306, KR-0302, KR-0309, KR-0310 | **Through KR-0061.** He often enters only when he can watch the book. A held-ask break he had watched premarket can itself be the trigger for huge size. | EV-R-20260321-004-a, EV-R-20260424-012-a, EV-R-20260325-040-a, EV-S-20260127-002-a |
| KR-0317, KR-0318, KR-0319, KR-0311, KR-0312 | **Through KR-0062.** When the book is very lopsided, an order at the level will not fill, so he wants to be positioned before the break. | EV-R-20251217-035-a, EV-S-20260529-001-a, EV-S-20260131-028-b, EV-R-20251203-005-a |
| KR-0321 | **Through KR-0063.** In a flush he planned starter lots, a second lot lower with no new trigger, then adds only on the turn, the largest last. Add-backs are also made on pullbacks. | EV-R-20260312-021-a, EV-R-20260113-038-a, EV-R-20260310-018-a, EV-R-20260325-025-a |

Contradictions logged here, by June 2026: CON-141 still open, CON-142 still open. Each block above has the details.
<!-- later-evidence:end topic -->

## Related documents

- Setup entries: [Setup_Encyclopedia.md](Setup_Encyclopedia.md) and [Setups/](Setups/) (sections 9-12 of each entry).
- [Setup_Taxonomy.md](Setup_Taxonomy.md) for MOD-BAR-BREAK-TRIGGER and MOD-ALERT-PLAN.
- [Risk_Management.md](Risk_Management.md): stops at the trigger structure (KR-0608, KR-0612), time stop (KR-0613), adds (KR-0614, KR-0615), test size (KR-0603), confirmation and aggressiveness (KR-0624), chasing (KR-0629).
- [Market_Context.md](Market_Context.md): the daily bias (KR-0110, KR-0126), the index (KR-0106, KR-0107), time of day (KR-0123), VWAP and EMAs (KR-0124), context as gate and dial (KR-0128).
- [No_Trade_Conditions.md](No_Trade_Conditions.md): too late (KR-0712), too early (KR-0713), waiting with alerts (KR-0714), opening minutes (KR-0715), after a miss (KR-0720).
- [Psychology.md](Psychology.md): no chart, no trade (KR-0801), not chasing (KR-0803), if-then planning (KR-0813), CON-061 on chasing.
- [Stock_Selection.md](Stock_Selection.md): liquidity (KR-0204), premarket watchlist (KR-0221, KR-0222).
- [Exit_Logic.md](Exit_Logic.md): exits (in preparation).
- Working notes: `08_Intermediate/Synthesis/P5-ENTRY/notes.md`.
