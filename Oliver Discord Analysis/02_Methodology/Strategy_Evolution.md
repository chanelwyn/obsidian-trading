---
title: Strategy Evolution, August 2024 to June 2026
type: methodology
status: draft
version: 0.2
phase: 5
task_id: P5-EVO
generated_by: chronology-analyst
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, methodology]
---
# Strategy Evolution, August 2024 to June 2026

## 1. Purpose and scope

This document separates enduring principles from temporary adaptations in Oliver's documented method and states the most recent training-period view. It uses training material only (US trading date up to 2025-11-30) up to section 11; the section ‘Later evidence’ covers December 2025 to June 2026. It is a research reconstruction, not advice, and it makes no performance claim.

Conventions used throughout:

- Dates are US Eastern trading dates unless marked "posted" (Discord posting date in HKT or ET, stated). A review posted on 2025-10-05 HKT about 2025-10-03 is retrospective.
- ‘Oliver evidence’ means evidence records authored by `OLIVER` in `01_Data/Evidence.jsonl`; student-room items (`EV-S-`) written by Oliver count as Oliver evidence. Student statements are not used as evidence of method.
- Counts come from the merged data files (2,574 evidence records, 655 trades, 227 sessions); each count states its denominator. Digest and extraction summaries were used as leads only, and every principle cites evidence IDs that were looked up in `Evidence.jsonl`. For the principles marked HIGH, at least two cited messages were re-read in the original text with `show.py`.
- ‘Decision-time’ means `PRE_DECISION` or `DURING_EXECUTION`: the item describes what he knew or did at the time. Most were still posted after the session; *posted live* in the support timing lines counts those that were not.
- Classification of each change: **new principle**, **market-environment effect**, **thin evidence**, or a combination, with the reason given. Absence of evidence in a month is not treated as evidence of change.

## 2. Summary

- Core shape is stable for 15 months: daily context first, a stock that is "in play", easy and tradeable, a trigger at a structural level, a stop at the trigger bar. The enduring principles are KR-1100 to KR-1105.
- The largest dated change in emphasis is the direction mix: taken trades with a stated direction run short-heavy in 2024-09 to 2024-11 (14, 18 and 19 shorts against 2, 7 and 11 longs) and long-heavy from 2025-06 (for example 10 longs against 2 shorts in 2025-06, 15 against 9 in 2025-09). Oliver states the reasons himself: a deliberate decision on 2024-10-28 and the environment ("long, capi opp market", 2025-07-09), with a short-selling constraint added in 2025-08 (KR-1106, KR-1107).
- Four items are genuinely new principles stated by Oliver: daily over-extended names become central after Lance's back-side definition (2024-12-31 to 2025-01-06, KR-1108); volume x2 becomes the explicit capitulation trigger (2025-07-14 onwards, KR-1110); the ANTI / first lower-high short (2025-01-21, narrowed 2025-10-07, KR-1112); daily setups added to the playbook (2025-05-06, KR-1116).
- Capitulation moves from mostly short-the-top (2024) to mostly long-the-bottom (2025) without any statement that the short side was dropped; the last stated short-top position is that he cannot short the top (2025-10-20, KR-1109, CON-085).
- Several apparent changes are environment effects or thin evidence: the February 2025 bouncy-ball failure ("Adapt the Market", KR-1102, CON-100 in [Market_Context.md](Market_Context.md)), the June to August 2025 drop in breakdown records, the August 2025 gap, the March and September 2025 peaks in daily over-extended records.
- No setup is documented as formally abandoned. Labels go dormant (for example "capi short" after 2024-12-26, "easy play" after 2025-01-30) while the idea continues under other words (KR-1120).
- The latest documented view (2025-09 to 2025-11) adds: a gap framework with numbered cases, a four-stage market model with a playbook per stage, a news check before shorting a stock that has gapped down 50% or more, and, in the last two weeks of November, swing trading with overnight holds treated as one more playbook (KR-1121 to KR-1126). The swing item rests on about two weeks of evidence and may change the decision hierarchy; it is flagged for the coordinator.
- Evidence timing is uneven: in 2025-05 only 7 of 164 dated Oliver and student items are decision-time accounts; in 2025-01 it is 120 of 257. Months with low decision-time shares give Oliver's after-the-fact account only (Section 10).
- The QBTS replay (ESC-TB-R-2024-12-a-02) shows the 2024-12-23 session, posted three days later; see Section 6.1 and `08_Intermediate/Synthesis/P5-EVO/escalations.md`.
- Eight contradictions with dates are kept in Section 9 (CON-080 to CON-087); five earlier ones are cross-referenced (CON-100 to CON-104 in Market_Context).

## 3. Month-by-month timeline

### 3.1 Counts by month (trading date)

Source: `Evidence.jsonl`, `Sessions.jsonl`, `Trades.jsonl`. The 178 undated evidence records, the 12 trades dated before 2024-08 (a pre-archive case list with trade ids from 2019 and 2024-05) and 2 undated trades are excluded. ‘Taken by direction’ is long / short / other for trades with status `taken`; "other" includes `unknown`, `both` and `unclear`. "Raw labels" counts Oliver evidence items carrying a family of labels (the capitulation family merges "capi", "capitulation long", "daily capitulation" and similar; "bouncy ball" excludes labels ending in "short", which appear separately). Trade results are mostly undocumented: 502 of 655 trades have result `unknown` (153 have a stated result: 110 win, 34 loss, 7 mixed, 2 scratch, and stated results are biased towards trades Oliver chose to discuss), so no win rate is given or implied.

| Month | Oliver / student evidence | Sessions with review block / all | Trades (all) | taken | missed | unclear | other | Taken by direction (L/S/other) | Decision-time share | Most frequent raw labels (Oliver evidence items) |
|---|---|---|---|---|---|---|---|---|---|---|
| 2024-08 | 48 / 7 | 10 / 10 | 15 | 9 | 2 | 4 | 0 | 2/6/1 | 27% (15/55) | second day play 4, head and shoulder 3, breakdown short 3, capitulation family 3, daily over extended 2 |
| 2024-09 | 149 / 0 | 13 / 13 | 36 | 17 | 5 | 9 | 5 | 2/14/1 | 9% (14/149) | capitulation family 16, bouncy ball 10, daily over extended 5, opening drive 5, a+ 4 |
| 2024-10 | 193 / 0 | 20 / 20 | 59 | 25 | 17 | 16 | 1 | 7/18/0 | 9% (18/193) | bouncy ball 14, breakdown short 9, opening drive 8, breakout long 8, capitulation family 5 |
| 2024-11 | 161 / 0 | 16 / 16 | 60 | 35 | 11 | 13 | 1 | 11/19/5 | 23% (37/161) | capitulation family 18, breakdown short 6, breakout long 6, opening drive 5, bouncy ball 5 |
| 2024-12 | 116 / 12 | 9 / 12 | 30 | 13 | 3 | 11 | 3 | 8/4/1 | 44% (56/128) | capitulation family 10, bouncy ball 7, hold ask 4, daily over extended 3, daily breakout long 2 |
| 2025-01 | 170 / 87 | 19 / 19 | 62 | 33 | 4 | 6 | 19 | 17/15/1 | 47% (120/257) | capitulation family 13, bouncy ball 11, opening drive 8, bounce short 5, anti setup 5 |
| 2025-02 | 109 / 69 | 16 / 16 | 60 | 25 | 8 | 19 | 8 | 13/11/1 | 29% (52/178) | capitulation family 12, bouncy ball 10, chase short 4, lance 4, daily over extended 3 |
| 2025-03 | 66 / 12 | 7 / 8 | 23 | 9 | 1 | 10 | 3 | 4/2/3 | 12% (9/78) | daily over extended 9, c setup 5, bouncy ball 4, capitulation family 3, breakout long 3 |
| 2025-04 | 106 / 0 | 10 / 10 | 29 | 7 | 3 | 15 | 4 | 3/4/0 | 34% (36/106) | capitulation family 8, bouncy ball 6, opening drive 3, buy the turn 2, opening range 2 |
| 2025-05 | 164 / 0 | 17 / 17 | 40 | 18 | 8 | 9 | 5 | 10/8/0 | 4% (7/164) | opening drive 12, breakout long 12, small range at top 5, capitulation family 4, bouncy ball 3 |
| 2025-06 | 152 / 0 | 15 / 15 | 38 | 13 | 9 | 13 | 3 | 10/2/1 | 26% (39/152) | breakout long 19, capitulation family 11, min bar low 5, bouncy ball 5, daily over extended 4 |
| 2025-07 | 221 / 5 | 14 / 14 | 39 | 19 | 6 | 11 | 3 | 13/4/2 | 11% (24/226) | capitulation family 29, bouncy ball 10, huge ask breakout 4, dip buy 4, opening drive 4 |
| 2025-08 | 87 / 5 | 7 / 9 | 15 | 2 | 1 | 10 | 2 | 1/1/0 | 16% (15/92) | capitulation family 5, hold bid 3, breakout long 3, opening drive 3, play of the day 2 |
| 2025-09 | 157 / 5 | 19 / 19 | 57 | 25 | 6 | 18 | 8 | 15/9/1 | 9% (15/162) | bouncy ball 14, capitulation family 13, hold ask 9, opening drive 8, daily over extended 6 |
| 2025-10 | 229 / 9 | 21 / 21 | 68 | 23 | 10 | 22 | 13 | 15/8/0 | 20% (48/238) | capitulation family 25, opening drive 11, bounce short 9, lower high short 6, vol x2 6 |
| 2025-11 | 58 / 0 | 6 / 7 | 10 | 6 | 1 | 0 | 3 | 1/4/1 | 9% (5/58) | breakout long 2, opening drive 1, capi leg 1, break prior daily bar low 1, bouncy ball 1 |

Reading the table: the sessions without a review block are 3 in 2024-12, 1 in 2025-03, 2 in 2025-08 and 1 in 2025-11 (all others have one). The "other" trades in 2025-01 (19) are mostly student trades (10), hypothetical (5) and watched (3). Counts of trades fall in 2025-08 and 2025-11; whether Oliver traded less or the extraction found less is not documented (UNKNOWN).

### 3.2 Narrative by month

Each bullet names dominant setups, notable rule statements and regime notes, with evidence IDs. Regime context from [Market_Context.md](Market_Context.md) is cited by KR id (KR-0100 adapt to the regime; KR-0102 long/short balance follows the regime; KR-0103 earnings cycle; KR-0104 theme-driven waves of daily capitulations; KR-0109 the regime decides whether a pattern works).

**2024-08** (review archive starts 2024-08-19)
- Setups: head-and-shoulders reversal short on ASTS that failed (EV-R-20240820-004-a), "Most powerful Play: UPC Capitulation" (EV-R-20240821-004-a), IREN short-the-top with stepped covers (EV-R-20240830-007-a), second-day plays. Oliver names two bounce setups, "1 Capitulation 2 Form Higher lower (PDD is this case)" (EV-R-20240827-006-a) and says he has little interest in shorting these lows, so he waited for a bounce (EV-R-20240827-004-a).
- Regime: the session record for 2024-08-19 notes ‘Not much gap down; few interesting stocks’ (SES-20240819); taken trades are mostly short (6 of the 8 with a stated direction).

**2024-09**
- Setups: capitulation shorts and bouncy ball (the daily "same trade" short), daily over-extended appears for the first time as outside his playbook: "this is outside my playbook, But Im building it into my playbook" (EV-R-20240914-007-a) and "until I can make consistent money from daily over extended then I will talk more about this setup" (EV-R-20240914-013-a).
- Rules: a four-point VCP description (EV-R-20240912-003-a); the two-plan opening-drive rule (EV-R-20240914-010-a); "non earnning season -> more second day play, more daily over extended play, less fresh day bouncy ball play" (EV-R-20240914-017-a); capitulation is not good if the stock has news (EV-R-20240918-005-a); the front-side lesson after a bad day (EV-R-20241001-014-a, trading date 2024-09-30).
- Regime: non-earnings season (KR-0103); Chinese stocks' daily capitulation on 2024-09-30 (EV-R-20241001-001-a).

**2024-10**
- Setups: bouncy ball, breakdown shorts and long breakouts; the busiest month for review (20 sessions, 59 trades).
- Rules: "I have break my rule for 2 days 1 Find Easy and In play stock to trade" (EV-R-20241010-001-a), and the loss lesson that Chinese-name bouncy-ball shorts were outside his playbook because they showed no intraday weakness (EV-R-20241010-001-d); "sit and hold ... just stop at 2min bar low" (EV-R-20241017-019-a); OKLO daily over-extended short is "outside my normal easy money playbook" (EV-R-20241023-011-a); the decision to try more long-side breakouts (EV-R-20241029-002-a).
- Regime: the Chinese-name wave "now changed" on 2024-10-09 (EV-R-20241010-001-a).

**2024-11**
- Setups: capitulation (18 label items, 11 long / 19 short taken trades), long breakouts with a 1-minute breakout-bar stop (EV-R-20241111-012-a), 1-minute bar-low breakdown as the capitulation entry (EV-R-20241114-048-a).
- Rules and regime: "今日開始大選, be safe today again" (EV-R-20241105-008-a); ‘bouncy ball opportunities are fewer ... the capi I used to play has changed a bit’ (EV-R-20241113-031-a).

**2024-12**
- Setups: quantum names dominate evidence tickers (QBTS 22, RGTI 16, QUBT 13); "hold ask" appears first on 2024-12-12 (EV-R-20241213-013-a); the long side of capitulation first appears ("capi long", 2024-12-17, EV-R-20241218-018-a).
- Rules: lesson "lack of consideration of longer term capitulation and vol capitulation" (EV-R-20241205-025-a); Lance's view that a daily bar break is the back side (EV-R-20241220-010-a); on 2024-12-30 Oliver says his names were not scanner results but themes followed for a month (EV-S-20241231-004-a, posted live).
- Goals: easy-money trader to "home run trader" and size up to what the tape allows (EV-R-20241226-009-a, EV-R-20241226-003-a, EV-R-20241226-011-a).
- Regime: theme wave in quantum stocks (KR-0104); by 2024-12-26 the three had gone from in play to "no man land" (EV-R-20241227-002-a).

**2025-01**
- Setups: daily over-extended becomes central: "第一日break prior bar low 係最好既attack day" (EV-R-20250101-002-a), QBTS "daily Turn already when it break down daily prior bar low ... how lance define back side" (EV-R-20250106-001-a); gap-up near the daily high as a short spot, attributed to Steven Dux, "learn from different people" (EV-R-20250107-005-a, EV-R-20250107-007-a); ANTI named (EV-R-20250122-025-a); A+ capitulation defined (EV-R-20250123-017-a); NVDA as a market trigger (EV-R-20250128-016-a).
- Evidence: the richest month for decision-time material (87 student-room items).

**2025-02**
- Rules: "Adapt the Market is Fucking important" (EV-R-20250208-024-a, HIGH) and "no one method can 走天涯" (EV-R-20250208-034-a); "SMR after capi, lower high short ... need to study more" (EV-R-20250208-036-a); price capitulation means each bar bigger than the last, small bars mean price acceptance (EV-R-20250212-048-a); the range-at-top scan as a "new playbook ... match with bull market" (EV-R-20250214-016-a); TDOC and VTRS gap-downs into support, "can't blindly think short gap down bouncy ball stock" (EV-R-20250228-002-a).
- Regime: a strong market in which bouncy ball "not work" (CON-100).

**2025-03**
- Setups: daily over-extended (9 label items) and "C setup" grading (first label date 2025-03-20; EV-R-20250321-015-a).
- Rules and regime: "最近個市場有些少轉變 ... 比起review 咩trade 賺錢, 我覺得更有效的是留意現在什麼setup 最易賺錢" (EV-R-20250305-006-a); the daily over-extended turn setup (EV-R-20250305-008-a); gap-down over-extended names reframed as the daily over-extended setup (EV-R-20250312-010-a). Student evidence is 12 items; sessions 7 of 8 have reviews.

**2025-04**
- Setups: CORT study fixes the capitulation-long mechanics: "the breakdown 2 min prior bar low, can't push lower alert me to long and buy the turn" (EV-R-20250402-018-a, HIGH), 10 and 20 EMA and VWAP as targets (EV-R-20250402-014-a), "if you buy the turn, and the stock just slow ... 90% of time, you are wrong" (EV-R-20250402-024-a); "you have to pick the right stock" (EV-R-20250401-030-a, dated 2025-03-31).
- Regime: the FXI range acted as his opening range, and a break of a low was the signal to get ready to short Chinese stocks (EV-R-20250405-008-a, trading date 2025-04-04 per the record). 15 of 29 trades are `unclear` status, so the month's mix is poorly documented.

**2025-05**
- Setups: opening drive and long breakouts, range-at-top; WOLF, PONY, XYZ and PTIX are the most frequent tickers. Only 7 of 164 items are decision-time accounts, so the month is almost entirely Oliver's retrospective account.
- Rules: "i m trying to add daily setup in my playbook" (EV-R-20250507-019-a) with the reason he misses them (EV-R-20250507-024-a); five extra setups a month "已經非常bonus" (EV-R-20250506-008-a); failed day-low breakdown follow-through rule (EV-R-20250504-008-a); low-float mid-day breakouts need day volume above 100m (EV-R-20250506-016-a).

**2025-06**
- Setups: long breakouts (19 label items), range-at-top scan used live on NIO ("i just 10:30 want to end, and check what stock strong and range at top", EV-R-20250605-005-a, PRE_DECISION; "2min bar low just 0.01-0.02 below the entry price", EV-R-20250605-007-a); stop at the day low for an SMMT plan (EV-R-20250603-016-a); a long-breakout checklist (EV-R-20250607-016-a, HIGH).

**2025-07**
- Setups: capitulation (29 label items), huge-ask breakouts, dip buys; taken trades were 13 long and 4 short across all setups. Rules: "now i trade capitualtion, always look for the 2x vol as a signal for me to get in" (EV-R-20250715-016-a); "as lance said, if above vwap, don't short it unless it really capitulate" (EV-R-20250722-006-a); "一個好既capitulation 我發現一定一定要哂呢4點" (EV-R-20250725-005-a); the trading-hours remark (EV-R-20250714-012-a).
- Regime: "this is the long, capi opp market ... later will change to breakdown, bounce short market i believe but not now" (EV-R-20250710-048-a).

**2025-08**
- Thin month (9 sessions, 15 trades, 2 taken). "daily > pre market" (EV-R-20250805-005-a, HIGH); swing trading: "i don't know how I can play swing trading" (EV-R-20250805-013-a); the ANTI concept used on PSKY (EV-R-20250814-021-a); "now i more like long than short" after a shorting-access problem under SSR that he calls a "ban issue" (EV-R-20250830-009-a, CONTEXT_DEPENDENT). The reason for the low volume of records is not documented (UNKNOWN).

**2025-09**
- Setups: bouncy ball and hold-ask long plays (AIIO, posted live in the student room on 2025-09-24: EV-S-20250924-008-a); "no vol, no turn" (EV-R-20250903-004-a, HIGH); "vol x2 is so important" (EV-R-20250925-008-a, HIGH); daily over-extended with "我唔係好識點樣handle 佢地" (EV-R-20250925-028-a) and Day 2 as the profit day (EV-R-20250925-031-a); the rule for bouncy-ball breakdowns (EV-S-20251001-006-a, trading date 2025-09-30).
- Regime: the SSR and short-access constraint pushing him and his students towards longs (EV-R-20250830-009-a, EV-S-20250924-010-a).

**2025-10**
- Setups: capitulation long with price and volume x2 (EV-R-20251014-006-a, HIGH; EV-R-20251022-005-a, HIGH), bounce short and first lower-high short on daily over-extended names (EV-R-20251008-046-a, EV-R-20251008-053-a), gap cases 1 and 3 posted 2025-10-04 (EV-R-20251005-043-a, EV-R-20251005-049-a), "price rejection" (EV-R-20251009-029-a), the 123 low (EV-R-20251022-013-a), a stage model (EV-R-20251024-004-a), the "capi era" (EV-R-20251015-018-a).
- Regime: "EV shift ... short side +EV then short side become negative EV ... long side EV become higher" (EV-R-20251030-010-a); news database (EV-R-20251031-009-a).

**2025-11** (to 2025-11-25; nothing later in the training data)
- Setups: ZONE short after a 50% gap-down (EV-R-20251111-004-a), CYPH day-2 bouncy ball and breakout long (EV-R-20251114-011-a, EV-R-20251114-014-a), PSNY capi leg (EV-R-20251113-002-a).
- Rules and risk: news check after large gap-downs (EV-R-20251111-010-a), mindset and drawdown control (EV-R-20251113-007-a, EV-R-20251113-014-a), swing trading with overnight holds (EV-R-20251122-002-a, EV-R-20251125-009-a, EV-R-20251125-010-a). See Section 8.

## 4. Terminology timeline

Sources: `label_frequency.tsv` (first and last trading date per raw label, with record and date counts) and a script that takes the first and last posting date (ET) of Oliver evidence carrying each label. The two differ for retrospective labelling: "case 1" has a first trading date 2025-09-16 but was first posted 2025-10-04 (EV-R-20251005-061-a), because the case framework was applied to older examples after the fact. First and last are limited by extraction coverage, so "last use" means last documented use, not abandonment (KR-1120).

| Label (raw) | Records / dates | First to last trading date | First to last posted (ET) | Usage or meaning change | Key IDs |
|---|---|---|---|---|---|
| capitulation | 143 / 49 | 2024-05-13 (pre-archive case list) to 2025-10-30; live Oliver use from 2024-08-20 | 2024-08-21 to 2025-10-30 | Short-the-top in 2024 ("Most powerful Play: UPC Capitulation"); both directions named "upside" and "downside" from 2024-12-30; dominant long side in 2025; "over extended 唔等於Capitulation" 2025-10-21 | EV-R-20240821-004-a, EV-R-20251022-005-a |
| capi (shorthand) | 54 / 23 | 2024-09-25 to 2025-10-14 | 2024-09-26 to 2025-10-14 | Appears as shorthand in 2024-09; "capi era" 2025-10-14 | EV-R-20240926-008-a, EV-R-20251015-018-a |
| capi short / capi long | 6 / 2 and 13 / 5 | capi short 2024-11-06 to 2024-12-26; capi long 2024-12-17 to 2025-10-15 | capi short 2024-11-07 to 2024-12-26; capi long 2024-12-17 to 2025-10-15 | Complementary windows: the short suffix stops as the long suffix starts; the idea of shorting a top continues without the label (‘capi upside to capi downside’, 2025-10-20) | EV-R-20241107-013-a, EV-R-20241218-018-a, EV-R-20251021-016-a |
| bouncy ball | 123 / 57 | 2024-09-05 to 2025-11-13 | 2024-09-05 to 2025-11-13 | Used as an established term from first appearance (compared with another trade, not defined); short form dominant in 2024-09 to 2025-03; long and "at high" forms 2024-12 onwards; 2025-10-08 distinguished from "price rejection" | EV-R-20240906-001-c, EV-R-20251009-029-a, EV-R-20251114-011-a |
| bouncy ball short / long | 17 / 9 and 10 / 4 | short 2024-09-24 to 2025-03-03; long 2024-12-09 to 2025-09-24 | short and long as for trading date plus one day | Direction suffix used less after 2025-03; later direction is stated in the sentence | EV-R-20241010-001-d, EV-S-20250924-008-a |
| bounce short | 31 / 12 | 2025-01-02 to 2025-10-23 | 2025-01-06 to 2025-10-23 | Appears in 2025-01 with attribution to Steven Dux (2025-01-03) and recurs in 2025-09 and 2025-10 | EV-R-20250107-007-a, EV-R-20250106-014-a |
| hold bid / hold ask | 28 / 7 and 19 / 4 | hold bid 2024-09-13 to 2025-09-15; hold ask 2024-12-12 to 2025-10-03 | hold bid 2024-09-14 to 2025-11-02; hold ask 2024-12-13 to 2025-09-28 | Hold bid first used in the 2024-09 two-plan rule; hold ask arrives with the 4.20 QBTS example on 2024-12-12; "huge ask breakout" is a 2025 variant (8 / 3, 2025-07-07 to 2025-09-24) | EV-R-20240914-010-a, EV-R-20241213-013-a, EV-R-20250708-008-a |
| backside / back side | 11 / 7 and 11 / 8 | 2024-09-30 to 2025-10-23; 2024-11-18 to 2025-10-07 | 2024-09-30 to 2025-10-23; 2024-11-19 to 2025-10-07 | Meaning drifts: intraday "turn to backside, become lower high lower low" (2024-09-30) and a 2-min breakout confirming it (2024-11-18), then the daily prior-bar-low break after Lance (2024-12-19 and 2025-01-02), then "first big red bar" (2025-10-07) | EV-R-20241001-012-a, EV-R-20241119-008-a, EV-R-20241220-010-a, EV-R-20250106-001-a, EV-R-20251008-046-a; CON-086 |
| daily over extended | 34 / 15 | 2024-09-13 to 2025-09-30 | 2024-09-14 to 2025-09-30 | "outside my playbook" 2024-09/10 to central 2025-01 to ‘不太識handle’ 2025-09; "daily over extended turn" 2025-01-07 to 2025-06-24 (11 / 4); "over extended" 2024-11-13 to 2025-10-23 | EV-R-20240914-007-a, EV-R-20250101-002-a, EV-R-20250925-028-a |
| form higher lower, anti setup, lower high short, anti concept, anti trade | 3 / 1, 8 / 1, 15 / 4, 3 / 1, 4 / 1 | form higher lower 2024-08-26; anti setup 2025-01-21; lower high short 2025-02-07 to 2025-10-07; anti concept 2025-08-13; anti trade 2025-09-25 | as for trading date plus one day | One idea under four names; the name "Anti" (from 關鍵買賣點, ‘Key Buy/Sell Points’) arrives 2025-01-21 | EV-R-20240827-006-a, EV-R-20250122-025-a, EV-R-20250814-021-a, EV-R-20251008-046-a |
| second day play / day 2 / day3 play | 17 / 6; 12 / 6; 4 / 1 | second day play 2024-08-23 to 2025-10-09; day 2 2024-09-24 to 2025-10-15; day3 play 2024-10-29; day 1/2/3 2025-07-16 and 2025-09-25 | as for trading date plus one day | "Second day play" (2024) becomes "day 2" and then a three-day framework in 2025-07 and 2025-09 | EV-R-20240826-004-a, EV-R-20250925-031-a |
| easy play / easy money / best opp / most powerful play / play of the day | 10 / 4; 7 / 3; 6 / 4; 2 / 1; 4 / 2 | easy play 2024-10-03 to 2025-01-30; easy money 2024-09-20 to 2025-10-21; best opp 2024-09-13 to 2025-07-17; most powerful play 2024-08-20; play of the day 2025-08-12 to 2025-08-28 | best opp posted 2024-09-14 to 2024-11-13 in the evidence set | Hindsight naming of the day's best trade in 2024; "easy money" continues to 2025-10; "play of the day" is a 2025-08 wording | EV-R-20240821-004-a, EV-R-20241004-002-a, EV-R-20250131-031-a |
| a+ / a++ / c setup | 24 / 12; 7 / 5; 11 / 2 | a+ 2024-09-12 to 2025-10-08; a++ 2024-11-18 to 2025-05-21; c setup 2025-03-20 to 2025-05-23 | a+ 2024-09-12 to 2025-10-08 | "A+ breakout" as a hindsight tag from 2024-08-20, "A+" as a size grade from 2024-09-12 ("not many A+ opp for me to really size big", EV-R-20240913-001-a) and still in 2025-10 (EV-R-20251009-002-a); "C setup" appears for 2 dates in 2025 | EV-R-20240913-001-a, EV-R-20250321-015-a |
| day low breakdown / short every breakdown / short every break of day low | 17 / 8; 8 / 4; 3 / 3 | 2024-08-20 to 2025-02-14; 2025-01-28 to 2025-08-13; 2025-09-18 to 2025-10-03 | day low breakdown posted 2024-08-21 to 2025-02-17; short every breakdown 2025-01-30 to 2025-08-14 | The "short every" form arrives with Lance in 2025-01 and is restated as case 3 in 2025-09 and 2025-10 | EV-R-20250130-023-a, EV-R-20251005-049-a |
| low float breakout long / small range at top / range at top / huge ask breakout | 11 / 3; 9 / 4; 6 / 4; 8 / 3 | 2024-10-15 to 2025-05-05; 2024-11-14 to 2025-05-19; 2025-02-13 to 2025-06-04; 2025-07-07 to 2025-09-24 | range at top posted 2025-02-13 to 2025-06-05 | "Range at top" added as the 10:30 scan name on 2025-02-13; "huge ask" is a tape-based variant from 2025-07 | EV-R-20241115-023-a, EV-R-20250214-012-a, EV-R-20250708-008-a |
| vol capitulation / 2x vol / vol x2 | 3 / 1; 4 / 1; 13 / 6 | 2024-12-04; 2025-07-14; 2025-09-24 to 2025-10-21 | 2024-12-04; 2025-07-15; 2025-09-24 to 2025-10-21 | A lesson (2024-12) becomes a trigger (2025-07) and then the central test ("no vol, no turn", 2025-09) | EV-R-20241205-025-a, EV-R-20250715-016-a, EV-R-20250903-004-a |
| 1min bar low break / 2 min bar high break / min bar low | 4 / 2; 6 / 2; 8 / 3 | 2024-11-12 to 2024-11-13; 2025-04-07 to 2025-07-07; 2025-06-04 to 2025-06-10 | as for trading date plus one day | Timeframes alternate (CON-084). The raw label "min bar low" is probably the same term as "2min bar low" (the cited message reads "2min bar low"; INFERRED) | EV-R-20241114-048-a, EV-R-20250605-007-a |
| dip buy / pullback trade / first pullback / farmer skill | 9 / 3; 6 / 3; 3 / 2; 2 / 1 | dip buy 2025-07-15 to 2025-09-29; pullback trade 2025-01-16 to 2025-10-06; first pullback 2024-10-30 to 2024-11-08; farmer skill 2025-02-12 | dip buy posted 2025-07-16 to 2025-09-29 | "Buy the dip" 2024-09-06 and "low float pullback trade" 2025-01-16 are re-labelled "dip buy" in 2025-07 (see CON-260 in [SET-PULLBACK-LONG](Setups/SET-PULLBACK-LONG.md)) | EV-R-20250716-015-a, EV-R-20250930-012-a |
| price rejection | 3 / 1 | 2025-10-08 | first posted 2025-09-24 in an undated record | New contrast word, applied to GPUS on 2025-10-08: "this is not bouncy ball ... this is price rejection" | EV-R-20251009-029-a |
| case 1, case 3, tier 1 gap, stage 1234, 123 low | 5 / 3, 4 / 2, 5 / 1, 2 / 2, 4 / 1 | case 1 2025-09-16 to 2025-10-03; case 3 2025-09-18 to 2025-09-30; tier 1 gap 2025-10-07; stage 1234 2025-09-25 to 2025-10-23; 123 low 2025-10-21 | case 1 and case 3 first posted 2025-10-04; tier 1 gap 2025-10-07; 123 low 2025-10-21 | All new in 2025-09/10; the case numbering was applied after the fact | EV-R-20251005-061-a, EV-R-20251005-049-a, EV-R-20251024-004-a, EV-R-20251022-013-a |
| daily swing setup, swing trade classic setup, swing momentum breakout | 2 / 1, 2 / 1, 1 / 0 | 2025-01-15, 2025-08-04, undated (2025-10) | 2025-01-16, 2025-08-05, 2025-10-06 | First a missed idea (PCG "daily swing setup ... no need the tape"), then a classic setup he cannot yet play (2025-08), then ‘a new playbook’ (2025-10) and an executed overnight style (2025-11) | EV-R-20250805-013-a, EV-S-20251006-003-a, EV-R-20251122-002-a |

Labels that stop appearing in the data (last documented use, not necessarily abandonment): capi short 2024-12-26; easy play 2025-01-30; day low breakdown 2025-02-14; bouncy ball short 2025-03-03; anti setup 2025-01-21 (single date); c setup 2025-05-23; low float breakout long 2025-05-05; daily over extended turn 2025-06-24; best opp 2025-07-17. In each case the underlying idea is still stated later under another label (KR-1120).

## 5. Principles

Each principle carries a **Change class** line where it describes a change: *new principle* (Oliver states something he did not state before), *market-environment effect* (the same idea applied differently because conditions changed), *thin evidence* (too few dated items to say), or a combination. The ‘Support timing’ and "Period" lines were computed from the cited records (period uses trading dates; undated records are noted).

### 5.1 Enduring principles (stated or applied across the whole period)

### KR-1100 · The daily chart is read before the premarket and the intraday tape
- **Statement:** Oliver ranks the daily picture above the premarket picture ("daily > pre market") and builds bias, watchlist and setup choice from daily structure (over-extension, prior bar, day count) before looking for an intraday trigger. This is stated or applied in 2024-09, 2025-01, 2025-08 and 2025-09.
- **Type:** preference
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — one direct priority statement (2025-08-04) plus consistent daily-first statements on three other dates; no contrary statement found, but the ranking is stated once in so many words.
- **Applies when:** choosing stocks, bias and setup type; **Does not apply / limits:** the intraday tape can still veto or time a trade (see KR-0125, KR-0126 in [Market_Context.md](Market_Context.md)); the opening is a test of the daily thesis, not a replacement for it.
- **Evidence:** EV-R-20250805-005-a, EV-R-20250106-001-a, EV-R-20240914-007-a, EV-R-20250101-002-a, EV-S-20251001-006-a · **Charts:** IMG-b1540911eaae, IMG-574a10b77d7f
- **Counterexamples / exceptions:** none found in the items read; no systematic search of every premarket remark was made.
- **Support timing:** decision-time accounts 1, after the fact 4, posted live 1, on 5 dates · **Period:** 2024-09-13 to 2025-09-30

### KR-1101 · Trade the right stock: easy, in play, and wait for it
- **Statement:** Across the period Oliver restates that the stock matters more than the pattern: "Find Easy and In play stock to trade", "you have to pick the right stock ... don't stupid try short every day low or long every day high in ramdom stock", and, when nothing qualifies, "just wait the easy money come to my face". Selection came from tracking themes for weeks rather than from a scanner (2024-12-30), and names that stop being in play are dropped ("no man land").
- **Type:** mandatory condition (as he states it for his own trading), with discretion about what counts as easy
- **Classification:** EXPLICIT · **Confidence:** HIGH — direct statements on five separate dates (2024-10 to 2025-11), with behaviour posted live on 2024-12-30.
- **Applies when:** every day-trading decision; **Does not apply / limits:** he does not define "easy" numerically; the standard is his judgement of the day (see [Stock_Selection.md](Stock_Selection.md), KR-0202, KR-0203).
- **Evidence:** EV-R-20241010-001-a, EV-S-20241231-004-a, EV-R-20250401-030-a, EV-S-20251001-006-a, EV-R-20251111-017-a, EV-R-20251114-015-a, EV-R-20241227-002-a
- **Counterexamples / exceptions:** documented breaches, each followed by restating the rule: EV-R-20241010-001-a (2024-10-09, broke the rule for two days) and EV-R-20251111-011-a (2025-11-10, ZONE short called his own mistake).
- **Support timing:** decision-time accounts 1, after the fact 6, posted live 2, on 7 dates · **Period:** 2024-10-09 to 2025-11-13

### KR-1102 · Adapt to the market: no single method works in every regime
- **Statement:** Oliver states repeatedly that methods are regime-dependent and that stubbornness is the error: the earnings cycle changes the menu (2024-09-13), "Adapt the Market" (2025-02-07), ‘which setup is easiest now’ (2025-03-04), "long, capi opp market" (2025-07-09) and, in November 2025, ‘if your playbook cannot make money in this market, build a new playbook’ (2025-11-24).
- **Type:** discretionary judgement
- **Classification:** EXPLICIT · **Confidence:** HIGH — direct statements on six dates over 14 months, one of them HIGH-confidence in extraction and re-read in the original text.
- **Applies when:** assessing which setups to emphasise this week; **Does not apply / limits:** gives no numeric trigger for a regime change; compare CON-100 in [Market_Context.md](Market_Context.md) for the February 2025 case.
- **Evidence:** EV-R-20240914-017-a, EV-R-20250208-024-a, EV-R-20250208-034-a, EV-R-20250305-006-a, EV-R-20250710-048-a, EV-R-20251125-023-a
- **Counterexamples / exceptions:** none found; searched Oliver evidence for statements of one method working regardless of environment.
- **Support timing:** decision-time accounts 0, after the fact 6, posted live 0, on 5 dates · **Period:** 2024-09-13 to 2025-11-24

### KR-1103 · A turn needs a confirming sign, and the sign he names has changed over time
- **Statement:** He does not buy or short a "turn" on extension alone. The confirmation he names differs by date: after the front-side losses of 2024-09-30 he waits for lower highs ("wait it form LH"); on 2025-04-01 it is a failed break of the 2-minute prior bar low; "if you buy the turn, and the stock just slow and doesn't move, 90% of time, you are wrong" (2025-04-01); on 2025-09-02 "no vol, no turn"; on 2025-10-07 the first big red bar and then the first lower high. The unifying reading is mine.
- **Type:** preference
- **Classification:** INFERRED · **Confidence:** MEDIUM — each confirmation is an explicit statement, but the synthesis across setups is my inference and each statement is a single date.
- **Applies when:** capitulation, over-extended and reversal turns; **Does not apply / limits:** differs by setup, so it is not one rule (see KR-1110, KR-1112).
- **Evidence:** EV-R-20240827-004-a, EV-R-20241001-014-a, EV-R-20241001-019-a, EV-R-20250402-018-a, EV-R-20250402-024-a, EV-R-20250903-004-a, EV-R-20251008-046-a
- **Counterexamples / exceptions:** none found; the ELBM attempt to "catch the bottom and bounce with first momentum" on 2025-10-15 (EV-R-20251016-067-a) was not checked against a volume confirmation.
- **Support timing:** decision-time accounts 0, after the fact 7, posted live 0, on 5 dates · **Period:** 2024-08-26 to 2025-10-07

### KR-1104 · The stop sits at the trigger structure; the timeframe depends on the case
- **Statement:** Stops are placed at the structure that triggered the trade: the breakout bar's low, the 2-minute bar low when sitting a trend, the day low for strong-news or daily setups. The bar timeframe alternates between 1 and 2 minutes on every date range (2-minute on 2024-10-16, 1-minute on 2024-11-08 and 2024-11-13, 2-minute on 2025-04-01 and 2025-06-04), so the shift is not a supersession; no message states a rule that chooses between them (ESC-TB-R-2025-05-b-01, UNRESOLVED; CON-084).
- **Type:** context-dependent
- **Classification:** OBSERVED · **Confidence:** MEDIUM — explicit statements on five dates, but the choice of timeframe is not explained.
- **Applies when:** breakout longs (1-minute breakout bar), trend-sitting (2-minute), capitulation entry by 1-minute bar-low breakdown; **Does not apply / limits:** see KR-0608, KR-0609 and KR-0611 in [Risk_Management.md](Risk_Management.md) for the full stop framework.
- **Evidence:** EV-R-20241017-019-a, EV-R-20241111-012-a, EV-R-20241114-048-a, EV-R-20250402-018-a, EV-R-20250603-016-a, EV-R-20250605-007-a
- **Counterexamples / exceptions:** CON-084 (timeframe alternates without a stated condition).
- **Support timing:** decision-time accounts 2, after the fact 4, posted live 0, on 6 dates · **Period:** 2024-10-16 to 2025-06-04

### KR-1105 · He studies other traders' named methods, tests them, and attributes them
- **Statement:** From 2024-12 onward Oliver names the source of ideas he adopts and tells students to learn from several people: Lance (back side by the daily prior bar low, 2024-12-19; price capitulation, 2025-02-11; "if above vwap, don't short", 2025-07-21; "short the bounce top everytime when they are in backside", 2025-10-20), Steven Dux (gap-up bounce short, 2025-01-03), "關鍵買賣點" (Key Buy/Sell Points; ANTI on 2025-01-21, 123 low on 2025-10-21). An attribution does not make a method Oliver's own; it marks what he borrowed.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — attributions stated on at least six dates, one of them an explicit recommendation to learn from different people.
- **Applies when:** reading any setup carrying a third-party name; **Does not apply / limits:** how much of each borrowed method he later changed is only partly documented (CON-248 in [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md) for the SMB case).
- **Evidence:** EV-R-20241220-010-a, EV-R-20250107-007-a, EV-R-20250122-025-a, EV-R-20250212-048-a, EV-R-20250722-006-a, EV-R-20251021-016-a, EV-R-20251022-013-a
- **Counterexamples / exceptions:** none found; searched Oliver evidence for third-party attributions that Oliver later disowned.
- **Support timing:** decision-time accounts 0, after the fact 7, posted live 0, on 7 dates · **Period:** 2024-12-19 to 2025-10-21

### 5.2 Added, refined or changed principles

### KR-1106 · The direction mix moves from short-heavy to long-heavy, by decision and by environment
- **Statement:** On 2024-10-28 Oliver decides to "try to do more long side breakout" because the market changes every month. Later statements tie direction to the environment: the range-at-top scan is a "new playbook ... match with bull market" (2025-02-13); "this is the long, capi opp market ... later will change to breakdown, bounce short market" (2025-07-09); and on 2025-10-29 "the EV shift ... short side become negative EV ... long side EV become higher". Taken trades with a stated direction: 14 short against 2 long in 2024-09, 19 against 11 in 2024-11, 15 against 17 in 2025-01, 2 against 10 in 2025-06, 4 against 13 in 2025-07, 9 against 15 in 2025-09, 7 against 15 in 2025-10, then 4 short against 1 long in 2025-11.
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — direct statements on four dates plus trade counts that agree.
- **Change class:** new principle (a deliberate decision on 2024-10-28) followed by market-environment effect (bull market, later short-side EV); see KR-0233 in [Stock_Selection.md](Stock_Selection.md) and KR-1107.
- **Applies when:** weighing the long and short books; **Does not apply / limits:** counts are of extracted trades and many have unclear status; direction flips back in 2025-11 (4 short, 1 long taken).
- **Evidence:** EV-R-20241029-002-a, EV-R-20250214-016-a, EV-R-20250710-048-a, EV-R-20251030-010-a
- **Counterexamples / exceptions:** the 2025-07-09 statement itself expects a return to short-side conditions; 2025-02 still has 11 shorts against 13 longs among taken trades.
- **Support timing:** decision-time accounts 0, after the fact 4, posted live 0, on 4 dates · **Period:** 2024-10-28 to 2025-10-29

### KR-1107 · Short-access limits under SSR tilt his own and his students' book towards longs (2025-08 to 2025-09)
- **Statement:** On 2025-08-29 Oliver says he now prefers long to short after what he calls a "ban issue" at "CS" and finds it "almost impossible to get enough share in SSR mode"; on 2025-09-24 he tells a student who cannot short on a retail platform to "focus more on long setup".
- **Type:** context-dependent
- **Classification:** CONTEXT_DEPENDENT · **Confidence:** LOW — two items, one an extraction-level paraphrase of an unexplained reference ("CS") and one a reply to a student's platform limit.
- **Change class:** market-environment (execution) effect, thin evidence. It explains part of KR-1106 in 2025-09 but is not the only reason Oliver gives.
- **Applies when:** the stock is under SSR or cannot be borrowed in size; **Does not apply / limits:** says nothing about days without these limits.
- **Evidence:** EV-R-20250830-009-a, EV-S-20250924-010-a
- **Counterexamples / exceptions:** none found; the shorts of 2025-10 (7 taken) show he still shorts when access allows.
- **Support timing:** decision-time accounts 0, after the fact 2, posted live 1, on 2 dates · **Period:** 2025-08-29 to 2025-09-24

### KR-1108 · Daily over-extended names: outside the playbook, then central, then an admitted gap
- **Statement:** Stage 1 (2024-09-13, 2024-10-22): "outside my playbook, But Im building it into my playbook" and "until I can make consistent money from daily over extended then I will talk more about this setup". Stage 2 (2024-12-31 and 2025-01-02): "第一日break prior bar low 係最好既attack day" and the daily turn when a stock breaks its prior daily bar low, "how lance define back side". Stage 3 (2025-09-25 and 2025-10-07): "我唔係好識點樣handle 佢地, 仲要諗緊", and a narrowing: with intraday over-extension only he does not want to short the lower high, with daily over-extension too "EV 值博好多".
- **Type:** discretionary judgement
- **Classification:** EXPLICIT · **Confidence:** HIGH — for stage 2, two HIGH-confidence statements on two dates (2024-12-31 and 2025-01-02, the second pre-decision); stages 1 and 3 are single-date MEDIUM statements.
- **Change class:** new principle (stage 2, learned from Lance) and a refinement (stage 3). The peaks of March and September 2025 (9 and 6 label items) read as environment waves of over-extended names (KR-0104) and thin evidence.
- **Applies when:** a stock extended many days on the daily; **Does not apply / limits:** he links over-extension to a turn only when the daily bar breaks; "over extended 唔等於Capitulation" (KR-1111). See CON-080 and CON-081.
- **Evidence:** EV-R-20240914-007-a, EV-R-20240914-013-a, EV-R-20241023-011-a, EV-R-20250101-002-a, EV-R-20250106-001-a, EV-R-20250305-008-a, EV-R-20250925-028-a, EV-R-20251008-053-a · **Charts:** IMG-b1540911eaae, IMG-574a10b77d7f
- **Counterexamples / exceptions:** EV-R-20250925-028-a (stage 3 admission) against the stage 2 emphasis; the OKLO "outside my normal easy money playbook" statement of 2024-10-22 is the stage 1 counterpart.
- **Support timing:** decision-time accounts 1, after the fact 7, posted live 1, on 7 dates · **Period:** 2024-09-13 to 2025-10-07

### KR-1109 · Capitulation is mostly short-the-top in 2024 and mostly long-the-bottom in 2025
- **Statement:** "Capitulation" starts as a top: "Most powerful Play: UPC Capitulation" (2024-08-20) and IREN "I short the top" (2024-08-29). The long side appears as "capi long" on 2024-12-17 and dominates from 2025-07. Among trades whose labels contain "capi" (all statuses): 2024-09 8 short and 0 long, 2024-11 13 short and 2 long, 2025-01 12 short and 5 long; 2025-07 2 short and 10 long, 2025-09 3 short and 7 long, 2025-10 1 short and 13 long. He says in 2024-11 that ‘the capi I used to play has changed a bit’, calls 2025-10 the "capi era" for longs, and on 2025-10-20 that he cannot short the top ("唔識short 個頂").
- **Type:** context-dependent
- **Classification:** OBSERVED · **Confidence:** MEDIUM — the flip is observed in extracted trade labels and dated statements; the reason is only partly stated (environment, CON-085).
- **Change class:** market-environment effect plus learning; there is no statement that the short side was dropped, and the checklist of 2025-07-24 is written for the upside (short) case.
- **Applies when:** reading any "capi" record by its date and direction; **Does not apply / limits:** the label alone does not give direction before 2024-12 (both "capi short" and plain "capi" exist).
- **Evidence:** EV-R-20240821-004-a, EV-R-20240830-007-a, EV-R-20241113-031-a, EV-R-20241218-018-a, EV-R-20251015-018-a, EV-R-20251021-016-a
- **Counterexamples / exceptions:** the 2025-07-24 four-point checklist describes shorting a daily capitulation into resistance (EV-R-20250725-005-a), written in the month that long capitulation dominated.
- **Support timing:** decision-time accounts 1, after the fact 5, posted live 0, on 6 dates · **Period:** 2024-08-20 to 2025-10-20

### KR-1110 · Volume x2 becomes the explicit capitulation trigger (2025-07 to 2025-10)
- **Statement:** The first lesson is "lack of consideration of ... vol capitulation" (2024-12-04). On 2025-07-14 he says "now i trade capitualtion, always look for the 2x vol as a signal for me to get in"; on 2025-07-24 a good capitulation needs four points including "Vol x2 x3"; on 2025-09-02 "Capitulation must look at Vol ... no vol, no turn"; on 2025-09-24 "vol x2 is so important ... this is huge signal for me"; on 2025-10-13 five red daily bars, the fifth into daily support, intraday volume x2, target EMA and VWAP. With volume he can "size up bigger" (2025-09-02).
- **Type:** mandatory condition (for his full-size capitulation trades, as he states it)
- **Classification:** EXPLICIT · **Confidence:** HIGH — direct statements on five separate dates, three re-read in the original text.
- **Change class:** new principle (a lesson in 2024-12 hardens into a trigger in 2025-07), with a market-environment component (the "long, capi opp market"); see KR-0624 in [Risk_Management.md](Risk_Management.md).
- **Applies when:** capitulation turns; **Does not apply / limits:** crowded names need relative volume (KR-1111); not applied to his earlier shorts of 2024.
- **Evidence:** EV-R-20241205-025-a, EV-R-20250715-016-a, EV-R-20250725-005-a, EV-R-20250903-004-a, EV-R-20250903-008-a, EV-R-20250925-008-a, EV-R-20251014-006-a
- **Counterexamples / exceptions:** EV-R-20251015-042-a (waiting for x2 on a crowded stock misses the move); EV-R-20251016-067-a (ELBM attempt, volume not checked).
- **Support timing:** decision-time accounts 0, after the fact 7, posted live 0, on 6 dates · **Period:** 2024-12-04 to 2025-10-13

### KR-1111 · Over-extension is not capitulation; crowded names need relative volume (2025-10)
- **Statement:** On 2025-10-21 Oliver separates the two ideas: "over extended 唔等於Capitulation ... price 沒有x2 ... vol 沒有x2 ... 沒有price and vol capitulation 就咁沖入去好難會有大幅同快既反彈". On 2025-10-14 on a very crowded stock waiting for x2 volume would miss the move, so a beginner can "just only focus vol x2 capi".
- **Type:** disqualifier and context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — two dates, both retrospective, one marked CONTEXT_DEPENDENT in extraction.
- **Change class:** refinement of KR-1110, not a new setup.
- **Applies when:** a long into daily support after a run of red bars; **Does not apply / limits:** unclear how he judges "crowded" (stated once).
- **Evidence:** EV-R-20251022-005-a, EV-R-20251015-042-a, EV-R-20251015-018-a, EV-R-20251031-006-a
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 0, after the fact 4, posted live 0, on 3 dates · **Period:** 2025-10-14 to 2025-10-30

### KR-1112 · The lower-high turn: "form higher lower", ANTI, "first lower high short"
- **Statement:** One idea under changing names: "wait it form LH" (2024-09-30), "Form Higher lower" as one of two bounce setups (2024-08-26), "ANTI setup from 關鍵買賣點" defined on 2025-01-21 ("this is new setup i want to talk about"), the "Anti concept" with a big red bar breaking the prior bar low as trigger (2025-08-13), and on 2025-10-07 restated as the first lower-high short, "so called Anti", after "daily over extended, then intraday over extended ... the first big red bar".
- **Type:** discretionary judgement
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — the naming date is HIGH-confidence but each later step is a single date.
- **Change class:** new principle stated once (2025-01-21) on a precursor that existed in 2024; later narrowing is thin evidence.
- **Applies when:** over-extended stocks after the first big red bar; **Does not apply / limits:** with intraday over-extension only he does not want to lower-high short (KR-1108).
- **Evidence:** EV-R-20240827-006-a, EV-R-20241001-019-a, EV-R-20250122-025-a, EV-R-20250208-036-a, EV-R-20250814-021-a, EV-R-20251008-046-a, EV-R-20251008-053-a
- **Counterexamples / exceptions:** none found; searched the label families "anti", "lower high" and "form higher lower".
- **Support timing:** decision-time accounts 0, after the fact 7, posted live 0, on 6 dates · **Period:** 2024-08-26 to 2025-10-07

### KR-1113 · Bouncy-ball short conditions tighten in steps after failures and a strong market
- **Statement:** The short form needs more conditions each time it fails: Chinese-name shorts without intraday weakness were "outside my playbook" and "over trading" (2024-10-09); "Adapt the Market" when a strong market made it "not work" (2025-02-07); gap-downs into daily support are not blind shorts (2025-02-27); over-extended gap-downs are reframed as the daily over-extended setup (2025-03-11); and ‘if not gap down, or daily over extended up trend, I won't look for a bouncy ball breakdown’ (2025-09-30).
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — each step is one date, all retrospective.
- **Change class:** refinement of one principle plus a market-environment effect in 2025-02 (CON-100 in [Market_Context.md](Market_Context.md)).
- **Applies when:** a bouncy-ball breakdown short; **Does not apply / limits:** says nothing about the long form (for exhaustion gaps see KR-0113 in [Market_Context.md](Market_Context.md)).
- **Evidence:** EV-R-20241010-001-d, EV-R-20250208-024-a, EV-R-20250228-002-a, EV-R-20250312-010-a, EV-S-20251001-006-a
- **Counterexamples / exceptions:** CON-100: two weeks after "not work" he posts perfect examples.
- **Support timing:** decision-time accounts 0, after the fact 5, posted live 1, on 5 dates · **Period:** 2024-10-09 to 2025-09-30

### KR-1114 · Breakdown shorts: restraint on stretched names, then a numbered gap framework
- **Statement:** On 2024-10-22 a daily over-extended breakdown is "outside my normal easy money playbook"; on 2025-01-27 he waits for the NVDA bouncy-ball day-low break and then shorts "everything I can"; on 2025-03-31 "don't stupid try short every day low ... in ramdom stock"; on 2025-05-02 what matters after a failed day-low breakdown is the follow-through. On 2025-10-04 he posts numbered cases: case 1 (gap up, premarket higher low, short its opening-drive breakdown) and case 3 (gap up, no run, ‘short every break of the day low’), with BITF (2025-09-18) and NUAI (2025-09-30) as examples.
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — explicit statements, but the case numbers were applied to older examples after the fact (posted 2025-10-04) and the evidence for each is a single date.
- **Change class:** refinement and a new formalisation of older practice (thin evidence); not a reversal (CON-087, CON-101 in [Market_Context.md](Market_Context.md)).
- **Applies when:** a stock in a back-side state after a gap; **Does not apply / limits:** case 4 and large gap-downs: "no longer over extended then no need to chase short" (EV-R-20251005-075-a).
- **Evidence:** EV-R-20241023-011-a, EV-R-20250128-016-a, EV-R-20250401-030-a, EV-R-20250504-008-a, EV-R-20251005-043-a, EV-R-20251005-049-a, EV-R-20251005-057-a, EV-R-20251005-069-a, EV-R-20251005-075-a
- **Counterexamples / exceptions:** CON-087.
- **Support timing:** decision-time accounts 1, after the fact 8, posted live 0, on 7 dates · **Period:** 2024-10-22 to 2025-10-03

### KR-1115 · Range-at-top and the 10:30 scan become a named playbook (2025-02-13)
- **Statement:** A "small range at top" was named on 2024-11-14 on a missed NU example. On 2025-02-13 the scan is made a routine: check the strongest list at 10:30 ET for stocks ranging near the top, called "new playbook ... match with bull market". On 2025-06-04 the routine finds NIO, as told in a review posted after the session ("i just 10:30 want to end, and check what stock strong and range at top").
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — three dates, only one pre-decision.
- **Change class:** new principle (a scan and time-of-day practice), possibly tied to the bull market he names; the definition of the pattern did not change.
- **Applies when:** around 10:30 ET on strong-market days; **Does not apply / limits:** see KR-0123 in [Market_Context.md](Market_Context.md).
- **Evidence:** EV-R-20241115-023-a, EV-R-20250214-012-a, EV-R-20250214-016-a, EV-R-20250605-005-a
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 1, after the fact 3, posted live 0, on 3 dates · **Period:** 2024-11-14 to 2025-06-04

### KR-1116 · Daily setups are added to the playbook (2025-05) and the day-1, day-2, day-3 view is restated (2025-09)
- **Statement:** On 2024-10-29 he already quotes a day 1 / 2 / 3 breakdown pattern from an earlier Patreon post. On 2025-05-06 he writes "i m trying to add daily setup in my playbook" and calls PONY's daily breakout "my new playbook area", explaining that he misses these because he ‘normally only focus day 1 or day 2’; five extra setups a month would be "非常bonus". On 2025-09-25 he says he earns on day 2, finds day 1 hard to catch, and asks "how to catch the day 1".
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — explicit on three dates; decision-time accounts are nearly absent for May 2025 (7 of 164 items).
- **Change class:** new principle (a deliberate addition on 2025-05-06) and refinement (September). See CON-081 for the day-1 versus day-2 tension and CON-102 in [Market_Context.md](Market_Context.md).
- **Applies when:** a daily setup on day 1, 2 or 3 of a move (KR-0118); **Does not apply / limits:** entry rules for these are not stated beyond the examples.
- **Evidence:** EV-R-20241030-007-a, EV-R-20250506-008-a, EV-R-20250507-019-a, EV-R-20250507-024-a, EV-R-20250925-031-a, EV-R-20250926-010-a
- **Counterexamples / exceptions:** EV-R-20250101-002-a (day 1 as the best attack day, 2024-12-31).
- **Support timing:** decision-time accounts 0, after the fact 6, posted live 2, on 4 dates · **Period:** 2024-10-29 to 2025-09-25

### KR-1117 · The review question shifts to ‘which setup is easiest now’, and the stage model and news database are begun
- **Statement:** On 2025-03-04: ‘rather than reviewing which trades made money, I think it is more effective to watch which setup currently makes money most easily’. On 2025-10-23 a watchlist post says the market cycles through stages 1-2-3-4, each with its own playbook (strong stage 2: breakout or pullback long; over-extended: front-side short that he 仲係做唔到 (‘still cannot do’, translated) or back-side), and on 2025-10-29 he is building "slowly" a database of news that moves a stock for the whole day.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** LOW — three single statements. The stage-model post was read in the original screenshot after the freeze (IMG-5d1f064ec92f); it confirms the summary.
- **Change class:** new practice, thin evidence. The stage model, if confirmed by further evidence, may bear on the decision hierarchy; flagged to the coordinator.
- **Applies when:** weekly planning; **Does not apply / limits:** the post names playbooks for a strong stage 2 and for the over-extended phase only; stages 1, 3 and 4 are not described.
- **Evidence:** EV-R-20250305-006-a, EV-R-20251024-004-a, EV-R-20251031-009-a
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 0, after the fact 3, posted live 0, on 3 dates · **Period:** 2025-03-04 to 2025-10-30

### KR-1118 · Sizing emphasis: ‘size up my strengths’ (2024-12) and ‘control the drawdown’ (2025-11)
- **Statement:** On 2024-12-26 he sets goals to become a "home run trader" and to ‘find my strengths, then keep on sizing up’, practising to see how much the tape would have allowed. On 2025-11-13 he says a good day needs only one opportunity if you "size in and 把握", while after a drawdown he shut down early, a loss ‘cannot exceed a certain % of net worth’, and on 2025-11-24 he states a small fixed maximum daily day-trading loss (amount in the cited record).
- **Type:** discretionary judgement
- **Classification:** INFERRED · **Confidence:** LOW — I read the two as different emphases, not a reversal: both periods say to size up when the opportunity is clear.
- **Change class:** thin evidence; the November statements may reflect the drawdown described in that month (see [Psychology.md](Psychology.md), KR-0809, KR-0812).
- **Applies when:** reading sizing statements by date; **Does not apply / limits:** no sizing rule with numbers is stated in either period.
- **Evidence:** EV-R-20241226-003-a, EV-R-20241226-011-a, EV-R-20251114-015-a, EV-R-20251113-014-a, EV-R-20251125-008-a, EV-R-20251113-002-d
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 0, after the fact 6, posted live 0, on 4 dates · **Period:** 2024-12-26 to 2025-11-24

### KR-1119 · Trading window and the role of scalps: a possible loosening of the 10:30 limit (2025-06 to 2025-07)
- **Statement:** In 2025-06 the 10:30 scan marks the end of his session ("i just 10:30 want to end"); on 2025-07-11 he says "平時係我炒到1030 都限制自己" and that, trading while chatting with others, he will trade to 1:30. A further statement of a higher daily target is recorded with its numbers withheld.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** LOW — one date for the change; the reason (a social or teaching format) is not established.
- **Change class:** thin evidence; compare CON-060 in [Psychology.md](Psychology.md) and CON-277 in [SET-RANGE-SCALP](Setups/SET-RANGE-SCALP.md); see CON-083.
- **Applies when:** reading session-length statements by date; **Does not apply / limits:** no later statement shows whether the longer window persisted.
- **Evidence:** EV-R-20250605-005-a, EV-R-20250714-012-a, EV-R-20250714-014-a
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 1, after the fact 2, posted live 0, on 2 dates · **Period:** 2025-06-04 to 2025-07-11

### 5.3 Abandoned or dormant approaches

### KR-1120 · No setup is documented as abandoned; dormant labels continue as ideas under other words
- **Statement:** Nine labels have a last documented use well before the end (Section 4), but none is followed by a statement that Oliver stopped using the idea. Examples: "capi short" ends 2024-12-26 yet he describes short-the-top and the back-side bounce short on 2025-10-20; "day low breakdown" ends 2025-02-14 and returns as ‘short every break of the day low’ (case 3) in 2025-09/10; "bouncy ball short" ends 2025-03-03 and its conditions are restated on 2025-09-30; "anti setup" is one date and is restated as the first lower-high short on 2025-10-07.
- **Type:** practice
- **Classification:** INFERRED · **Confidence:** MEDIUM — a negative result: a keyword search of Oliver's evidence for "no longer", "anymore", "abandon", "放棄", "唔再", "不再" and similar found 7 records, none about dropping a setup (the hits concern individual stocks or trades); absence of a statement is not proof of continued use.
- **Change class:** thin evidence for every ‘disappearance’; the label counts per month are small and extraction coverage varies.
- **Applies when:** reading ‘last used’ dates in Section 4; **Does not apply / limits:** the trade counts show actual falls in use (for example breakdown records fall to 2, 1 and 3 in 2025-06 to 2025-08), which Oliver attributes to the environment ("long, capi opp market").
- **Evidence:** EV-R-20251021-016-a, EV-R-20251005-049-a, EV-S-20251001-006-a, EV-R-20251008-046-a, EV-R-20250710-048-a
- **Counterexamples / exceptions:** none found; searched as described above.
- **Support timing:** decision-time accounts 0, after the fact 5, posted live 1, on 5 dates · **Period:** 2025-07-09 to 2025-10-20

## 6. Student-room discussion and Oliver's later reviews

Student-room (`S-`) items by Oliver are mostly posted live (a live remark, a screen share, a chart posted during the session); his reviews (`R-`) are written after the session. A join of Oliver's student-room evidence (PRE_DECISION or DURING_EXECUTION) to Oliver's later review evidence on the same ticker found 5 ticker-dates reviewed on the same trading date and 10 within 1 to 10 days. The extraction covers the student room unevenly (student-room evidence per month: 2024-08 7, 2024-12 12, 2025-01 87, 2025-02 69, 2025-03 12, and 9 or fewer in other months), so these links are concentrated in 2024-12, 2025-01 and 2025-09 to 2025-10. Message IDs cited here are posting dates (HKT) and can be one day after the ET trading date (an item posted at 00:20 HKT on 24-Dec is from 11:20 ET on 23-Dec).

### 6.1 QBTS, 2024-12-23 live remark, 2024-12-26 replay (ESC-TB-R-2024-12-a-02, RESOLVED)

- **Live (student room, 23-Dec 11:19 to 11:24 ET, posted 24-Dec HKT):** a student (STU-006, not evidence of method) says QBTS looks the easiest to trade and that he only understands "7.42 要做SHORT"; Oliver says he likes QBTS (‘reason stated in watchlist discord’) and "i like the prior bar high, failed" (EV-S-20241224-016-a; message IDs S-20241224-014 to S-20241224-019). The same conversation has Oliver saying he would look at SOUN if the quantum names were absent.
- **Later (posted 26-Dec HKT):** Oliver replies "It's ok you only understand 7.4 short, that is easy money" (EV-S-20241226-001-a); another student asks whether it was ‘a 2-minute bouncy ball breakout around 7.41 plus red prints’ (EV-S-20241226-002-a, student, UNVERIFIED); Oliver answers "i already forget the tape that day ... i remember the chart already bouncy ball ... can't bounce ... so i only thinking short ... high chance will breakdown ... rgti that moment also drop big" (EV-S-20241226-003-a). In the review channel he posts frames of a screen-recorded replay at 09:35:20 to 09:35:29 with the sentence "let say i want to buy this capi long" and the hypothetical that in those seconds he could size up to 40k shares, with a 0.10 rise in three seconds worth about 4k (EV-R-20241226-017-a; messages R-20241226-017 to R-20241226-023). Oliver's own review of 26-Dec says that day was hard because the quantum names had gone from in play to "no man land" (EV-R-20241227-002-a).
- **Date of the replay:** the frames show previous close (PCL) 6.44, regular-session range 8.03 to 7.42, last 7.455 (+1.015, 15.8%) and the flag S.SSR at clock 09:35:23 (IMG-597225a2e558, IMG-319b74fa4123, IMG-a060a2f4a98a, IMG-bc8cfdb6a27f). The trading date is 2024-12-23 (ET), with medium-high confidence, for five reasons: (1) the frames were posted at 16:48 HKT on 26-Dec, 03:48 ET, before the 26-Dec open, so 26-Dec is excluded; (2) the previous close 6.44 matches the close of the 20-Dec daily bar (body top measured at about 6.43 on the web chart IMG-b1540911eaae, the bar after the 19-Dec red bar), and the 19-Dec DAS chart shows 6.37 only as a last-price tag (IMG-574a10b77d7f), so 6.44 versus 6.37 is a source discrepancy not explained in the archive; (3) 20-Dec is excluded because that bar opened about 5.85 with a high of about 7.9, below the replay's 8.03 session high, and 24-Dec would have a previous close near 8.1 to 8.2; (4) the SSR flag fits because the 20-Dec low (about 5.6) was more than 10% below 6.37, which carries SSR into the next session; (5) the day low of 7.42 at 09:35 is the level the student named on 23-Dec, and 23-Dec's later low (about 7.05) is below it. The remaining weakness: the bars were read by pixel measurement and the bar-to-date mapping on that chart has one unexplained missing day further right, so the date rests on adjacency to the 20-Dec bar.
- **How a live remark was later explained:** "prior bar high, failed" and ‘bouncy ball that cannot bounce’ is the same short reading in both places; the replay is used on 26-Dec for a different purpose, sizing against the tape (Goal 2 of the 26-Dec goals, EV-R-20241226-011-a). There is no daily review of 23-Dec itself (SES-20241223 has no review block), so the explanation is spread over replies and the replay.
- **Temporal flags:** posting date 2024-12-26 HKT, trading date and chart date 2024-12-23; EV-S-20241226-002-a and EV-S-20241226-003-a carry `trading_date` 2024-12-26 although they discuss the earlier session (data-engineer to review).

### 6.2 Other links (live item, later review, how it was explained)

| Trading date (live) | Ticker | Live student-room item | Later review item (posted) | How the live item was later explained |
|---|---|---|---|---|
| 2024-12-09 | XPEV and Chinese names | EV-S-20241210-003-a: watchlist screenshot, "actually I will watch all chinese name", "look for the strongest to play in open" (PRE_DECISION) | EV-R-20241210-026-a: XPEV forming a bouncy ball long with the XPEV and FXI 2-minute charts (posted 2024-12-10 to 11) | The rule to play the strongest Chinese name at the open is shown producing an XPEV bouncy-ball long, with the FXI chart as context. May bear on ESC-TB-R-2024-12-a-01 (ticker of the 8k long), not confirmed. |
| 2024-12-27 and 2024-12-30 | QBTS, RGTI, quantum names | EV-S-20241231-009-a: alert tables, "today alert prior bar low ! qbts rgti !" (27 and 30 Dec, PRE_DECISION); EV-S-20241231-004-a: names were themes followed for a month, not scanner results | EV-R-20250106-001-a: QBTS daily turn "when it break down daily prior bar low ... this is how lance define back side" (posted 2025-01-06, about 2025-01-02); EV-R-20250106-020-a: the stock fell more than expected and the whole position was closed near 8.5 | The prior-bar-low alerts set live in late December are explained on 2025-01-06 as Lance's back-side definition, 4 days after the session. |
| 2025-09-24 | AIIO | EV-S-20250924-006-a: live crop, ‘shorting aiio 1.94 against 1.95 hold ask ... would go long if it breaks’; EV-S-20250924-008-a: after the break, "claiss one bouncy ball long" (DURING_EXECUTION) | EV-R-20250925-014-a: "easy money scalp ... AIIO bouncy ball at high hold ask breakout" (posted 2025-09-25); EV-R-20250928-009-a: "mainly play these two buy point" (2025-09-26 session) | A conditional live plan (short at the hold ask, long on the break) is later named one pattern, bouncy ball at the high; the direction in the live post and the labelled review differ. |
| 2025-09-30 | NUAI, NFE | EV-S-20250930-011-a: daily charts on his left monitor (NUAI vertical multi-day run, last candle red) with a watchlist notes column (EV-S-20250930-013-a) | EV-R-20251005-069-a: NUAI = case 3, "back side is on ... short every day of the low"; EV-R-20251005-067-a: case 4 (posted 2025-10-04) | A live screen share becomes an example in the numbered gap framework four days later; the case numbers did not exist on 2025-09-30 (KR-1114). |
| 2025-10-16 | UAMY | EV-S-20251016-004-a: Oliver confirms UAMY counts as a large spread and refers to what he has taught about spread | EV-R-20251022-002-a and EV-R-20251022-005-a: UAMY is a losing trade worth studying; "over extended 唔等於Capitulation" (2025-10-21 session) | A spread and size discussion in the room precedes the loss study that yields KR-1111. |

No case was found in which a later review contradicts the live statement on the same ticker and date; the AIIO direction difference is the closest, and it is explained by his own conditional plan. Searched: all Oliver student-room items with a ticker and a trading date against his review items 0 to 10 days later (two joins, as above); other student-room material (student questions and Oliver's answers) is covered in the room documents, not here.

## 7. Enduring principles versus temporary adaptations

| Item | Class | Evidence of stability or change | KR |
|---|---|---|---|
| Daily context first | Enduring | stated or applied 2024-09 to 2025-09 | KR-1100 |
| Right stock: easy and in play | Enduring | five dates, 2024-10 to 2025-11 | KR-1101 |
| Adapt to the market | Enduring | six dates, 2024-09 to 2025-11 | KR-1102 |
| Turn confirmation (type changes) | Enduring principle, changing implementation | confirmation named differs by date | KR-1103 |
| Stop at the trigger structure | Enduring; timeframe alternates | 1 and 2 minutes on both early and late dates | KR-1104 |
| Learning from named traders | Enduring practice | six dates, 2024-12 to 2025-10 | KR-1105 |
| Long-side lean | Temporary or regime-linked | follows the environment, reversible by his own statement (2025-07-09) | KR-1106, KR-1107 |
| Daily over-extended as a setup | Added (2025-01), refined (2025-09, 2025-10) | stage 1 to 3 | KR-1108 |
| Capitulation direction | Temporary by regime (short in 2024, long in 2025) | no statement of dropping shorts | KR-1109 |
| Volume x2 trigger | Added and hardened (2025-07 to 2025-10) | explicit on five dates | KR-1110, KR-1111 |
| Lower-high turn (ANTI) | Added once, then narrowed | named 2025-01-21; narrowed 2025-10-07 | KR-1112 |
| Bouncy-ball short conditions | Refined by failures and a strong market | steps 2024-10 to 2025-09 | KR-1113 |
| Breakdown shorts and gap cases | Refined; case numbers late formalisation | 2025-10-04 post | KR-1114 |
| Range-at-top scan at 10:30 | Added (2025-02-13) | live use 2025-06-04 | KR-1115 |
| Daily setups in the playbook | Added (2025-05-06) | day framework restated 2025-09-25 | KR-1116 |
| Review question and databases | Added practices, thin | 2025-03, 2025-10 | KR-1117 |
| Sizing emphasis | Thin; different emphases | 2024-12 and 2025-11 | KR-1118 |
| Trading window | Thin; possible loosening | 2025-07-11 | KR-1119 |
| Dormant labels | No abandonment documented | keyword search, label table | KR-1120 |
| Swing and overnight holding | Newest, thin, possible hierarchy change | 2025-11-21 and 2025-11-24 | KR-1123 |

Enduring principles are those stated or applied in at least three separate months across the 15; temporary adaptations are those that Oliver himself links to an environment or that appear for a single month cluster (2025-02 bouncy-ball failure, 2025-07 capitulation-long peak, 2025-09 and 2025-10 gap cases). This split is my classification (INFERRED).

## 8. Latest documented methodology (September to November 2025)

> **Most recent training-period view, not a final view.** The training data ends with US trading date 2025-11-24 for Oliver's last review items (posted 2025-11-25). Later behaviour is in the section ‘Later evidence’ and is not used here. Several items below rest on one or two weeks of material and are recorded as the latest statements, not as settled method. The swing-trading item (KR-1123) may change the decision hierarchy and is flagged to the coordinator.

The state of the method at the end of the training period, read from the principles above:

- Direction and regime: long-leaning ("capi era", 2025-10-14; EV shift to the long side, 2025-10-29), with a reminder on 2025-07-09 that the market can change back (KR-1106, KR-1125).
- Capitulation: long-side first, with price and volume x2 on the bar, the daily into support after a run of red bars, targets at the EMAs and VWAP (KR-1110, KR-1111, KR-1126); he says he cannot short the top (KR-1109, KR-1121).
- Over-extended names: back-side bounce shorts and the first lower-high short, preferring daily over-extension; a stage model with a playbook per stage (KR-1108, KR-1112, KR-1121).
- Gap names: numbered cases 1, 3 and 4, and a news check before shorting after a gap-down of 50% or more (KR-1114, KR-1122).
- Day framework: day 2 where he earns, day 1 hard to catch (KR-1116).
- Process and risk: process over small P&L, drawdown control, a small fixed daily loss cap, a benchmark against the environment (KR-1124).
- Swing: overnight holds treated as one more playbook, for high-beta names, because "recent days, swing provide better EV" (KR-1123).

### KR-1121 · Over-extended stocks in October 2025: three spots, the back-side bounce short, and four market stages
- **Statement:** On 2025-10-20 Oliver lists three spots on over-extended stocks: (1) short the top capitulation, which he says he missed and cannot do; (2) after a very fast two to three day drop with no bounce, capitulation turns from upside to downside, so play the opening-drive long first; (3) play the bounce short, because "they are in backside now, as lance said, short the bounce top everytime when they are in backside". On 2025-10-23 a watchlist post says the market cycles through stages 1 to 4 with a playbook for each (strong stage 2: breakout or pullback long; over-extended: front-side short he ‘still cannot do’, or back side). On 2025-10-07 the first big red bar after daily and intraday over-extension signals the back side.
- **Type:** discretionary judgement
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — three dates in 2025-10, all retrospective; the stage post was read in the original screenshot (IMG-5d1f064ec92f).
- **Applies when:** daily over-extended stocks; **Does not apply / limits:** he does not trade the front-side short (stated twice); of the four stages only a strong stage 2 and the over-extended phase get a playbook, the back side with the 20 EMA as reward.
- **Evidence:** EV-R-20251021-016-a, EV-R-20251024-004-a, EV-R-20251008-046-a, EV-R-20251008-053-a
- **Counterexamples / exceptions:** none found; compare EV-R-20250725-005-a (a short-side capitulation checklist in 2025-07).
- **Support timing:** decision-time accounts 0, after the fact 4, posted live 0, on 3 dates · **Period:** 2025-10-07 to 2025-10-23

### KR-1122 · Large gap-downs: check the news and ask whether the stock is still over-extended (2025-10-03 to 2025-11-10)
- **Statement:** In case 4 of the gap framework he notes that if a stock gaps down too far it is "no longer over extended" and there is no need to chase a short (posted 2025-10-05 HKT, 2025-10-04 23:59 ET). On 2025-11-10 he takes a ZONE short that was technically acceptable on the intraday chart but the daily had already gapped down about 50%; he had not checked the news, the news made the right side long, and he calls the trade his own mistake. General caution: after a 50% to 60% gap-down the risk of shorting further is management releasing good news.
- **Type:** disqualifier (news) and preference
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — two dates; the November case is one trade with the post-trade information separated in the record (EV-R-20251111-007-a is the pre-decision information state).
- **Applies when:** shorting a stock after a very large gap-down; **Does not apply / limits:** see KR-0211 in [Stock_Selection.md](Stock_Selection.md) for news as a standing input.
- **Evidence:** EV-R-20251005-075-a, EV-R-20251111-004-a, EV-R-20251111-007-a, EV-R-20251111-010-a, EV-R-20251111-011-a
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 1, after the fact 4, posted live 0, on 2 dates · **Period:** 2025-10-03 to 2025-11-10

### KR-1123 · Swing trading with overnight holds becomes one more playbook (2025-10 to 2025-11), a newest and thin change
- **Statement:** On 2025-08-04 Oliver says he does not know how to play swing trading and could only do it if the intraday aligns with the daily and wins immediately. On 2025-10-06 (student room, undated item) he calls a swing momentum breakout ‘a new playbook’ for a late-stage bull market. On 2025-11-13 he sees the SNDK crash as more of a swing short and does not know how to structure a day trade; on 2025-11-18 "every concept is the same, also EV stuff only"; on 2025-11-21 "my swing trading style also very short timeframe, but at least I over night them" (a phone screenshot shows overnight positions); on 2025-11-24 "swing trading high beta stock now is better EV than what I normally did in day trading" and ‘不存在 swing vs day ... we trade for EV, not for style’. He covered a CYPH swing short early on 2025-11-24 and called it stupid in hindsight.
- **Type:** context-dependent
- **Classification:** CONTEXT_DEPENDENT · **Confidence:** MEDIUM — stated on three dates in two weeks plus an October statement, one screenshot of positions, no recorded results; the reasoning is explicit but the period is short.
- **Change class:** new principle with a stated environment reason ("recent days", high-beta names); thin evidence for any lasting change; may alter the decision hierarchy if it persists (flagged). See CON-082.
- **Applies when:** the day-trading playbook is judged weaker than overnight holds in the current market; **Does not apply / limits:** no entry, stop or size rule for swings is stated beyond ‘stop at the day low’ in the risk framework (KR-0630 in [Risk_Management.md](Risk_Management.md)); the content of his Patreon market review of 2025-11-18 is not in the archive.
- **Evidence:** EV-R-20250805-013-a, EV-S-20251006-003-a, EV-R-20251114-004-a, EV-R-20251119-002-a, EV-R-20251122-002-a, EV-R-20251122-004-a, EV-R-20251125-003-a, EV-R-20251125-004-a, EV-R-20251125-009-a, EV-R-20251125-010-a
- **Counterexamples / exceptions:** EV-R-20250805-013-a (August: does not know how); EV-R-20251125-004-a (he considers the early cover a mistake).
- **Support timing:** decision-time accounts 1, after the fact 9, posted live 1, on 6 dates · **Period:** 2025-08-04 to 2025-11-24

### KR-1124 · Process and risk posture in November 2025
- **Statement:** On 2025-11-12 after a gain turned into a drawdown he shut down early; on 2025-11-13 he judges the day by whether the process was right and improving, asks why a loss happened and whether the process was wrong, and adds that the loss must stay within a percentage of the account and the mindset presupposes a real edge; on 2025-11-10 he says to "wait the easy money come to my face" rather than force trades; on 2025-11-24 he sets a small fixed maximum daily day-trading loss and says to judge performance against what the environment allowed and, if the playbook cannot make money, to build a new one.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — explicit statements on four dates, all retrospective; compare the earlier treatment in [Psychology.md](Psychology.md) (KR-0809, KR-0812, KR-0818, KR-0820).
- **Applies when:** after drawdowns or poor days; **Does not apply / limits:** these are his own risk habits, not a rule for others; amounts are withheld.
- **Evidence:** EV-R-20251111-017-a, EV-R-20251113-002-d, EV-R-20251113-007-a, EV-R-20251113-009-a, EV-R-20251113-014-a, EV-R-20251125-008-a, EV-R-20251125-018-a, EV-R-20251125-023-a
- **Counterexamples / exceptions:** the over-trading after the PSNY gain on 2025-11-12 (EV-R-20251113-002-c) is a breach he describes himself.
- **Support timing:** decision-time accounts 0, after the fact 8, posted live 0, on 3 dates · **Period:** 2025-11-10 to 2025-11-24

### KR-1125 · Late-2025 environment read: long side favoured, "capi era", expected to change
- **Statement:** On 2025-10-14: "the recent market very reward capitulation long playbook ... now is the capi era". On 2025-10-29: the short side has gone from positive to negative EV and the long side's EV has risen. On 2025-11-24: swing trading of high-beta stocks currently has better EV than his usual day trading. On 2025-07-09 he had expected a later change to a "breakdown, bounce short market".
- **Type:** context-dependent
- **Classification:** CONTEXT_DEPENDENT · **Confidence:** MEDIUM — three dated statements of the same direction, each his own reading of a moving market.
- **Applies when:** reading the late-2025 data; **Does not apply / limits:** says nothing about December 2025 onwards; his own track record shows the reading changing within months (KR-1106).
- **Evidence:** EV-R-20251015-018-a, EV-R-20251030-010-a, EV-R-20251125-009-a, EV-R-20250710-048-a
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 0, after the fact 4, posted live 0, on 4 dates · **Period:** 2025-07-09 to 2025-11-24

### KR-1126 · Capitulation-long targets and conditions are stable from April to October 2025
- **Statement:** For capitulation longs the target is the nearest EMAs and VWAP: 10 EMA nearest, then 20 EMA and VWAP (2025-04-01); price and volume spike x2 then target the 20 EMA (2025-10-08); 20 EMA and the prior bar low give 1.78 on HUMA (2025-10-07); five red daily bars into daily support with intraday volume x2, target EMA and VWAP (2025-10-13). The mechanics did not change between April and October; what changed is the weight on volume (KR-1110).
- **Type:** preference
- **Classification:** EXPLICIT · **Confidence:** HIGH — direct statements on four dates, three re-read in the original text.
- **Applies when:** capitulation longs; **Does not apply / limits:** the targets are references, not fixed exits (see KR-0124 in [Market_Context.md](Market_Context.md)).
- **Evidence:** EV-R-20250402-014-a, EV-R-20251008-027-a, EV-R-20251009-022-a, EV-R-20251014-006-a
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 0, after the fact 4, posted live 0, on 4 dates · **Period:** 2025-04-01 to 2025-10-13

## 9. Contradictions over time

Contradictions already recorded elsewhere and not repeated: CON-100 (bouncy-ball shorts in February 2025), CON-101 (breakdown on gap-down names), CON-102 (day 1 or day 2), CON-103 (back side definition) and CON-104 (after an index drop) in [Market_Context.md](Market_Context.md); CON-060 in [Psychology.md](Psychology.md); CON-248 and CON-260 and CON-277 in the setup entries. The entries below add the date axis.

### CON-080 · Daily over-extended: "outside my playbook", then central, then ‘don't know how to handle’
- **Position A (2024-09-13, 2024-10-22):** "this is outside my playbook, But Im building it into my playbook"; OKLO is "outside my normal easy money playbook" (EV-R-20240914-007-a, EV-R-20241023-011-a).
- **Position B (2024-12-31, 2025-01-02):** "第一日break prior bar low 係最好既attack day"; the daily turn on a prior-bar-low break (EV-R-20250101-002-a, EV-R-20250106-001-a).
- **Position C (2025-09-25, 2025-10-07):** "我唔係好識點樣handle 佢地, 仲要諗緊" about daily up-trend over-extended names (BITF, WOLF, RR); front-side short 仲係做唔到 (‘still cannot do’, translated) (EV-R-20250925-028-a, EV-R-20251024-004-a).
- **Possible explanation:** evolution (A to B, learning from Lance) and a setup difference (B is the back side after the daily bar breaks; C is the still-rising front side). Consistent with his statement that he plays the back side.
- **Status:** EXPLAINED (setup difference and evolution; confidence MEDIUM).

### CON-081 · Day 1 or day 2 as the attack day, across 2024-12 and 2025-09
- **Position A (2024-12-31):** the first day a daily over-extended stock breaks its prior bar low "係最好既attack day" (EV-R-20250101-002-a).
- **Position B (2025-09-25):** "好多時, 我賺既係佢地既day 2 ... day 1 turn 好難捉 ... 所以day 2 ... 問題不大", and "the question now is how to catch the day 1" (EV-R-20250925-031-a, EV-R-20250926-010-a).
- **Possible explanation:** evolution (experience of failing to catch day 1), or a definition difference between ‘first day below the prior bar low’ and ‘day 1 of the turn’. Extends CON-102 in [Market_Context.md](Market_Context.md) with dates.
- **Status:** OPEN.
- **Later evidence:** still open. Both days still appear: a first-red-day short plan on TPET and day-2 plans elsewhere. He makes no new statement on which is better. EV-R-20260305-007-a, EV-S-20260205-003-c

### CON-082 · Swing trading: "I don't know how" (2025-08) versus overnight holds as a playbook (2025-11)
- **Position A (2025-08-04):** "i don't know how I can play swing trading ... i can only swing, if the intraday align with daily, and win immediately" (EV-R-20250805-013-a); on 2024-12-26 swing is listed among the harder paths he is not taking (EV-R-20241226-003-a).
- **Position B (2025-11-21 and 2025-11-24):** "my swing trading style also very short timeframe, but at least I over night them"; "swing provide better EV"; "不存在 swing vs day" (EV-R-20251122-002-a, EV-R-20251125-009-a, EV-R-20251125-010-a).
- **Possible explanation:** evolution plus an environment effect that he names, or a difference of definition (his swings are short-timeframe and conditional on early profit in both statements). Evidence covers about two weeks for position B.
- **Status:** OPEN at the freeze.
- **Later evidence:** settled (Day trade first; swing when day trading stops paying). He explains that he looked at swing only when day trading did not earn in November; its expected value is now far larger. He would swing again after a big market fall with a new theme. EV-S-20260320-027-a, EV-S-20260320-042-a, EV-S-20260320-048-a

### CON-083 · Trading window: end at 10:30, or trade to 1:30
- **Position A (2025-06-04, 2025-07-11):** "i just 10:30 want to end" and "平時係我炒到1030 都限制自己" (EV-R-20250605-005-a, EV-R-20250714-012-a).
- **Position B (2025-07-11):** while chatting with others he will trade until 1:30 (EV-R-20250714-012-a).
- **Possible explanation:** a context difference (trading alongside a chat) in the same message, not a change of method; no later item shows whether it persisted. Extends CON-060 in [Psychology.md](Psychology.md).
- **Status:** OPEN.
- **Later evidence:** leans to one side (B: no fixed end while setups remain). No later 10:30 limit is stated. He regrets resting early, agrees that trading from 9:00 to 2:00 (Hong Kong time) is tiring, and reviews midday entries. EV-R-20251223-004-a, EV-S-20260320-068-a, EV-R-20260214-006-a

### CON-084 · Bar-low stop: 1-minute or 2-minute
- **Position A:** 2-minute bar low to "sit whole trend" (2024-10-16, EV-R-20241017-019-a); 2-minute bar low 0.01 to 0.02 below entry (2025-06-04, EV-R-20250605-007-a); 2-minute prior bar low as the turn signal (2025-04-01, EV-R-20250402-018-a).
- **Position B:** 1-minute breakout bar low as the long-breakout stop (2024-11-08, EV-R-20241111-012-a); 1-minute bar low breakdown as the capitulation entry (2024-11-13, EV-R-20241114-048-a).
- **Possible explanation:** setup difference (breakout bar and capitulation entry at 1 minute, trend-sitting and tiny-distance stops at 2 minutes), observed but never stated as a rule; both are present in each period, so it is not a time change.
- **Status:** OPEN (ESC-TB-R-2025-05-b-01 UNRESOLVED).
- **Later evidence:** still open. 1-minute and 2-minute stops both recur, with complaints about tight stops on TTD and HUMA. No timeframe rule is stated. EV-R-20260227-009-a, EV-R-20260321-008-a, EV-S-20251220-010-a

### CON-085 · Capitulation short: a checklist in 2025-01 and 2025-07, ‘I cannot short the top’ in 2025-10
- **Position A:** an A+ capitulation to short "should be running higher, more vol, move more" (2025-01-22, EV-R-20250123-017-a); ‘一個好既capitulation ... daily capitulate into daily resistance ... Vol x2 x3’ (2025-07-24, EV-R-20250725-005-a), a checklist framed on the upside.
- **Position B (2025-10-20):** short-the-top capitulation is ‘like me, I missed it, 唔識short 個頂’ (EV-R-20251021-016-a), with the long side named the "capi era" (EV-R-20251015-018-a).
- **Possible explanation:** he can define a good short capitulation without being able to execute it (a skill statement), plus a regime effect; whether the 2025-07-24 checklist was for shorts or longs is not clear from the extraction.
- **Status:** OPEN.
- **Later evidence:** still open. He waits for the back side on WVE and grades an IRBT run into yesterday's high an A+ short, but it was not borrowable. His ability to short the top stays untested. EV-R-20251212-004-a, EV-R-20251218-013-a, EV-R-20251218-017-a

### CON-086 · "Back side": intraday lower highs, a 2-minute breakout, a daily prior-bar-low break, or the first big red bar
- **Position A (2024-09-30):** "steady uptrend, then turn to backside, become lower high lower low" (EV-R-20241001-012-a); (2024-11-18) "i still wait for breakout 2 min bar high to confirm me back side" (EV-R-20241119-008-a).
- **Position B (2024-12-19, 2025-01-02):** a daily bar break is the back side and a real turn, "how lance define back side" (EV-R-20241220-010-a, EV-R-20250106-001-a).
- **Position C (2025-10-07):** the first big red bar after daily and intraday over-extension "can be a signal the stock turn back side" (EV-R-20251008-046-a).
- **Possible explanation:** the term widens from an intraday trend change to a daily one (timeframe difference), with Lance's daily definition imported in 2024-12. Restates CON-103 in [Market_Context.md](Market_Context.md) with dates.
- **Status:** OPEN.
- **Later evidence:** leans to one side (Daily sense: prior daily bar low break). The daily meaning is used consistently on three dates. Intraday, back side still means a turn after an over-extended move, including turns upward. EV-R-20251212-004-a, EV-R-20260107-003-a, EV-R-20260305-010-a, EV-R-20260214-005-a

### CON-087 · "Short every breakdown" versus restraint on stretched or random stocks
- **Position A (2025-01-27, 2025-09-30):** wait for the NVDA bouncy-ball day-low break, then "short every thing i can" (EV-R-20250128-016-a); case 3, ‘short every break of the day low’ (EV-R-20251005-049-a, EV-R-20251005-069-a).
- **Position B (2024-10-22, 2025-03-31, 2025-11-10):** a daily over-extended breakdown is outside the easy-money playbook (EV-R-20241023-011-a); "don't stupid try short every day low ... in ramdom stock" (EV-R-20250401-030-a); after a 50% to 60% gap-down further shorting risks good news (EV-R-20251111-010-a).
- **Possible explanation:** setup difference. Each "short every" statement carries a precondition (NVDA trigger, "back side is on", the right stock), each restraint statement lacks one. Extends CON-101.
- **Status:** EXPLAINED (setup difference; confidence MEDIUM).

## 10. Temporal audit

Checks run on all 2,574 evidence records, 655 trades and 227 sessions in the training data (counts only for the holdout test; no holdout content opened).

1. **Look-ahead in dates:** no evidence record has a trading date later than the ET date of its first message (0 of 2,396 dated records); no dated record, trade or session falls on a weekend; none has a trading date on or after 2025-12-01.
2. **Posting lag (trading date to ET posting date):** of 2,185 dated Oliver records, 2,014 are 0 to 1 day, 149 are 2 to 3 days, 8 are 4 to 7 days, 13 are 8 to 30 days and 1 is over 30 days. Of 211 dated student records, 176 are 0 to 1 day, 28 are 4 to 7 days and 7 are over 30 days. In total 57 records on 24 messages lag more than 3 days. Clusters: the 2024-09-16 capitulation lesson posted 2024-09-24 (EV-R-20240925-021-a); the 2025-01-02 QBTS chain posted 2025-01-06 (EV-R-20250106-001-a to -020-a); the CRCL study for 2025-06-24 posted 2025-07-02 (EV-R-20250703-002-a; ESC-TB-R-2025-07-a-01 RESOLVED); the gap-framework examples dated 2025-07-25 to 2025-09-30 posted 2025-10-04 (EV-R-20251005-073-a is 71 days); a student-room case list dated 2025-01-08 posted 2025-01-14 (EV-S-20250115-010-a). For these, the trading date is the chart or example date; the account is retrospective.
3. **Message-ID date is not the trading date.** Student-room messages posted after midnight HKT carry the next calendar date in their ID but belong to the ET session of the day before (the S-20241224 series is 23-Dec 11:19 to 11:24 ET). Review IDs are the posting date of a review about the previous US session.
4. **Mis-dated records (for the data-engineer):** EV-S-20241226-002-a and EV-S-20241226-003-a carry trading date 2024-12-26 although the discussion concerns the 2024-12-23 session (Section 6.1); other records about the QBTS replay (R-20241226-017 to -023) have no session, which is consistent with a general-commentary block.
5. **Undated and pre-archive items:** 178 evidence records (125 Oliver, 53 student) have no trading date and are excluded from the monthly tables. Twelve trades are dated before 2024-08 (four in 2019-10 to 2019-12, eight in 2024-05): they come from student-room case lists of earlier examples, not from live sessions in the archive, so "capitulation" first appears in label counts on 2024-05-13 (or 2019-10-01 for "capitulation a+") although live use starts 2024-08-20.
6. **First and last use depends on the date type.** Labels applied after the fact have a trading date earlier than their posting date (case 1: trading 2025-09-16, posted 2025-10-04). "Price rejection" has a posted-first date of 2025-09-24 from an undated record. The "min bar low" label looks like a normalisation of "2min bar low" (the cited message text reads "2min bar low"; INFERRED).
7. **Hindsight tags in 2024:** "best opp", "missed best opp", "most powerful play", "A+ breakout" in 2024-08 to 2024-10 are assigned after the outcome (for example EV-R-20240914-003-a, "馬後炮去睇返都有兩個Best opp"); they say what was easiest in hindsight, not what he saw in advance.
8. **Retrospective-heavy months:** the decision-time share is 4% in 2025-05, 9% in 2024-09, 2024-10, 2025-09 and 2025-11, and 11% in 2025-07 (table in Section 3.1). Changes claimed from those months rest on his later accounts. 2024-12 and 2025-01 (44% and 47%) are the best-documented months because of the student-room material.
9. **Source-internal time inconsistency:** EV-R-20250214-012-a gives the scan time as "10:30 US time (11:30HK time)"; the ET to HKT offset is 12 or 13 hours, so the HK figure cannot be matched and ET is used here.
10. **Chart-to-text mismatch on one price:** the QBTS 19-Dec DAS daily chart shows 6.37 as the last-price tag while the Level 2 frame of 23-Dec shows PCL 6.44 (Section 6.1); the 20-Dec web bar closes near 6.43, so 6.37 is probably an extended-hours or last-trade tag. UNVERIFIED.

## 11. Open questions and evidence gaps

- **2025-08:** why only 15 trades (2 taken) and 87 Oliver items are recorded: UNKNOWN; no item in the cited records explains it.
- **Swing and overnight holding (KR-1123, CON-082):** whether it persisted after 2025-11-25 and whether it changes the decision hierarchy could not be answered from the training period; the section ‘Later evidence’ does.
- **Stage model (KR-1117, KR-1121):** read in the original screenshot after the freeze (IMG-5d1f064ec92f, EV-R-20251024-004-a). It names playbooks for a strong stage 2 and for the over-extended phase. What to do in stages 1, 3 and 4 is not described.
- **Capitulation short side (CON-085):** whether the 2025-07-24 checklist is for shorts is unresolved; why ‘the capi I used to play has changed’ in 2024-11 is not detailed.
- **Day 1 versus day 2 (CON-081)** and **bar-low timeframe (CON-084)** have no stated resolving rule.
- **Missing sources:** Patreon videos (for example "Market Review 18-Nov-2025", EV-R-20251119-003-a), his watchlist Discord (cited on 2024-12-23), and the QBTS reasoning "stated in watchlist discord" are not in the archive.
- **Student-room coverage after 2025-03 is thin** (9 or fewer items per month), so live evidence for the late changes is scarce.
- **Escalations answered here:** ESC-TB-R-2024-12-a-02, ESC-TB-R-2025-07-a-01 and ESC-TB-R-2025-01-a-01 RESOLVED; ESC-TB-R-2025-05-b-01 and ESC-TB-R-2024-09-a-01 UNRESOLVED (see `08_Intermediate/Synthesis/P5-EVO/escalations.md`).
- **To the coordinator:** the stage model (KR-1117, KR-1121) and swing as a playbook (KR-1123) are candidate decision-hierarchy changes; the QBTS date discrepancy (EV-S-20241226-002-a, EV-S-20241226-003-a) is a data correction.

<!-- later-evidence:start evolution -->
## Later evidence (December 2025 to June 2026)

### Activity

Counted by script. Messages and charts go by US Eastern posting month; reviewed dates, trade records and evidence items go by trading date. Six student-written messages under his account are left out.

| Month | Messages, review room | Messages, student room | Reviewed trading dates | Trade records (taken / student's) | Price and order-book images | Oliver evidence items |
|---|---|---|---|---|---|---|
| 2025-12 | 346 | 48 | 14 | 36 (12 / 0) | 71 | 137 |
| 2026-01 | 146 | 53 | 9 | 21 (12 / 1) | 28 | 69 |
| 2026-02 | 54 | 25 | 8 | 27 (3 / 2) | 19 | 40 |
| 2026-03 | 279 | 98 | 13 | 32 (13 / 3) | 59 | 109 |
| 2026-04 | 80 | 16 | 8 | 16 (2 / 1) | 19 | 38 |
| 2026-05 | 0 | 15 | 0 | 5 (0 / 4) | 0 | 5 |
| 2026-06 | 0 | 41 | 0 | 0 | 0 | 0 |

A further 72 evidence items have no trading date, including all 17 posted in June. Many trade records have an unclear status.

The last review-room message is R-20260424-020, on 24 April. So May and June show his answers to students, not his trading. A setup that is ‘not seen’ there tells us almost nothing.

The falling numbers do not show that he traded less, dropped a setup or changed method. The fall is also uneven: November 2025 was thin, then December recovered. Some gaps have a stated cause: a platform update (EV-R-20260317-001-a), connection lag (EV-R-20260116-002-a), too little journalling (EV-R-20260410-010-a).

### Month by month

**December 2025.** He traded robotics theme names, ABTC halts, offering and bankruptcy gaps, and sold options. He said he would rely more on daily and 15-minute charts (EV-R-20251210-013-a), now checks gap-up news first because he swings long (EV-R-20251204-035-a), and hoped for monthly income from BIL and options (EV-R-20251202-022-a).

**January 2026.** DVLT, GUTS, UAVS and ASST. He studied repeated scalps on one idea (EV-R-20260113-047-a) and one stock's habit at the open (EV-R-20260116-005-a). He named an old mistake, reading the tape before finding a setup (EV-R-20260107-013-a). He said his course had to be rebuilt from zero (EV-S-20260118-006-a).

**February 2026.** Breakdown shorts (FFAI, INFY, SPY days), a DCH back-side long, a TTD stop error (EV-R-20260227-009-a) and a watchlist sheet with day risk (EV-S-20260205-003-a). In the room he answered on consolidation and pullback entries (EV-S-20260208-008-a, EV-S-20260208-012-a). No change of method is stated.

**March 2026.** TPET, TME, NFE, IBRX and HUMA. He put expected value above a mechanical stop (EV-R-20260321-009-a), waited for doubled volume once he knew of news (EV-R-20260325-015-a), had put swing trading aside (EV-S-20260320-027-a) and told readers to defend in a slow market (EV-R-20260326-001-a).

**April 2026.** SMPL, LITE, NFLX, SIDU, IBM, FFAI and RDW: tape levels, offering price as target, capitulation bounces. He said he had been lazy about journalling (EV-R-20260410-010-a) and was forcing himself to review (EV-R-20260421-012-a).

**May 2026.** Room only. No trade of his own. He answered on a hard-to-fill DVLT short (EV-S-20260529-001-a, EV-S-20260529-010-a) and posted scanner filters for capitulation (EV-S-20260529-006-a). He states no change.

**June 2026.** Room only. He retold his learning path (EV-S-20260607-007-a, EV-S-20260607-012-a). He said he was inclined not to do the weekend review and would think again at month end (EV-S-20260621-001-a).

### What held, what moved

‘Held’ means later evidence says or does the same. It does not mean the rule worked. Rule texts are in this document.

| Rule | Verdict | How, and what kind of change | Later evidence |
|---|---|---|---|
| KR-1100 daily first | held | Limit added: a very strong open drive against the bias is followed. | EV-R-20251210-013-a, EV-R-20251205-068-a, EV-S-20260607-003-a |
| KR-1101 easy, in play | held | Adds what he can watch; futures-linked names rank low. | EV-S-20260131-041-a, EV-R-20260214-008-a, EV-S-20260320-005-a |
| KR-1102 adapt | held | Defence in slow periods; style chosen by expected value. | EV-R-20260326-001-a, EV-S-20260320-048-a |
| KR-1103 turn needs a sign | held | Exception: small first lots before the turn in a news flush. | EV-R-20251216-004-a, EV-R-20260325-015-a, EV-R-20260325-025-a |
| KR-1104 stop at structure | moved | A reason for the width is now stated: the reward still open. Refinement; CON-084 is only partly answered. | EV-S-20251220-009-a, EV-S-20251220-010-a, EV-R-20260227-012-a, EV-R-20260321-008-a |
| KR-1105 learns from others | held | Lance and SMB still named. | EV-R-20260305-019-a, EV-S-20260615-002-a |
| KR-1106 long lean | held, thin | Taken long/short: 10/2, 5/4, 2/1, 9/2, 2/0 (December to April). All April records, any status, lean short (10 of 16). No new regime statement. Two-sided plans are written out. | EV-R-20251217-036-a, EV-R-20260130-008-a, EV-R-20260310-010-a |
| KR-1107 short access | held | SSR and lack of borrow both block or shrink shorts. | EV-R-20251218-018-a, EV-R-20260214-004-a, EV-R-20260317-021-a |
| KR-1108 over-extended daily | held | The back-side test is firm: break of the prior daily bar low. The 2025-09 ‘do not know how’ is not repeated. | EV-R-20251212-004-a, EV-R-20260107-003-a, EV-R-20260305-010-a |
| KR-1109 capitulation direction | held | Records labelled ‘capi’ from January to April are long. Shorting after a run appears as a back-side short. | EV-R-20251212-002-a, EV-R-20260325-055-a, EV-R-20260424-019-a |
| KR-1110 volume x2 | held | Still the signal. IBRX first lots came before the doubled bar. | EV-R-20260312-004-a, EV-R-20260325-031-a, EV-R-20260414-002-a |
| KR-1111 crowded names, relative volume | not seen | The relative-volume point is not restated. IBM was taken as over-extended. | EV-R-20260424-005-a |
| KR-1112 lower-high turn | held, thin | ‘Anti’ used once more. | EV-R-20260107-001-a |
| KR-1113 bouncy-ball short conditions | moved | NFE and DVLT break the gap-down or over-extended condition. It was stated once before, so it was probably read too broadly. Not a proven change. | EV-R-20260319-001-a, EV-R-20260319-004-a, EV-R-20260110-004-a |
| KR-1114 numbered gap cases | moved | Case numbers 1, 3, 4 are not reused in that sense. He now asks who is trapped and where their stops lie. Finer reasoning, not a reversal. | EV-R-20251204-006-a, EV-R-20260318-009-a, EV-R-20260318-015-a |
| KR-1115 range at top, 10:30 scan | not seen | No later message uses either wording. | none |
| KR-1116 day 1, 2, 3 | held | Adds an early entry over a shared pullback high. | EV-R-20251208-006-a, EV-R-20260109-004-a, EV-R-20260109-008-a |
| KR-1117 stages, news database | not seen | Neither is mentioned again. | none |
| KR-1118 size and drawdown | held | Both emphases appear: size up, and do not give back. | EV-R-20251217-036-a, EV-S-20260607-012-a, EV-R-20260326-001-a |
| KR-1119 trading window | moved, thin | No 10:30 limit is restated. He regrets an early rest; one day ended on a choppy range. | EV-R-20251223-004-a, EV-R-20251217-031-a |
| KR-1120 nothing abandoned | held | Old labels return. Swing was put aside with a condition for return. | EV-R-20251208-003-a, EV-R-20260107-001-a, EV-S-20260320-048-a |
| KR-1121 three spots, four stages | held in part | Back-side short continues. The stage model is not seen. | EV-R-20251205-054-a, EV-R-20260305-013-a |
| KR-1122 news before shorting a large gap | held | Widened to offering type and price. | EV-R-20251209-004-a, EV-R-20251224-010-a, EV-R-20260317-005-a |
| KR-1123 swing as a playbook | moved | Used in early December, then put aside. He gives the reasons: day trading had not paid that November, it offers chances again, and his day-trading edge is far larger. A response to conditions, not a lasting change. | EV-R-20251204-032-a, EV-R-20251205-062-a, EV-S-20260320-027-a, EV-S-20260320-042-a |
| KR-1124 process and risk | held in part | Expected value and defence recur. The fixed daily loss cap is not restated. | EV-R-20260321-009-a, EV-R-20260326-001-a |
| KR-1125 ‘capi era’ | not seen | No such market read later. He mentions boring days, and day trading paying again. | EV-R-20260422-006-a, EV-S-20260320-027-a |
| KR-1126 bounce targets | held | EMAs and VWAP. | EV-R-20251204-025-a, EV-R-20260113-047-a, EV-R-20260424-011-a |

CON-082 (swing) can now be closed as explained. The possible change to the decision hierarchy did not last in the record.

### Words

Dates are posting dates (ET) of the first message in his text that uses the word. Images were not searched.

| Label | First seen | Later use or shift |
|---|---|---|
| "gap analysis" | 2026-03-17 (R-20260318-025) | New. Points to class notes that are not in the archive. |
| "professional gap" | 2025-12-03 (R-20251204-006) | New: a gap that changes recent views and traps holders. |
| "trapped" | 2025-10-07 (R-20251008-004) | Not new. By March 2026 tied to where holders' stops lie. |
| "Tier 1 gap" | 2025-10-07 (R-20251008-003) | Last seen 2025-12-01. |
| "case 1", "case 2" | numbered gap cases, October 2025 | Reused for other splits (R-20251203-010, R-20260318-015). Do not read them as the same list. |
| "back side" / "backside" | 2024-09-30 (R-20241001-012) | Also names a long after a fallen stock turns: from 2025-12-16 (R-20251217-022), and "DCH Backside long" (2026-02-13, R-20260214-003). |
| "hard mode" / "easy mode" | 2024-09-22 (R-20240922-013, -014) | First a way of trading to avoid or choose. On 2026-03-24 it grades capitulation with and without news (R-20260325-051, "難mode"). |
| "super capitulation" | 2026-03-18 (R-20260319-014) | New. |
| "偷步" | 2026-01-08 (R-20260109-009) | ‘Early start’: entry before the usual trigger. |
| "3 halt" | 2025-12-02 (R-20251203-004) | New. |
| "Anti" | 2025-01-22 (R-20250122-026) | Last seen 2026-01-06. |
| "attack mode" | ‘attack’ and ‘defence’ days since 2024 (R-20241112-017) | Restated 2026-03-26 (R-20260326-002). Not new. |
| "capi upside" | 2025-01-06 (R-20250107-003) | Last seen 2025-10-20. |

### Latest documented view

As of June 2026, from answers to students only. Learn one easy setup first; his was the bouncy ball breakout. Then add size, then further playbooks (EV-S-20260607-007-a, EV-S-20260607-012-a). A big-picture short bias gives way to a very strong open drive (EV-S-20260607-003-a). On DVLT he would not reduce on a pause, and would enter early on a clean chart (EV-S-20260529-002-a, EV-S-20260529-010-a). Below one dollar he scalps far more (EV-S-20260613-006-a).

No longer documented: reviews and his own trades after April; options selling and swing trades after early December; a posted watchlist sheet after early February; numbered gap cases, the stage model and the 10:30 scan. Not documented does not mean stopped.
<!-- later-evidence:end evolution -->

## 12. Related documents

- [Market_Context.md](Market_Context.md) — regime notes (KR-0100 to KR-0129), CON-100 to CON-104.
- [Stock_Selection.md](Stock_Selection.md) — in-play and selection principles (KR-0202, KR-0203, KR-0211, KR-0233).
- [Risk_Management.md](Risk_Management.md) — stops, sizing, daily loss (KR-0608, KR-0609, KR-0611, KR-0624, KR-0630).
- [Psychology.md](Psychology.md) — drawdown and process principles (KR-0809, KR-0812, KR-0816, KR-0818, KR-0820), CON-060.
- [No_Trade_Conditions.md](No_Trade_Conditions.md), [Setup_Taxonomy.md](Setup_Taxonomy.md), [Setup_Encyclopedia.md](Setup_Encyclopedia.md) and the 22 entries in `Setups/` (section 25 of each was the starting point for Section 4 and Section 5).
- Escalation answers: `../08_Intermediate/Synthesis/P5-EVO/escalations.md`; working notes: `../08_Intermediate/Synthesis/P5-EVO/notes.md`.
