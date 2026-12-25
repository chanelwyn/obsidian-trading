---
title: Market Context
type: methodology
status: final
version: 1.0
phase: 5
task_id: P5-CTX
generated_by: methodology-researcher
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, methodology]
---
# Market Context

## Purpose and scope

This document reconstructs how Oliver reads the environment around a trade: the market regime and sentiment, the daily chart, the premarket and intraday context, and the relationship between timeframes. It covers stages 1 (market environment), 3 (higher-timeframe thesis) and 4 (intraday context) of the candidate hierarchy in `00_Control/BRIEF_REQUIREMENTS.md`, and tests where those stages sit in his decisions.

Out of scope (linked, not written here): which tickers reach the watchlist ([Stock_Selection.md](Stock_Selection.md)), triggers and confirmation ([Entry_Logic.md](Entry_Logic.md)), targets and exits ([Exit_Logic.md](Exit_Logic.md)), and size, stops and loss limits ([Risk_Management.md](Risk_Management.md)).

Evidence base: training period only (US Eastern trading dates before 2025-12-01). The work started from `topic_context.tsv` (596 evidence records: 558 by Oliver, 38 by students) and was widened by searches of the original messages. Every principle was checked against the original message text in `01_Data/Messages.jsonl`, with neighbouring messages read for context. Several extraction summaries were corrected on the way; the corrections are listed in `08_Intermediate/Synthesis/P5-CTX/notes.md`.

How to read the principle blocks:

- **Type** is one of: mandatory condition, optional confirmation, preference, disqualifier, exception, context-dependent, discretionary judgement, practice.
- **Support timing** counts the cited supporting evidence by the extraction's temporal class. *Decision-time accounts* (`PRE_DECISION`, `DURING_EXECUTION`) describe what Oliver knew or did at the time, but most were written after the session. *After the fact* means `RETROSPECTIVE` or `POST_OUTCOME`. *Posted live* means the message itself was posted in the premarket or regular session of the trading day. The lines are computed by `07_Scripts/fill_support_timing.py`.
- **Period** is the first and last trading date of the supporting evidence.
- Cantonese is quoted as written, with an English gloss. "lance" is an educator Oliver studies and quotes; rules attributed to him are marked as such.
- None of the principles depends on reading a chart alone. Chart IDs are the images attached to the cited messages and illustrate them.
- This is a description of a documented method, not advice.

## Summary

- Context sets the bias, the size and the patience; it rarely supplies the trigger. In Oliver's stated chain the daily chart comes first ("daily > pre market"), then the premarket, then the opening range; entries come from intraday price action and tape (KR-0110, KR-0128).
- Adapting to the regime is an explicit, repeated lesson ("Adapt the Market is Fucking important"; no method "走天涯", works everywhere). He reads the regime from what the movers do, such as every gap-down stock driving up at the open or bouncy-ball shorts failing, more than from index levels (KR-0100, KR-0101).
- His long/short balance moved with the regime. In 2024 he described himself as short-biased. From October 2024 he pushed himself towards long breakouts, and by July 2025 he warned that insisting on shorting ‘would really hurt’. Taken trades moved from 18 of 23 short (2024-Q3) to 29 of 46 long (2025-Q3) (KR-0102).
- The earnings cycle sets the menu. Earnings season brings fresh-news gap plays. Outside it come second-day and daily over-extended plays, and the weeks before earnings are "boring" and call for patience. Hot, theme-driven markets bring waves of daily capitulations (KR-0103, KR-0104).
- He grades each session by its opportunity set (A day, C grade, "protect"). On thin days he trades less and smaller, and over-trading a boring day is a named mistake (KR-0105).
- He uses the index situationally: it appears on at least 14 of 187 review dates. It acts as a timing and veto filter (waiting for a SPY red bar, covering at the SPY turn) and a sector leader acts as the index on theme days. On panic days the index becomes the main factor (KR-0106 to KR-0108).
- The daily state sets the direction:
  - the first break of the prior daily bar low after an over-extension marks the "back side";
  - where a gap opens relative to daily support matters;
  - a same-direction gap on an over-extended stock reads as exhaustion rather than continuation;
  - room to the next daily level sets the expected value (KR-0111 to KR-0116).
- The same daily level is read in opposite directions for strong and weak stocks, and the day count (day 1, 2, 3) changes the play (KR-0117, KR-0118).
- When daily and intraday disagree, the documented response is to wait (an alert near the level, switch stocks) or to accept the intraday verdict. Chasing a daily thesis against the open produced his self-described worst trade on CRML (KR-0126, CON-102).
- The candidate hierarchy needs two changes. The daily thesis (stage 3) feeds stock selection (stage 2) rather than following it. The index check (stage 1) comes back at execution as a timing filter (KR-0129).

## Principles

### A. Market regime and sentiment

### KR-0100 · Adapt to the current market; no single playbook works in every regime
- **Statement:** Oliver repeatedly says that the market changes (monthly, even daily), that no single strategy works for ever, and that a trader must feel the market's overall strength or weakness and adjust the playbook to it. In November 2025 he extended this to switching playbooks altogether ("different environment, different playbook provide better EV").
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — direct statements on six separate dates from October 2024 to November 2025, opened in the original text.
- **Applies when:** a standing review habit, always; **Does not apply / limits:** it says that he adapts, not how he measures the regime (see KR-0101). These are retrospective lessons rather than pre-session rules. Quotes: "穩定性唔係依靠一個策略走天涯" (consistency does not come from one strategy that works everywhere, R-20241029-021); "the market and edge changing every day" (R-20250903-013).
- **Evidence:** EV-R-20241029-002-a, EV-R-20241029-021-a, EV-R-20250208-024-a, EV-R-20250208-034-a, EV-R-20250903-012-a, EV-R-20251125-009-a, EV-R-20251125-010-a, EV-R-20251125-022-a, EV-R-20251125-023-a
- **Counterexamples / exceptions:** EV-R-20241024-025-a (October 2024: "I won't change my method so much". Adapting then meant adding long-side awareness, not replacing the method). No statement rejecting adaptation was found in the 596-record context slice.
- **Support timing:** decision-time accounts 0, after the fact 9, posted live 0, on 4 dates · **Period:** 2024-10-28 to 2025-11-24

### KR-0101 · Read the regime from what the day's movers actually do
- **Statement:** The regime evidence Oliver cites is behavioural:
  - how the gap list behaves at the open ("all gap down stock, opening drive up and up trend"; "no one stock keep dropping from the gap down list");
  - whether bouncy-ball shorts are failing;
  - the balance of gap-ups and gap-downs;
  - many stocks grinding up "45度" (at 45 degrees);
  - whether anything runs on the Trade Ideas strong/weak list;
  - whether sub-$1 runners still appear.
- **Type:** practice (discretionary judgement)
- **Classification:** EXPLICIT · **Confidence:** HIGH — the same kind of reading is stated on seven separate dates (November 2024 to September 2025).
- **Applies when:** forming the regime view, in reviews and from the premarket gapper list; **Does not apply / limits:** no thresholds are given; for example, how many failed bouncy balls make a "strong market" is UNKNOWN. Most readings are made after the fact, and he says premarket cannot tell which stocks will run (EV-R-20250710-010-a).
- **Evidence:** EV-R-20241106-001-a, EV-R-20241120-003-a, EV-R-20250208-031-a, EV-R-20250211-006-a, EV-R-20250605-031-a, EV-R-20250626-004-a, EV-R-20250710-009-a, EV-R-20250904-009-a
- **Counterexamples / exceptions:** EV-R-20250710-045-a (he also circles SPY pullback phases as the times when "short will become easier", which is an index-based marker).
- **Support timing:** decision-time accounts 0, after the fact 8, posted live 0, on 8 dates · **Period:** 2024-11-05 to 2025-09-03

### KR-0102 · The long/short balance follows the regime
- **Statement:**
  - **October 2024:** he found himself "如此short bias" (so short-biased) because his premarket and opening candidates were mostly shorts; he said he had preferred shorts because "跌落去通常都快D 同有力D" (drops are usually faster and stronger). After missing the first-hour breakout longs, he told himself "盡量唔好80% short 20% long" (try not to be 80% short, 20% long).
  - **May and September 2025:** he repeated the push towards long breakouts.
  - **July 2025:** insisting on being a short seller in that market "會好kick" (would really hurt). He called it "the long, capi opp market" and expected a later return to a "breakdown, bounce short market".
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on at least eight dates, and his documented trades move the same way.
- **Observed:** taken trades by direction (extracted trades with status `taken`, training period, n = 288). Reviewed trades are Oliver's own selection, and direction is as extracted. Remaining trades in each quarter are unclear or both-sided.

  | Quarter | Taken trades | Short | Long |
  |---|---|---|---|
  | 2024-Q3 | 26 | 20 | 4 |
  | 2024-Q4 | 73 | 41 | 26 |
  | 2025-Q1 | 68 | 28 | 35 |
  | 2025-Q2 | 38 | 14 | 23 |
  | 2025-Q3 | 46 | 14 | 29 |
  | 2025-Q4 (October to November) | 29 | 12 | 16 |

- **Applies when:** deciding which side to scan for and how ready to be for longs; **Does not apply / limits:** this is a shift in balance, not an abandonment of shorts. In February 2025 a bearish day was still "my cup of tea" (EV-R-20250222-012-a).
- **Evidence:** EV-R-20241017-004-a, EV-R-20241024-003-a, EV-R-20241024-005-a, EV-R-20241029-012-a, EV-R-20250528-022-a, EV-R-20250710-016-a, EV-R-20250710-048-a, EV-R-20250912-002-a
- **Counterexamples / exceptions:** EV-R-20241024-025-a ("I won't change my method so much", a reminder only); EV-R-20241111-033-a (a month later he still "can't make great profit from long setup"); EV-R-20250222-012-a.
- **Support timing:** decision-time accounts 0, after the fact 8, posted live 0, on 6 dates · **Period:** 2024-10-16 to 2025-09-11

### KR-0103 · The earnings cycle changes the setup menu
- **Statement:**
  - **In earnings season:** fresh-news gaps produce "the perfect pattern ... again and again". In October 2024 he also kept an earnings-season mindset: he asks himself how big the chance is of an opening drive up after an earnings gap-down in a bull market, and of an opening drive down (profit taking) after an earnings gap-up when the market has just fallen hard. He gives no answer or probability.
  - **Outside it:** "non earnning season -> more second day play, more daily over extended play, less fresh day bouncy ball play".
  - **Just before the next earnings season:** "Every period just before next earning season is fucking boring". He needs a real news catalyst to trade at all, and otherwise waits.
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — consistent statements on five dates (September 2024, October 2024, June 2025 twice, October 2025).
- **Applies when:** choosing which setups to expect and how patient to be; **Does not apply / limits:** the news cycle, not only earnings, supplies catalysts. In July and August 2025 "everyday fresh news have good stuffs" (EV-R-20250904-009-a). Calendar dates of earnings seasons are not given in the archive.
- **Evidence:** EV-R-20240914-014-a, EV-R-20240914-017-a, EV-R-20241024-012-a, EV-R-20250614-009-a, EV-R-20250626-006-a, EV-R-20250626-008-a, EV-R-20251101-021-a
- **Counterexamples / exceptions:** EV-R-20250904-009-a (two months of good news-driven stocks outside the earnings peaks).
- **Support timing:** decision-time accounts 0, after the fact 7, posted live 0, on 5 dates · **Period:** 2024-09-13 to 2025-10-31

### KR-0104 · Hot, theme-driven markets bring waves of daily capitulations
- **Statement:** When the market is hot (the election rally, AI, bitcoin and quantum themes), small caps react violently to theme news. Oliver says "只要個市場一hot, 就會又有堆daily capi" (whenever the market gets hot, a batch of daily capitulations appears again) and that they "每次都係會返家鄉" (each time go back home). In October 2025 he called it "the capi era": "the recent market very reward capitulation long playbook".
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — four dates, all retrospective, and none says how "hot" is measured.
- **Applies when:** expecting daily over-extended up-moves and their turns, or capitulation flushes to buy; **Does not apply / limits:** which side he takes (short the turn of an up-capitulation, or buy a flush down) is a setup question (see the setup encyclopedia produced by the taxonomy task).
- **Evidence:** EV-R-20241113-033-a, EV-R-20250710-046-a, EV-R-20250926-004-a, EV-R-20251005-013-a, EV-R-20251015-018-a
- **Counterexamples / exceptions:** EV-R-20241113-033-a also notes that the election-driven capitulations were "有少少變形" (a bit deformed) compared with the earlier no-news capitulations. A hot market changes the pattern's shape, not only its frequency.
- **Support timing:** decision-time accounts 0, after the fact 5, posted live 1, on 5 dates · **Period:** 2024-11-12 to 2025-10-14

### KR-0105 · The opportunity set grades the day and sets aggression
- **Statement:** Oliver grades the session from what is on offer:
  - "today pre market is C grade";
  - "the day i want to attack considering the pre market gapper";
  - "today is easy ... because so many gapper";
  - "以opp set 去計係A day" (counted by opportunity set, an A day).

  On thin days he plays safe: smaller size ("無機會時咪收細D", when there is no opportunity, just go smaller), a lower daily max stop (C), "protect protect protect", or stepping away until news or earnings return. On thin days "打和或贏少少已經好好" (breaking even or winning a little is already good).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — 37 ‘boring / no opportunity’ lines by Oliver between 2024-08-30 and 2025-11-10, and explicit day grades on at least five dates.
- **Applies when:** premarket planning and intraday when the list is thin; **Does not apply / limits:** a C-grade premarket can still turn into a good day through intraday scanners (EV-R-20250603-002-a). Size numbers and loss caps are in [Risk_Management.md](Risk_Management.md) (KR-0617, KR-0620, KR-0627).
- **Evidence:** EV-R-20240913-001-a, EV-R-20240916-003-a, EV-R-20241105-008-a, EV-R-20241106-001-a, EV-R-20250219-001-a, EV-R-20250222-006-a, EV-R-20250501-006-a, EV-R-20250501-007-a, EV-R-20250603-002-a, EV-R-20250614-008-a, EV-R-20250709-013-a, EV-R-20251028-001-a, EV-R-20251111-016-a
- **Counterexamples / exceptions:** EV-S-20250708-003-a (a "so boring" day on which he still showed three trades at meaningful size); EV-R-20241015-002-a (switched off around 11:00 for lack of opportunity, after which two easy trades appeared); EV-R-20250517-005-a (he over-traded a boring, laggy day: the rule broken, and named as a mistake).
- **Support timing:** decision-time accounts 2, after the fact 11, posted live 0, on 11 dates · **Period:** 2024-09-12 to 2025-11-10

### KR-0106 · The index is a situational timing and veto filter
- **Statement:** Oliver mentions SPY, QQQ or "大市" (the broad market) on a minority of review dates, mostly when the index moves sharply. When he does, he uses it at the moment of entry:
  - he waited until "spy 真係出red bar" (SPY really printed a red bar) before shorting over-extended AI names;
  - SPY breaking its opening-range high argued against shorting;
  - with "spy dropping so huge" he shorted OGN and RGTI ‘very very early’, "far before the breakdown", and "got huge size";
  - he took profit and turned long on RGTI at 9.20 because "9.2 is the daily support" and "that moment spy turn";
  - a BEKE breakout was judged unlikely because it would "need whole market to run up again".
- **Type:** optional confirmation (context-dependent)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — explicit on six separate dates, but situational. A search for spy, qqq, iwm, 大市, nasdaq and index finds mentions on at least 14 of the 187 ET dates with Oliver posts (a lower bound, because mentions attached directly to Chinese characters are missed). Whether he checks the index every day is UNKNOWN.
- **Applies when:** sharp index moves and market-driven names; **Does not apply / limits:** not documented for low-float, news-driven single-stock plays.
- **Evidence:** EV-R-20241008-023-a, EV-R-20241022-022-a, EV-R-20250123-028-a, EV-R-20250123-029-a, EV-R-20250128-005-a, EV-R-20250501-038-a, EV-R-20250507-007-a, EV-R-20250507-008-a, EV-R-20250507-012-a, EV-R-20250507-014-a, EV-R-20250507-017-a · **Charts:** IMG-5ebda1467caf
- **Counterexamples / exceptions:** none found where he traded against a stated index signal (searched as above).
- **Support timing:** decision-time accounts 4, after the fact 7, posted live 0, on 6 dates · **Period:** 2024-10-07 to 2025-05-06

### KR-0107 · A sector or theme leader serves as the index for its group
- **Statement:** On theme days Oliver watches the group's leader or ETF as its index:
  - **AI names:** NVDA. "I keep monitoring nvda as index". His main plan was to wait for NVDA's bouncy ball to break the day low, then "short every thing i can". If NVDA bounced, he took some bounce longs in the first 30 minutes.
  - **Chinese names:** FXI and KWEB. FXI breaking its day high said Chinese names could run; "when you trading whole chinese market you have to watch FXI"; "when kweb is weak, all dropping".
  - **News-driven sector sell-offs:** sector peers ("if you ... look at NKE, you have to watch KSS LULU GAP also").

  He also starts some days from "what strongest sector last time".
- **Type:** practice (context-dependent: theme or sector days)
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on six separate dates (October 2024 to April 2025), all posted after the session they describe.
- **Applies when:** a group moves together on a theme or on sector news; **Does not apply / limits:** documented only for Chinese ADRs, AI names and a retail sell-off, not for low-float single-stock plays.
- **Evidence:** EV-R-20241008-028-a, EV-R-20241210-002-a, EV-R-20241210-029-a, EV-R-20250123-026-a, EV-R-20250128-016-a, EV-R-20250128-024-a, EV-R-20250128-033-a, EV-R-20250405-004-a, EV-R-20250405-006-a, EV-R-20250405-027-a, EV-R-20250405-028-a
- **Counterexamples / exceptions:** none found in the context slice.
- **Support timing:** decision-time accounts 5, after the fact 6, posted live 0, on 5 dates · **Period:** 2024-10-07 to 2025-04-04

### KR-0108 · After an index shock, trade stocks by their relation to the index
- **Statement:**
  - **After a sharp SPY drop (February 2025):** many unknown stocks fall with the market too fast to catch. He picks the normally strongest stocks that have no news of their own and fell only with the market, because when SPY rebounds "佢地會彈得最勁" (they bounce the hardest). Also: "spy, 我覺得愈急跌, 反彈既機會愈大" (the sharper SPY drops, the bigger the chance of a rebound).
  - **Large stocks gapping down near the panic-low area (April 2025):** few sellers remain, "unless, tape and price action prove me wrong".
  - **Big caps:** a big cap that gaps down with SPY/QQQ but is "relative strong than spy/qqq" is a breakout long.
  - **The historic index panic of 7 April 2025:** "the big picture is the key factor this is index !!! not a stock !"
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — four dates, all in one volatile phase (February to May 2025), mostly retrospective.
- **Applies when:** index shocks and panic days; **Does not apply / limits:** whether this holds in calm markets is UNKNOWN.
- **Evidence:** EV-R-20241107-009-a, EV-R-20250221-006-a, EV-R-20250221-009-a, EV-R-20250305-016-a, EV-R-20250408-002-a, EV-R-20250408-009-a, EV-R-20250501-014-a, EV-R-20250501-018-a · **Charts:** IMG-0932cafab757, IMG-c6e43f3d3bad
- **Counterexamples / exceptions:** CON-104 (on 6 May 2025 the same index logic was used to short early before the rebound).
- **Support timing:** decision-time accounts 4, after the fact 4, posted live 0, on 5 dates · **Period:** 2024-11-06 to 2025-04-30

### KR-0109 · The regime decides whether a pattern works
- **Statement:** Oliver ties particular patterns to regimes:
  - in a strong market, gap-down stocks tend to drive up at the open and bouncy-ball shorts fail ("i saw so many failed bouncy ball recent day");
  - a strong daily chart "normally can bounce in this recent bull market";
  - in SPY pullback phases "short will become easier";
  - in a long, capitulation-up market, insisting on shorts is painful.
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated on five dates, but it rests on his own after-the-fact reading of the regime, and results by regime are not documented.
- **Applies when:** choosing which of his setups to favour in the current phase; **Does not apply / limits:** no rule says which setups to drop in which regime beyond these examples.
- **Evidence:** EV-R-20241024-012-a, EV-R-20241107-009-a, EV-R-20250208-024-a, EV-R-20250208-031-a, EV-R-20250211-002-a, EV-R-20250211-006-a, EV-R-20250710-045-a, EV-R-20250710-048-a
- **Counterexamples / exceptions:** EV-R-20250222-009-a, EV-R-20250222-012-a (two weeks later an ABR bouncy-ball short is a "perfect example"; see CON-100).
- **Support timing:** decision-time accounts 0, after the fact 8, posted live 0, on 5 dates · **Period:** 2024-10-23 to 2025-07-09

### B. Daily context

### KR-0110 · The daily chart sets the session's bias and focus
- **Statement:** Oliver says his daily view is what "mainly affect[s] my trading bais", that "daily is important" (the QUBT short decision), that "FUBO daily 決定了Short every possible setup" (FUBO's daily decided "short every possible setup"), and in August 2025 "daily > pre market", because the daily set-up is what made FIG and JOBY work. "This big picture and choosing the right stock is the key", and the big picture before a breakout matters more than zooming in on the breakout level.
- **Type:** practice (sets the bias; not a trigger)
- **Classification:** EXPLICIT · **Confidence:** HIGH — direct statements on seven separate dates (November 2024 to October 2025); four were opened with their neighbouring messages.
- **Applies when:** forming the session bias and the focus list; **Does not apply / limits:** the daily expectation can fail, and the open can override it (KR-0122, KR-0126).
- **Evidence:** EV-R-20241119-045-a, EV-R-20250107-033-a, EV-R-20250111-003-a, EV-R-20250130-013-a, EV-R-20250805-004-a, EV-R-20250805-005-a, EV-R-20250814-040-a, EV-R-20251031-013-a
- **Counterexamples / exceptions:** EV-R-20250107-030-a (QSI: the daily read expected "big pullback day (which haven't happened)"); EV-R-20250109-011-a (FUBO: the opening range overrode a daily breakdown); EV-R-20251016-003-a (CRML: "this daily so so perfect", then his worst trade; see KR-0126).
- **Support timing:** decision-time accounts 2, after the fact 6, posted live 0, on 7 dates · **Period:** 2024-11-18 to 2025-10-30

### KR-0111 · Daily turn and "back side": the first break of the prior daily bar low
- **Statement:** After a daily over-extended run, Oliver (following lance's definition) marks the turn when price breaks the prior daily bar's low. The stock is then on the "back side" and short setups are favoured:
  - "第一日break prior bar low 係最好既attack day" (the first day it breaks the prior bar low is the best attack day);
  - "this iis the day so bearish";
  - a day 2 that does not break the prior bar high keeps the daily turn intact;
  - a big drop that never breaks the prior daily bar low is "still not back side" (PONY).
- **Type:** context-dependent (a definition that sets the bias)
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on six dates (November 2024 to April 2025) in consistent wording, checked in the originals.
- **Applies when:** a stock that has been over-extended on the daily; **Does not apply / limits:** super-strong stocks can break the prior bar low and then reclaim it (KR-0117). On a gap-up day a failed opening drive has stood in for the break (RZLV, EV-R-20250912-020-a). A turn read from intraday lower highs on PONY was taken back at the next session (CON-103).
- **Evidence:** EV-R-20241119-048-a, EV-R-20250101-002-a, EV-R-20250106-001-a, EV-R-20250108-002-a, EV-R-20250108-005-a, EV-R-20250111-003-a, EV-R-20250429-004-a
- **Counterexamples / exceptions:** EV-R-20250109-014-a (FUBO daily false breakdown, long); EV-R-20250107-030-a (QSI turn bar, expected breakdown did not come); CON-102, CON-103.
- **Support timing:** decision-time accounts 3, after the fact 4, posted live 0, on 6 dates · **Period:** 2024-11-18 to 2025-04-28

### KR-0112 · ‘Short (or long) every possible setup’ is reserved for one-sided daily states
- **Statement:** Oliver allows himself to take every intraday setup in one direction only when the daily picture is one-sided:
  - a weak stock "with a huge potential" downside;
  - a daily over-extended stock that has turned (FUBO; QBTS and RGTI, "just learn from lance, short every possible breakdown");
  - a weak daily downtrend that gapped below support with "no any support in the daily" (NFE);
  - an over-extended turn upward ("buy every breakout");
  - a daily breakout ("long every possible setup");
  - a low-float stock that is strong on both the daily and intraday, where "you only can do: 1 breakout long 2 dip long".

  With a daily target in view (ENVX to 8.2-8.5) he shorted "every bouncy ball".
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on eight dates (October 2024 to September 2025).
- **Applies when:** the daily state is clearly one-sided; **Does not apply / limits:** names already extended down that gap further (CON-101).
- **Evidence:** EV-R-20241101-005-a, EV-R-20250108-008-a, EV-R-20250111-003-a, EV-R-20250130-009-a, EV-R-20250312-019-a, EV-R-20250320-004-a, EV-R-20250507-035-a, EV-R-20250724-041-a, EV-R-20250909-009-a
- **Counterexamples / exceptions:** EV-R-20250329-021-a, EV-R-20250329-022-a (WOLF: "i did short every breakdown, but almost every breakdown with some kind of failness", at small cost); EV-R-20250312-012-a (CON-101).
- **Support timing:** decision-time accounts 1, after the fact 8, posted live 0, on 9 dates · **Period:** 2024-10-31 to 2025-09-08

### KR-0113 · An over-extended stock that gaps further the same way reads as exhaustion, not continuation
- **Statement:** If a stock already over-extended on the daily gaps further in the same direction, Oliver reads it as a reversal candidate:
  - "if stock over extended upside, and even gap up higher ... this is good for reversal";
  - TEM and HIMS, already down hard, gapping down again on bad news are "似exhuastion gap 多過繼續breakout gap" (more like an exhaustion gap than a continuation gap), and the upside mirror is "sell the news";
  - daily capitulation-up names that gap up are not breakout longs ("i don't trade them breakout long"), and down-extended names that gap down are not breakdown shorts "unless, they form really really bouncy ball at low";
  - a news gap up that opens near the daily high is "huge spot to short".
- **Type:** disqualifier (for continuation trades in the gap direction)
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on five dates (January to March 2025), with the same idea in the September and October 2025 day-3 statements (KR-0116).
- **Applies when:** the move before the gap was already over-extended on the daily; **Does not apply / limits:** a gap that breaks a daily level into empty space on a weak stock is a continuation case (KR-0114).
- **Evidence:** EV-R-20250107-005-a, EV-R-20250208-005-a, EV-R-20250226-011-a, EV-R-20250228-006-a, EV-R-20250312-010-a, EV-R-20250312-012-a · **Charts:** IMG-66917db87799, IMG-e9103aeee7b4
- **Counterexamples / exceptions:** EV-R-20240826-004-a (IQ: a day-1 bad-news gap down that broke daily support ran lower and closed near the low); EV-R-20250909-009-a (NFE continuation short); EV-R-20250717-013-a, EV-R-20250717-016-a (OPEN, 2025-07-16: a gap up over resistance in a "super strong daily uptrend" was "long bias no need to think"). See CON-101.
- **Support timing:** decision-time accounts 0, after the fact 6, posted live 0, on 5 dates · **Period:** 2025-01-03 to 2025-03-11

### KR-0114 · Where the gap opens relative to daily support or resistance
- **Statement:** Oliver compares gap-downs by where they open against daily support:
  - **Above or into support:** a bounce is likely and the gap-down bouncy ball must not be shorted blindly ("can't blindly think short gap down bouncy ball stock": TDOC and VTRS). "if corze just gap down above support, i feel high chance will bounce" (SOUN above support, CORZ below).
  - **Below support with nothing underneath:** "OGN daily chart win !" (OGN versus ARVN); NFE; BURU breaking recent support.
  - **Opening drive:** his checklist starts with a gap that breaks daily support or resistance.
  - **Upside mirror:** OPEN gapping above the previous day's heavy 1.10 resistance means "long bias no need to think".
- **Type:** context-dependent (direction filter)
- **Classification:** EXPLICIT · **Confidence:** HIGH — paired comparisons on three dates (February, March and May 2025) and single cases on four more (September 2024 to October 2025).
- **Applies when:** gap days, before and at the open; **Does not apply / limits:** very large gap-downs can bounce hard even below support (KR-0116). A strong stock gapping down to support can go either way (KR-0117).
- **Evidence:** EV-R-20240922-001-b, EV-R-20250228-002-a, EV-R-20250307-031-a, EV-R-20250502-009-a, EV-R-20250717-016-a, EV-R-20250909-009-a, EV-R-20251015-003-a · **Charts:** IMG-7b3f3136016f, IMG-673a9699e394
- **Counterexamples / exceptions:** EV-R-20250916-005-a (70-80% gap-downs "can go up crazily"); EV-R-20241115-046-a (strong stock at support: expect both sides).
- **Support timing:** decision-time accounts 0, after the fact 7, posted live 0, on 7 dates · **Period:** 2024-09-20 to 2025-10-14

### KR-0115 · Room to the next daily level sets the expected value
- **Statement:** Daily levels give Oliver the expected travel:
  - ENVX could fall to 8.2-8.5, so he shorted every bouncy ball, and "same logic apply to LI";
  - JBLU "if breakdown 7, 6.9, can go to 6";
  - BURU had room to about 0.3;
  - on HIMS he admitted he had not checked the daily: "下個support 係20" (the next support is 20);
  - FLNC had "no any support" below, so "the EV of capitulation is so low", and an unprofitable company's capitulation-bounce EV is lower than a profitable one's;
  - for low-float breakout longs, a daily with no resistance overhead is better, which he calls too obvious to discuss.
- **Type:** preference (an expected-value judgement)
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on seven dates (October 2024 to October 2025).
- **Applies when:** judging reward and choosing between candidates; **Does not apply / limits:** the targets are stated but outcomes mostly are not (targets in [Exit_Logic.md](Exit_Logic.md)).
- **Evidence:** EV-R-20241101-005-a, EV-R-20241106-025-a, EV-R-20250130-004-a, EV-R-20250212-011-a, EV-R-20250212-037-a, EV-R-20250506-018-a, EV-R-20250905-044-a, EV-R-20251015-003-a · **Charts:** IMG-38be4c4c410e
- **Counterexamples / exceptions:** none found in the context slice.
- **Support timing:** decision-time accounts 1, after the fact 7, posted live 0, on 7 dates · **Period:** 2024-10-31 to 2025-10-14

### KR-0116 · Too far, too fast: stop chasing and consider the other side
- **Statement:** Extension limits trades in the direction of the move:
  - when a premarket gap-down exceeds about 30% he starts to consider the long, and gap-downs of 70-80% "can go up crazily";
  - "if something gap down too much, no longer over extended then no need to chase short";
  - EA's weak premarket after falling from 170 to 140 and gapping to 117 "only show me, this is far more extended";
  - "don't chase shorting in day 3 over extended down move";
  - an over-extended move into daily support with an opening drive down is "very very difficult" to keep falling.
- **Type:** disqualifier (for chasing), with an exception
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on seven dates (January to October 2025).
- **Applies when:** the move is already extended on the daily or across several days; **Does not apply / limits:** the exception is a long-term downtrend with bad fundamentals and fresh bad news. FMC was not a bounce long: "Don't Fight the Trend Until it Really Really Capitulatory".
- **Evidence:** EV-R-20250116-029-a, EV-R-20250124-018-a, EV-R-20250618-011-a, EV-R-20250916-005-a, EV-R-20250925-044-a, EV-R-20250926-019-a, EV-R-20251005-075-a
- **Counterexamples / exceptions:** EV-R-20251031-004-a (FMC); EV-R-20250909-009-a (NFE: gap below support with no support, short every setup).
- **Support timing:** decision-time accounts 2, after the fact 5, posted live 2, on 6 dates · **Period:** 2025-01-15 to 2025-10-03

### KR-0117 · Daily strength decides how the same level is read
- **Statement:** Oliver reads the same daily reference in opposite directions depending on the stock's daily strength:
  - **Weak daily:** a weak stock with an intraday capitulation up-move is a short ("I like weak stock, and intraday capi upmove": RR; SERV "daily is just weak").
  - **Strong daily gapping down to support:** "always expect both side if strong stock gap down to support area" (NU).
  - **Super-strong stock at its daily bar low:** a "crazy RR" long (QUBT).
  - **Super-strong stock that breaks the prior bar low but "can't pullback":** often reclaims it and makes "a huge upside move" (FUBO, "daily false breakdown").
  - **Strong daily with an intraday capitulation down:** "play the long" (ELBM; MBOT; OPAD "Strong daily -> easily to bounce well").
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on eight dates (November 2024 to October 2025).
- **Applies when:** a stock reaches a daily reference level (prior bar low, daily support); **Does not apply / limits:** "strong" and "weak" are not defined numerically, and the reading depends on the regime ("normally can bounce in this recent bull market", KR-0109).
- **Evidence:** EV-R-20241115-046-a, EV-R-20241227-019-a, EV-R-20250109-014-a, EV-R-20250116-019-a, EV-R-20250116-023-a, EV-R-20250211-002-a, EV-R-20250830-003-a, EV-R-20251015-022-a · **Charts:** IMG-d9fc9faf6165, IMG-609cc57bc50b, IMG-9a53276ed5e5
- **Counterexamples / exceptions:** none found in the context slice.
- **Support timing:** decision-time accounts 1, after the fact 7, posted live 0, on 7 dates · **Period:** 2024-11-14 to 2025-10-14

### KR-0118 · Day count: day 1, day 2, day 3 and multi-day runners
- **Statement:** Oliver tracks where a stock is in a multi-day sequence:
  - **Day 1 shapes day 2:** IQ's bad-news gap down broke daily support and closed near the low. OKLO's day-1 close (17.90) "can be the intraday day support for day 2". WOLF on day 2 "can't push back after breakout day 1 low and come back to day 1 range". Unity had a good-news day-1 breakout, then a day-2 gap up with a strong premarket, so he bought the premarket-high breakout.
  - **Day-3 patterns:** day 1 super strong, day 2 a pullback or small range, day 3 a breakout (CAN; DVLT, "this also happen so many time").
  - **Multi-day runners:** small, high-volume, strong names "normally ... attack again in only 2-3days".
  - **Self-criticism:** he misses multi-day moves because "normally i only focus day 1 or day 2".
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — many dates, but each day pattern rests on one or two examples. Some day-3 material comes from studying other traders (ESC-TB-R-2025-07-a-02).
- **Applies when:** stocks in play for a second or third session; **Does not apply / limits:** day 3 of an extended down move is not a chase (KR-0116).
- **Evidence:** EV-R-20240826-005-a, EV-R-20240914-004-a, EV-R-20241119-004-a, EV-R-20250401-042-a, EV-R-20250507-024-a, EV-R-20250717-005-a, EV-R-20250724-003-a, EV-R-20250724-010-a, EV-R-20250926-022-a
- **Counterexamples / exceptions:** EV-R-20250926-019-a; CON-102.
- **Support timing:** decision-time accounts 2, after the fact 7, posted live 1, on 8 dates · **Period:** 2024-08-23 to 2025-09-25

### KR-0119 · Where the stock opens relative to the prior daily bar
- **Statement:** Oliver compares where names open within the prior daily bar:
  - QUBT and QBTS ‘open at prior bar middle range’, while RGTI was the weakest of the three;
  - QSI opened "so near 4", just above the 3.8 low of the turn bar, so he expected the breakdown;
  - OPEN gapped above the previous day's 1.10 resistance, giving a long bias;
  - an over-extended stock that did not gap (SMMT) was not monitored at the open, and he set an alert instead.
- **Type:** optional confirmation (refines the bias)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — four dates; the expected outcomes are partly unconfirmed (QSI did not break down).
- **Applies when:** comparing candidates just before and at the open; **Does not apply / limits:** no rule converts the opening location into an entry.
- **Evidence:** EV-R-20241220-003-a, EV-R-20250107-030-a, EV-R-20250426-020-a, EV-R-20250717-016-a · **Charts:** IMG-574a10b77d7f
- **Counterexamples / exceptions:** EV-R-20250107-030-a (QSI: the expected breakdown "haven't happened").
- **Support timing:** decision-time accounts 2, after the fact 2, posted live 0, on 4 dates · **Period:** 2024-12-19 to 2025-07-16

### C. Intraday context

### KR-0120 · The premarket is read through the daily: the opening-drive checklist
- **Statement:** Oliver's stated opening-drive conditions (APLS, September 2024) are:
  1. a gap up or down that breaks daily support or resistance;
  2. a gap that follows the daily trend;
  3. a premarket that shows weakness, "can't make any bounce", and consolidates near the low;
  4. a short on the premarket support breakdown.

  Later examples keep the same structure:
  - JBLU: "pre market is a huge signal", next to a daily breakdown;
  - FIG: "bouncy ball in pre market with good daily chart breakdown";
  - NWL: "A+ daily chart and A+ pre market chart";
  - RDDT (long mirror): daily breakout, strong premarket, strong opening drive up.

  The same weak premarket on a stock already far extended (EA) is read the other way. Such a premarket "only show me, this is far more extended", and the opening drive down applies to names that have "just breakdown daily support" or to over-extended uptrend stocks.
- **Type:** strong preference (for his opening-drive plays; the checklist is stated once and opens with "Normally"); disqualifier when the daily is already far extended
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — the checklist is stated once (September 2024); five later dates give examples consistent with it, not the rule itself.
- **Applies when:** gap names in the premarket; **Does not apply / limits:** news quality also counts when picking which names to watch ("not only the daily chart and pre market chart, also the news factor", EV-R-20251031-013-a). The fresh-news "Tier 1 gap" is covered in [Stock_Selection.md](Stock_Selection.md).
- **Evidence:** EV-R-20240922-001-b, EV-R-20241031-011-a, EV-R-20250124-013-a, EV-R-20250124-014-a, EV-R-20250124-018-a, EV-R-20250130-005-a, EV-R-20250905-005-a, EV-R-20251101-019-a
- **Counterexamples / exceptions:** EV-R-20250830-005-a (OPAD: after bad after-hours news the premarket "bounce all day ... not that weak !", which with a strong daily pointed to a long, not a short); EV-R-20250208-031-a (2025-02-06: "all gap down stock, opening drive up and up trend ... no one stock keep dropping from the gap down list"); EV-R-20241024-011-a (VRT, 2024-10-23: gapped down with a clear premarket resistance, then broke out above it).
- **Support timing:** decision-time accounts 4, after the fact 4, posted live 0, on 6 dates · **Period:** 2024-09-20 to 2025-10-31

### KR-0121 · The premarket list does not show everything
- **Statement:** "其實有時pre market 無, 但即市都會有好多" (sometimes there is nothing premarket, but plenty appears intraday), and he only needs one or two. Strong stocks often "suddenly run up in opening hour", so "pre market 基本上唔會估到邊隻真係會升得好勁" (premarket basically cannot tell which will really run). He leans on intraday scanner lists for these. For names that do not gap (SMMT), or that move against his plan (CRML), he sets price alerts and moves to other stocks.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — five dates; the scanner mechanics belong to [Stock_Selection.md](Stock_Selection.md).
- **Applies when:** thin premarket lists, and names outside the plan; **Does not apply / limits:** this is a limit on premarket context, not a separate entry method.
- **Evidence:** EV-R-20240916-002-a, EV-R-20240916-003-a, EV-R-20250426-020-a, EV-R-20250603-002-a, EV-R-20250710-010-a, EV-R-20251016-008-a
- **Counterexamples / exceptions:** none found in the context slice.
- **Support timing:** decision-time accounts 2, after the fact 4, posted live 0, on 5 dates · **Period:** 2024-09-13 to 2025-10-15

### KR-0122 · The open tests the daily thesis
- **Statement:** Oliver plans daily setups as scenarios that the open resolves:
  - **Daily capitulation, two plans:** "1 opening drive go up and failed short", the best case; or 2, lower highs and lower lows, then a short on any support breakdown.
  - "daily over extended, and opening drive capitulation , that failed should be really good opp" (RZLV: "daily capi + opening drive failed short").
  - "if have the daily breakout, strong opening drive upmove then form bull bias, long bias".
  - An opening range that refuses to fall while everything else drops "tell me fubo so strong!!!". He then waited for the $5 level before treating it as a "daily false breakdown, support play".
  - He writes pre-open scenarios (FXI "have four way before open") and two-sided plans (LYFT: "if you break down 12 with vol, then i go for short mindset; if you fucking hold above 12, then i long mindset"; DCX: "both side probability ... be open minded !").
- **Type:** context-dependent (the confirmation stage of the context)
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on ten dates (October 2024 to September 2025), all posted after the session they describe.
- **Applies when:** any daily-driven plan at the open; **Does not apply / limits:** the trigger rules themselves are in [Entry_Logic.md](Entry_Logic.md).
- **Evidence:** EV-R-20241003-004-a, EV-R-20241111-025-a, EV-R-20250109-011-a, EV-R-20250109-014-a, EV-R-20250208-007-a, EV-R-20250213-007-a, EV-R-20250329-003-a, EV-R-20250405-006-a, EV-R-20250605-026-a, EV-R-20250912-020-a
- **Counterexamples / exceptions:** EV-R-20251016-008-a, EV-R-20251016-014-a (CRML: the open ran against the daily bias; his stated habit was to set an alert and switch, but he chased the alert, "做左個好差既fomo", made a very bad FOMO trade).
- **Support timing:** decision-time accounts 3, after the fact 7, posted live 0, on 9 dates · **Period:** 2024-10-02 to 2025-09-11

### KR-0123 · Time of day: the opening window, then a 10:30 scan for stocks ranging at the top
- **Statement:** Oliver's opening plays (opening drive, opening range) belong to the first part of the session. Around 10:30 ET he checks the list of stocks up most from the open for names "setting up, range at top" and sets breakout alerts. Such breakouts "多數都係10:30 後" (mostly come after 10:30), "隨時任何一個時間點突破" (can break out at any moment), and trading only the first hour "好大機率會miss" (will very likely miss them). In October 2025 he called a pattern "so good ... for the 10:30-12:00". On bad days his losses grew when he kept trading past 10:30.
- **Type:** practice (context-dependent)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated on nine dates, but whether to keep trading after 10:30 is itself unsettled (CON-040 in [Risk_Management.md](Risk_Management.md)). Later-session sizing is in KR-0621 there.
- **Applies when:** planning the session's shape; **Does not apply / limits:** no time-of-day rule for exits or for the open's first minutes is documented here.
- **Evidence:** EV-R-20250128-033-a, EV-R-20250214-012-a, EV-R-20250227-002-a, EV-R-20250507-032-a, EV-R-20250520-016-a, EV-R-20250605-005-a, EV-R-20250614-004-a, EV-R-20250714-004-a, EV-R-20251016-076-a
- **Counterexamples / exceptions:** EV-R-20241015-002-a (switched off around 11:00 and missed two easy trades).
- **Support timing:** decision-time accounts 2, after the fact 7, posted live 0, on 9 dates · **Period:** 2025-01-27 to 2025-10-15

### KR-0124 · VWAP and EMAs are reference lines for targets and extension, seldom entry filters
- **Statement:** Oliver mentions VWAP in 23 messages in the training period. Most uses are:
  - as a bounce target: ‘10 EMA is the nearest target, then 20 EMA and VWAP’; "target vwap"; "mean reversion bounce to VWAP";
  - to measure a capitulation: price "far away from ema vwap".

  As a filter it appears mainly through rules he attributes to lance: "if above vwap, don't short it unless it really capitulate"; low-float breakout longs "Hold above VWAP". There are a few pullback-hold entries ("first time pullback to VWAP and hold", LYFT). He also notes that a VWAP target can be too small when the daily chart offers more room (VFF).
- **Type:** practice (targets); optional confirmation (filter)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — the target use is stated on many dates; the filter use rests on two lance attributions and two examples.
- **Applies when:** mean-reversion and capitulation trades; **Does not apply / limits:** Oliver's own stance on VWAP as a hard filter is UNKNOWN.
- **Evidence:** EV-R-20240913-004-a, EV-R-20241107-007-a, EV-R-20241127-008-a, EV-R-20250213-013-a, EV-R-20250218-028-a, EV-R-20250401-010-a, EV-R-20250402-014-a, EV-R-20250722-006-a, EV-R-20250725-005-a, EV-R-20251014-006-a, EV-R-20251022-022-a
- **Counterexamples / exceptions:** EV-R-20250905-044-a ("i target wrongly at VWAP ... I should consider the dailly and give it more room"). No trade was found that was rejected only for being on the wrong side of VWAP (all 23 mentions read).
- **Support timing:** decision-time accounts 3, after the fact 8, posted live 0, on 11 dates · **Period:** 2024-09-12 to 2025-10-21

### D. Multi-timeframe relationships

### KR-0125 · Agreement between daily and intraday is the high-conviction case
- **Statement:** Oliver keeps his strongest language for setups where daily and intraday agree:
  - "daily breakdown with intraday breakdown ... all are align ... 9.50 can't miss";
  - CAN and CRCL: "daily breakout align with intraday";
  - "0.9100 daily align intraday resistance".

  He holds through noise "if something look very good daily + intraday". He would only swing "if the intraday align with daily, and win immediately": the daily chart finds the setup, the intraday chart gives the entry, and the risk is the day low.
- **Type:** preference (conviction and holding period)
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on eight dates (March to October 2025) in consistent terms.
- **Applies when:** both timeframes point the same way; **Does not apply / limits:** outcomes are mostly not documented for these examples. Swing risk is in [Risk_Management.md](Risk_Management.md) (KR-0630).
- **Evidence:** EV-R-20250321-010-a, EV-R-20250715-002-a, EV-R-20250717-035-a, EV-R-20250724-017-a, EV-R-20250805-013-a, EV-R-20250920-007-a, EV-R-20251101-019-a, EV-S-20250724-002-a
- **Counterexamples / exceptions:** none found in the context slice where an aligned setup was declined.
- **Support timing:** decision-time accounts 0, after the fact 8, posted live 0, on 8 dates · **Period:** 2025-03-20 to 2025-10-31

### KR-0126 · When they conflict, the daily sets direction and room, and the intraday grants permission and timing
- **Statement:** Oliver's documented resolutions run two ways.
  - **The daily limits the intraday:**
    - a lower-high short on intraday over-extension alone does not appeal ("如果only intraday over extended , 我唔係太想lower high short"), but with daily over-extension "EV 值博好多" (the EV is far more worth it);
    - on ZONE a technically fine intraday short was weighed against "daily chart 今日gap down 50%";
    - shorting RR intraday on day 3 of a longer over-extended down move was "真係低EV" (really low EV), and on the daily and 15-minute charts "this bounce is expected and normal";
    - a VWAP target was too small for the daily room.
  - **The intraday vetoes the daily at execution:**
    - FUBO's opening range showed strength against a daily breakdown;
    - the SNAP panic-area thesis stood "unless, tape and price action prove me wrong";
    - when a stock runs against his daily bias, his habit is to set an alert near the low and switch stocks ("this also my style").

  Entering against the tape on the strength of the daily alone is a documented failure. On CRML he chased because he did not want "miss 個big picture opp" (miss the big-picture opportunity), and called it a very bad FOMO trade in the review he headed "my worst trade".
- **Type:** discretionary judgement (conflict resolution)
- **Classification:** INFERRED (from EXPLICIT statements) · **Confidence:** MEDIUM — each half is stated explicitly on three or more dates, but no single statement gives the precedence; it is assembled here.
- **Applies when:** the daily and the open or intraday structure disagree; **Does not apply / limits:** index shocks can override both (KR-0108).
- **Evidence:** EV-R-20250109-011-a, EV-R-20250109-014-a, EV-R-20250501-018-a, EV-R-20250905-044-a, EV-R-20250925-044-a, EV-R-20250925-057-a, EV-R-20251008-050-a, EV-R-20251008-053-a, EV-R-20251016-003-a, EV-R-20251016-008-a, EV-R-20251016-014-a, EV-R-20251111-004-a · **Charts:** IMG-7d6daca91cbc
- **Counterexamples / exceptions:** EV-R-20250329-022-a (WOLF: he kept shorting breakdowns on a daily view although each one failed, at small cost); EV-R-20250107-030-a (QSI: the daily expectation was not met).
- **Support timing:** decision-time accounts 5, after the fact 7, posted live 2, on 7 dates · **Period:** 2025-01-08 to 2025-11-10

### KR-0127 · Chart set: daily for bias, 15-minute for hidden levels, 5- and 2-minute for execution
- **Statement:** Oliver says "我通常係有daily 5 min and 2 min" (I usually have the daily, 5-minute and 2-minute charts). From September 2025 he also used the 15-minute chart for levels the daily and 5-minute charts hide: a 0.75 daily resistance "which if you don't use 15min chart, only using daily or 5min, it will be very difficult to see"; 0.55 as breakout and support; 0.32 as "equilibrium level". Asked which timeframe to read, he answered "唔關事 圖喺圖 tape is tape" (it does not matter: the chart is the chart, the tape is the tape). At a daily support he can skip the minute chart and read the tape directly.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — the 15-minute use appears only in September and October 2025 (four dates), and the chart-set statement is a single answer.
- **Applies when:** level mapping and execution; **Does not apply / limits:** the 15-minute habit may be a late-2025 change.
- **Evidence:** EV-R-20250925-044-a, EV-R-20251010-007-a, EV-R-20251020-007-a, EV-R-20251023-016-a, EV-S-20250930-006-a, EV-S-20251005-002-a · **Charts:** IMG-b96211b304b5, IMG-3313204bf6c4, IMG-9f5fd93a58c3
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 0, after the fact 6, posted live 2, on 6 dates · **Period:** 2025-09-25 to 2025-10-22

### E. How context enters the decision

### KR-0128 · Context works as a gate and a dial, rarely as the trigger
- **Statement:** In the cases reviewed, context decides three things:
  - **The gate:** whether he trades a name or a day at all. "monday without news, without good daily, not a day to be aggressive"; no daily support means low capitulation EV; a stock "no longer over extended" is not worth chasing.
  - **The dial:** which side and how many setups ("short every possible setup" from the daily), and how big (SPY panic, "so i got huge size").
  - **Not the trigger:** the entry itself comes from intraday structure, such as a premarket support breakdown or a 2-minute bar high break, covered in [Entry_Logic.md](Entry_Logic.md).

  Even on the historic panic day, when the index daily was the reason to act ("i can't miss it"), he "just wait[ed] the 2 min bar high break and long".
- **Type:** discretionary judgement (a structural finding)
- **Classification:** INFERRED · **Confidence:** MEDIUM — consistent across the principles above, but a researcher synthesis.
- **Applies when:** reading any of the principles above; **Does not apply / limits:** a few setups make context part of the definition (see the mandatory conditions below).
- **Evidence:** EV-R-20240922-001-b, EV-R-20250111-003-a, EV-R-20250212-011-a, EV-R-20250408-009-a, EV-R-20250507-008-a, EV-R-20251005-075-a, EV-R-20251028-001-a
- **Counterexamples / exceptions:** EV-R-20250507-008-a (6 May 2025: index momentum made him short ‘very very early’, before the stock's own breakdown trigger).
- **Support timing:** decision-time accounts 2, after the fact 5, posted live 0, on 7 dates · **Period:** 2024-09-20 to 2025-10-27

### KR-0129 · Changes to the candidate hierarchy for stages 1, 3 and 4
- **Statement:** The evidence supports three changes to the candidate order (1 market, 2 selection, 3 higher-timeframe thesis, 4 intraday context):
  - **(a) Stage 3 before or inside stage 2.** The daily thesis comes before or within stock selection: he picks the day's focus by daily pattern ("daily > pre market"; "not only the daily chart and pre market chart, also the news factor").
  - **(b) Stage 1 split in two.** A slow regime read (which playbook, side balance, aggression), and a fast index check that comes back at execution (wait for the SPY red bar; turn at the SPY turn).
  - **(c) Premarket inside stage 4, below stage 3.** The same premarket reads differently with a different daily (EA).
- **Type:** discretionary judgement (framework finding)
- **Classification:** INFERRED · **Confidence:** MEDIUM — built from explicit statements on six dates; the ordering is the researcher's.
- **Applies when:** building the decision hierarchy; **Does not apply / limits:** intraday-scanner trades start from stage 4 and work back to the daily (KR-0121).
- **Evidence:** EV-R-20250123-029-a, EV-R-20250124-018-a, EV-R-20250507-007-a, EV-R-20250614-008-a, EV-R-20250805-004-a, EV-R-20250805-005-a, EV-R-20251031-013-a
- **Counterexamples / exceptions:** EV-R-20250603-002-a (a C-grade premarket on which the intraday scanner supplied the trades, so selection was not led by the daily list that day).
- **Support timing:** decision-time accounts 2, after the fact 5, posted live 0, on 6 dates · **Period:** 2025-01-22 to 2025-10-30

### Stage analysis (stages 1, 3 and 4)

| Element | Stage 1: market environment | Stage 3: higher-timeframe (daily) thesis | Stage 4: intraday context |
|---|---|---|---|
| Required information | Premarket gapper list and news flow; how recent gap and bouncy-ball plays behaved; earnings-season phase; index and group leader on volatile or theme days (KR-0101, KR-0103, KR-0106, KR-0107) | Daily trend and extension; prior daily bar high and low; nearest daily support or resistance and the room to it; day count; stock strength (KR-0110 to KR-0118) | Premarket structure; open versus prior bar and daily levels; opening-range response; time of day; VWAP/EMA distance for capitulation and mean-reversion plays (KR-0119 to KR-0124) |
| Positive evidence | Many gappers, fresh news, earnings season: an "attack" day (EV-R-20241106-001-a, EV-R-20250501-007-a) | First prior-bar-low break after an over-extension; gap below support into empty space; strong stock at daily support; daily breakout (KR-0111, KR-0114, KR-0117) | Premarket agrees with daily ("A+ daily chart and A+ pre market chart"); failed opening drive on an over-extended daily; strong opening drive with a daily breakout (KR-0120, KR-0122) |
| Negative evidence | "almost nothing running"; few gap-downs (for shorts); the pre-earnings lull (KR-0101, KR-0103) | No daily support under a capitulation long; already far extended; a strong stock for a short or a weak one for a long (KR-0115 to KR-0117) | Opening range that will not move in the daily direction; premarket bouncing all day against bad news (KR-0122, EV-R-20250830-005-a) |
| Disqualifiers | Not a hard disqualifier: it lowers size, max stop and trade count (KR-0105) | Same-direction gap after over-extension (for continuation); >30% gap-down or day 3 of a down move (for chasing shorts); long-term downtrend with bad fundamentals (for bounce longs) (KR-0113, KR-0116) | Price running against the daily bias at the open: no entry until the level is lost or reclaimed (KR-0126) |
| Competing signals | Regime versus a setup label (bouncy ball in a strong market, CON-100); index momentum versus a stock's own level (CON-104) | Back side versus super-strong reclaim (FUBO); day 1 versus day 2 (CON-102) | Daily bias versus the open (CRML, FUBO); premarket weakness versus daily extension (EA) |
| Uncertainty | No thresholds for regime; the index is mentioned on a minority of documented days | "Strong", "weak" and "over-extended" are not defined numerically | 15-minute use only from September 2025; VWAP as a filter only via lance |
| Next observation or waiting | Wait for news or earnings season, or step away (EV-R-20250614-009-a, EV-R-20250626-006-a) | Watch the next sessions for a day-2 or day-3 setup (EV-R-20250724-010-a, EV-R-20251005-075-a) | Alert near the level and switch (EV-R-20251016-008-a); wait for the key level (EV-R-20250109-014-a); wait for the SPY red bar (EV-R-20250123-029-a) |
| Historical examples | 2025-02-06 every gap-down drove up (EV-R-20250208-031-a); 2025-06-25 "almost nothing running" (EV-R-20250626-004-a); 2025-07-09 "the long, capi opp market" (EV-R-20250710-048-a) | FUBO 2025-01-10 (EV-R-20250111-003-a); OGN versus ARVN 2025-05-01 (EV-R-20250502-009-a); NFE 2025-09-08 (EV-R-20250909-009-a); FMC 2025-10-30 (EV-R-20251031-004-a) | APLS 2024-09-20 (EV-R-20240922-001-b); EA 2025-01-23 (EV-R-20250124-018-a); FUBO 2025-01-08 (EV-R-20250109-011-a); CRML 2025-10-15 (EV-R-20251016-008-a) |

### Factor roles

Few context factors are stated as required. The documented mandatory conditions are setup-specific:

- **Opening drive:** a gap through a daily level, in the daily trend's direction, with a premarket that agrees (EV-R-20240922-001-b).
- **"Every possible setup" mode:** a one-sided daily state (EV-R-20250130-009-a).
- **Lower-high short:** daily over-extension (EV-R-20251008-053-a).
- **Swing:** daily and intraday aligned, and the trade working at once (EV-R-20250805-013-a).
- **Capitulation:** the four-point checklist, including ‘daily capitulate into daily resistance area’ and "no news" (EV-R-20250725-005-a; the setup itself is defined by the taxonomy task).

Everything else acts as a preference, a dial or a disqualifier:

| Factor | Role | Principle |
|---|---|---|
| Opportunity set (gappers, news, earnings phase) | gate on aggression; dial for size and trade count | KR-0103, KR-0105 |
| Regime (strong or weak market, hot or dull) | dial for side balance and setup menu | KR-0102, KR-0104, KR-0109 |
| Index momentum at entry | optional confirmation or veto, situational | KR-0106, KR-0108 |
| Sector or theme leader | optional confirmation on theme days | KR-0107 |
| Daily trend, turn, back side | sets the bias; "every possible setup" only when one-sided | KR-0110 to KR-0112 |
| Over-extension plus same-direction gap | disqualifier for continuation | KR-0113 |
| Gap location versus daily support | direction filter | KR-0114 |
| Room to the next daily level | preference (EV, target, size) | KR-0115 |
| Extreme extension (>30% gap, day 3) | disqualifier for chasing | KR-0116 |
| Daily strength of the stock | sets the direction at the same level | KR-0117 |
| Day count | context-dependent | KR-0118 |
| Open versus prior bar | optional confirmation | KR-0119 |
| Premarket structure | normally expected for opening drives; below the daily | KR-0120 |
| Opening-range response | confirmation or veto | KR-0122 |
| Time of day | practice: opening window, then a 10:30 scan | KR-0123 |
| VWAP / EMA | targets; a filter only through a lance rule | KR-0124 |
| Daily-intraday agreement | preference: conviction, holding, swing | KR-0125 |

### Precedence when signals conflict

These are pairwise observations, not a strict ranking; no single statement orders all of them.

1. **Intraday price action and tape over the daily expectation**, for whether and when to enter: FUBO (EV-R-20250109-011-a, EV-R-20250109-014-a); SNAP (EV-R-20250501-018-a); LYFT (EV-R-20250213-007-a); CRML (EV-R-20251016-008-a).
2. **The daily over the premarket**, for direction and meaning: EV-R-20250805-005-a; EA (EV-R-20250124-014-a, EV-R-20250124-018-a).
3. **Daily room and extension over intraday technicals**, for EV, targets and size: EV-R-20251008-053-a, EV-R-20251111-004-a, EV-R-20250925-044-a, EV-R-20250905-044-a.
4. **Index momentum over a stock's own level, during index shocks**: EV-R-20250507-008-a, EV-R-20250507-014-a, EV-R-20250408-009-a. An index turn at the stock's daily support reverses the trade (EV-R-20250507-007-a).
5. **The regime over a setup's label**: EV-R-20250211-006-a, EV-R-20250710-016-a.
6. **The opportunity set over the wish to trade**: EV-R-20250614-008-a; over-trading a boring day is a named mistake (EV-R-20250517-005-a).

## Contradictions

### CON-100 · Bouncy-ball shorts in February 2025: "failing" versus "perfect example"
- **Position A (7 to 10 February 2025):**
  - "recent days the market so strong";
  - every gap-down stock drove up on 6 February;
  - "i saw so many failed bouncy ball recent day";
  - the lesson was "Adapt the Market" (EV-R-20250208-024-a, EV-R-20250208-031-a, EV-R-20250211-006-a).
- **Position B (21 February 2025):**
  - "ABR bouncy ball short is perfect example", an "Easy layup" he did not trade;
  - NU "is ok la trade";
  - "usually the market big drop or bearish day, is my cup of tea" (EV-R-20250222-009-a, EV-R-20250222-012-a · Charts: IMG-b6827beb92e0).
- **Possible explanation:** a regime change within the month. On 20 February he describes a sharp SPY drop (EV-R-20250221-006-a), and on 21 February a bearish market day. The setup depends on the regime (KR-0109); he did not abandon it.
- **Status:** EXPLAINED (MEDIUM: the explanation rests on his own description of the market on 20 and 21 February).

### CON-101 · Breakdown shorts on gap-down names: ‘don't trade the breakdown’ versus "short every possible breakdown"
- **Position A (11 March 2025):** recent over-extended gap-down names "can't go lower with bouncy ball breakdown"; "they gap down, but i don't want to trade breakdown already ... unless, they form really really bouncy ball at low" (EV-R-20250312-010-a, EV-R-20250312-012-a).
- **Position B (19 March 2025 and 8 September 2025):** QBTS and RGTI, "short every possible breakdown"; NFE, a weak daily downtrend gapping below support with no support left, "short every possible short setup" (EV-R-20250320-004-a, EV-R-20250909-009-a).
- **Possible explanation:** the daily state differs (setup difference):
  - Position A covers names already extended down that gap further (exhaustion, KR-0113).
  - Position B covers up-extended names after the daily turn (back side, KR-0111), or weak names gapping through support into empty space (KR-0114).
  - WOLF on 28 March shows Position B failing at small cost (EV-R-20250329-021-a, EV-R-20250329-022-a).
- **Status:** EXPLAINED (answers ESC-TB-R-2025-03-a-01).

### CON-102 · Day 1 or day 2: which is the attack day after a daily turn?
- **Position A (January and October 2025):** "第一日break prior bar low 係最好既attack day" (the first day breaking the prior bar low is the best attack day) (EV-R-20250101-002-a, EV-R-20250108-005-a). CRML: "I saw so many time, first day turn, 90% going down ... im ready to crush opening drive" (EV-R-20251016-003-a).
- **Position B (September and October 2025):** he does not yet know how to handle daily over-extended up names, and "好多時, 我賺既係佢地既day 2" (many times I earn on their day 2) (EV-R-20250925-028-a). After the day-1 big-drop turn, he looks for bounce shorts in the following days with a stop at the high (EV-R-20250926-018-a). CRML, attacked on day 1, became his worst trade when the open ran against him (EV-R-20251016-008-a, EV-R-20251016-014-a).
- **Possible explanation:** evolution (more day-2 focus by September 2025), or a difference in stock type (the January examples are quantum names with a clean prior-bar-low break). Outcomes by day are not documented, so neither position can be tested from the archive.
- **Status:** OPEN.
- **Later evidence:** still open. TPET was planned short only on its first red day; later sheets plan day-2 shorts, and he reviews a day-2 bouncy ball short that he missed (LCID). Both days are still attacked. EV-R-20260305-007-a, EV-R-20260305-013-a, EV-S-20260205-003-c, EV-R-20260418-014-a

### CON-103 · "Back side": a prior-bar-low break or intraday lower highs?
- **Position A (January and April 2025):** back side starts when price breaks the prior daily bar low; a big drop without that break is "still not back side" (EV-R-20250106-001-a, EV-R-20250108-002-a, EV-R-20250429-004-a).
- **Position B (September 2024 to October 2025):** on 2024-09-30 a steady uptrend "turn to backside, become lower high lower low" (EV-R-20241001-012-a), and on 2025-10-07 "the first big red bar" can signal the turn to back side (EV-R-20251008-046-a), neither tied to a gap-up day. PONY on day 3 with a 21% news gap up: "this is classic daily turn if intraday show lower high lower low, -> back side" (EV-R-20250426-007-a).
- **Possible explanation:** Position A is his test. On PONY he took Position B back at the next session: the stock had fallen a lot, but never below the prior daily bar low, so it was "still not back side" (EV-R-20250429-004-a). On a gap-up day the prior bar low is far below, and he has then acted on the day's own structure (RZLV 2025-09-11, a failed opening drive, EV-R-20250912-020-a).
- **Status:** OPEN. Which marker governs on a given day is not stated, and CON-086 keeps the same term OPEN.
- **Later evidence:** leans to one side (A: daily back side needs a prior daily bar low break). Three later dates use the prior daily bar low as the daily back-side marker. No later gap-up day tests the intraday reading, and he also uses back side for intraday turns. EV-R-20251212-004-a, EV-R-20260107-003-a, EV-R-20260305-010-a

### CON-104 · After an index drop: buy the bounce or short early?
- **Position A (20 February 2025):** "spy, 我覺得愈急跌, 反彈既機會愈大" (the sharper SPY drops, the bigger the chance of a rebound); buy the strongest no-news names when SPY rebounds (EV-R-20250221-006-a, EV-R-20250221-009-a).
- **Position B (6 May 2025):** with "spy dropping huge" he shorted OGN and RGTI "very very earily", "far before the breakdown", with "huge size" (EV-R-20250507-008-a, EV-R-20250507-012-a, EV-R-20250507-014-a).
- **Possible explanation:** the same logic at different moments. He trades with index momentum while it lasts and turns at the index turn. On 6 May he took all profit on RGTI and went long at 9.20 because it was daily support and "that moment spy turn" (EV-R-20250507-007-a, EV-R-20250507-017-a), which is Position A applied in the same session.
- **Status:** EXPLAINED.

## Open questions and evidence gaps

1. **Regime measures:** there are no thresholds (how many failed bouncy balls or what gap-up/gap-down balance marks a regime). UNKNOWN.
2. **Index routine:** the index is mentioned on at least 14 of 187 ET dates with Oliver posts. Whether he checks it every day is UNKNOWN.
3. **Results by regime:** most taken trades lack a documented result, so whether adapting to the regime changed his results cannot be measured from this archive.
4. **CON-102 (day 1 versus day 2):** OPEN.
5. **15-minute chart:** a late-2025 change or an older habit? The evidence covers only September and October 2025.
6. **VWAP:** his own stance on VWAP as a filter, apart from the rules he attributes to lance, is UNKNOWN.
7. **Undefined terms:** "strong", "weak" and "over-extended" on the daily are used without numeric definitions. A chart-based study (advanced-chart-reviewer) could test whether the cases share measurable features.
8. **Two escalations, both answered:** ESC-TB-S-2024-12-a-01 (premarket "only" means that the same price-action reading applies before the open, not that daily chart and news do not count) and ESC-TB-R-2025-07-a-02 (the day-3 patterns come from another trader's method that he was studying).
9. **Late-period shift:** in November 2025 he judged swing trading of high-beta stocks to have better EV than his day trading (EV-R-20251125-009-a). It did not last: by March 2026 he had put swings aside (KR-1333, [Later_Evidence.md](Later_Evidence.md)).

<!-- later-evidence:start topic -->
## Later evidence (December 2025 to June 2026)

The rules above were frozen on evidence up to 30 November 2025. They were compared with the later months through the 60 master rules ([Holdout_Rule_Check.md](../06_Validation/Holdout_Rule_Check.md)); a rule that is not listed here gained nothing new. New rules: [Later_Evidence.md](Later_Evidence.md), [Support_After_a_Fall.md](Support_After_a_Fall.md).

| Rules here | What the later months add | Source |
|---|---|---|
| KR-0118 | **Adds.** Early entry over a shared pullback high; squeeze over the day-2 high; long after a collapse day that holds. | KR-1321, KR-1340 |
| KR-0128 | **Through KR-0002.** Being able to watch a name acts as a further near-gate: he does not enter what he cannot watch unless the odds are high, and then smaller (late January). | EV-R-20260424-012-a, EV-R-20260110-008-a, EV-R-20251218-017-a, EV-R-20260317-021-a |
| KR-0110 | **Through KR-0024.** A very strong open drive, or a premarket uptrend that breaks its high, can override the bigger-picture bias for the day. | EV-S-20260131-033-a, EV-R-20260305-013-a, EV-S-20260607-003-a, EV-R-20260310-005-a |
| KR-0115, KR-0114, KR-0117, KR-0119 | **Through KR-0025.** Room is also measured to non-chart references: an offering price acts as target and floor, and a market-cap-based fair-drop estimate shows whether room remains. | EV-R-20251204-020-a, EV-R-20251224-007-a, EV-R-20260214-012-a, EV-R-20260226-002-a |
| KR-0111, KR-0112, KR-0113 | **Through KR-0026.** Backside needs the daily bar to really break the prior low, with prior bar high as stop. He also waits for a 'backside' turn to go long after over-extended falls (DCH, 13 Feb). | EV-R-20251212-004-a, EV-R-20260107-003-a, EV-R-20260305-010-a, EV-R-20260305-019-a |
| KR-0107 | **Through KR-0030.** On a theme day he bought the laggard so as not to chase peers that had already gapped (a swing, not a day trade). A leveraged ETF can replace a wide-spread stock. | EV-R-20251204-030-a, EV-R-20251204-027-a, EV-R-20251202-008-a |
| KR-0127 | **Through KR-0036.** A measured-move area, or sheer extension in a range-bound name, can also locate an entry without a chart level. | EV-R-20260107-011-a, EV-R-20260130-008-a, EV-R-20260306-010-a, EV-R-20260113-032-a |
| KR-0120 | **Through KR-0037.** After a massive gap down, a premarket range with no opening selling supports a long against the gap. A name's own opening habit can replace the premarket structure. | EV-R-20251202-003-a, EV-R-20260320-010-a, EV-R-20260310-005-a, EV-R-20260116-005-a |
| KR-0124 | **Through KR-0038.** He calls the offering price the target every time on offering news. The expected reward set at entry then governs management: tighter near the target. | EV-S-20260211-003-a, EV-S-20251220-003-a, EV-R-20251224-005-a, EV-R-20260421-005-a |
| KR-0106, KR-0108 | **Through KR-0041.** When the index breaks down intraday and on the daily together, he turns the stock search to names that can be shorted on a breakdown. | EV-R-20260213-009-a, EV-S-20260607-003-a |
| KR-0123 | **Through KR-0042.** He describes trading from 9:00 to 2:00 (HKT evening onwards), regrets resting before an 11:52 setup, and reviews many midday and afternoon breakdowns. No 10:30 scan appears. | EV-R-20260130-012-a, EV-R-20260226-004-a, EV-S-20260320-068-a, EV-R-20251223-004-a |

Contradictions logged here, by June 2026: CON-102 still open, CON-103 leans to one side. Each block above has the details.
<!-- later-evidence:end topic -->

## Related documents

- [Stock_Selection.md](Stock_Selection.md): how names reach the watchlist, scanners, catalysts and Tier 1 gaps.
- [Entry_Logic.md](Entry_Logic.md): triggers and confirmation once the context is set.
- [Exit_Logic.md](Exit_Logic.md): targets, including daily levels, EMA and VWAP.
- [Risk_Management.md](Risk_Management.md): size by setup grade (KR-0600), boring-day sizing (KR-0620), later-session sizing (KR-0621), daily loss caps (KR-0617), and CON-040 on when to stop trading.
- [Psychology.md](Psychology.md): FOMO and discipline on low-opportunity days.
- Planned Phase 5 documents (not yet written): the setup encyclopedia, the decision hierarchy, no-trade conditions, exceptions and contradictions, and strategy evolution.
