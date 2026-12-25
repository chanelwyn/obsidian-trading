---
title: Stock Selection
type: methodology
status: final
version: 1.0
phase: 5
task_id: P5-SEL
generated_by: methodology-researcher
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, methodology]
---
# Stock Selection

## Purpose and scope

This document reconstructs how Oliver decides which stocks to watch and trade. It covers:

- the tradable universe (price, float, volume, market cap, liquidity and spread);
- catalysts and news;
- premarket screening, watchlist building and his scanner;
- "in play" criteria and relative strength;
- rejected tickers;
- how selection differs by direction and setup;
- when selection happens and how a candidate is dropped.

It uses training-period evidence only (US Eastern trading dates before 2025-12-01). The existing rulebook and the existing knowledge base were not opened. What came later is added in the parts marked ‘Later evidence’. Market regime, entries, exits and risk are covered elsewhere: see [Market_Context.md](Market_Context.md), [Entry_Logic.md](Entry_Logic.md), [Exit_Logic.md](Exit_Logic.md) and [Risk_Management.md](Risk_Management.md).

How to read a principle:

- **Type** says what kind of rule it is: mandatory condition, optional confirmation, preference, disqualifier, exception, context-dependent, discretionary judgement or practice.
- **Support timing** counts the items on the Evidence line by the extraction's temporal class. *Decision-time accounts* (`PRE_DECISION`, `DURING_EXECUTION`) describe what Oliver knew or did at the time, but most were written after the session. *After the fact* means `RETROSPECTIVE` or `POST_OUTCOME`. *Posted live* means the message itself was posted in the premarket or regular session of the trading day. The lines are computed by `07_Scripts/fill_support_timing.py`.
- **Period** runs from the first to the last trading date of those items. Where an item has no trading date, its posting date (HKT) is used.
- All `EV-` IDs exist in `01_Data/Evidence.jsonl`. `TRD-` IDs point to `01_Data/Trades.jsonl` and are there for orientation only.

This is research into a documented method. It is not trading advice.

**Terms (original wording kept)**

| Term | Gloss |
|---|---|
| "in play" | A stock getting unusual attention today: fresh news, unusual relative volume. |
| "easy" / "tough" | Whether the tape, spread and wicks let a trade be read and executed cleanly. |
| "no man land" | A daily chart in the middle of nowhere, with no clear level or trend to lean on. |
| "capi" | Capitulation: an accelerating, extreme move far from the averages, on heavy volume. |
| "bouncy ball" | One of Oliver's own setup labels, kept verbatim (setup definitions are in the setup documents). |
| "day 1" / "day 2" / "Day2" | The first or second session after a fresh news move. |
| "over extended", "turn backside" | A daily move stretched far from its base; the move has turned (e.g. the first break of the prior daily bar low). |
| "Tier 1 gap" | A fresh-news gap that traps both long-term and short-term holders (EV-R-20251008-003-a). |
| "chok" | Choppy, wick-heavy price action (Cantonese-English slang). |
| "on9" | Cantonese slang for "stupid". |
| "A / B / C", "A+++", "tier A", "max stop" | Oliver's candidate grades and the risk row on his watchlist. |
| "當炒股" | Speculative ("hot") stocks of the moment. |
| "即市" | Live, during the session. |
| SSR | Short-sale restriction (uptick-rule) state. |

## Summary

1. **Selection comes first.** Oliver's "rule 1" is "Find Easy and In play stock to trade". He says execution is simple once the right stock is found; the hard part is spotting it (KR-0200).
2. **Candidates are graded.** He grades them A/B/C; "tier A" means an "A+++ stock in play". The grade sets how aggressive he is and the watchlist's "max stop" (KR-0201).
3. **Tradability can veto a good chart.** Liquidity, spread and slippage, shortability (broker, SSR) and lag can all rule a name out. Among peers he picks the name with the smallest spread (KR-0204, KR-0205, KR-0209, KR-0230).
4. **No universe-wide band.** There is no single price, float or market-cap band. Thresholds live in individual scanner windows. Low-float and sub-$1 names are conditional universes whose role changed over the period (KR-0207, KR-0208, CON-124).
5. **The daily chart outranks premarket.** Daily families organise the watchlist: day 1 fresh news, day 2, over-extended up or down, turned backside, 123 breakout (KR-0219, KR-0220).
6. **News is a standing input, but it works differently by setup.** Breakouts want a real catalyst. Breakdown shorts want bad news with a bad daily. Capitulation candidates are preferred without news (KR-0211 to KR-0214; CON-120, CON-121).
7. **A pre-open watchlist.** It carries names, levels, alerts, grades and a risk row. From about September 2025 there is also an afternoon spreadsheet (KR-0221, KR-0234).
8. **An empty premarket means wait, not force.** He waits for Trade Ideas alerts and re-scans for strong names around 10:30 ET (KR-0224 to KR-0226).
9. **Relative strength picks the name.** Strength or weakness against the sector leader or index decides which name in a group to trade, and can overturn the plan at the open (KR-0228, KR-0229; CON-122).
10. **The direction mix changed over time.** An early short bias gave way to a preference for longs after broker restrictions. The sub-$1 period ended, and he widened his watch to daily, day-2 and low-float names (KR-0233, KR-0236; CON-123).

## Selection workflow and precedence

### Workflow at a glance

The sequence below is assembled by the researcher from separately documented steps (KR-0234).

| Step | When | What Oliver does | Principles |
|---|---|---|---|
| Multi-day list | Afternoon before (from about September 2025); themes followed for weeks | Sort names into daily families; track hot themes; set alerts for later pullbacks | KR-0220, KR-0231, KR-0238 |
| Premarket screen | Premarket; watchlist posts timed 08:48-09:21 | Check news, daily chart, then premarket chart; grade A/B/C; set alerts at premarket highs/lows or prior-bar lows; set the "max stop" | KR-0211, KR-0219, KR-0221 to KR-0223 |
| Open | 09:30 ET | Focus on names that gap and on the strongest/weakest in the group relative to the leader or index; re-check relative strength | KR-0228, KR-0229, KR-0234 |
| Intraday discovery | All session; re-scan about 10:30 ET | Trade Ideas alerts (capitulation and other windows), ‘up most from open’ list, gap list plus tape check | KR-0225, KR-0226 |
| Drop or switch | Any time | Drop names that stop being in play or sit in "no man land"; switch quickly to the moving stock, but do not churn on dull days | KR-0203, KR-0227 |

### Which factor wins when signals conflict

The evidence supports this order. The order itself is the researcher's reading; each step cites Oliver.

1. **Tradability gates come first.** A good chart does not survive "not shortable" (REPL, EV-R-20250805-001-a), a broker restriction (CRCL, EV-R-20250703-008-a), SSR fills (EV-R-20250903-009-a) or a spread he cannot cut in (BABA/PDD, EV-R-20250405-022-a).
2. **The daily chart beats the premarket picture.** Oliver says "daily > pre market" (EV-R-20250805-005-a). Exceptions: an extreme premarket move changes the read, as with OPAD bouncing all premarket after a flush (EV-R-20250830-005-a) and gaps of more than 30% (KR-0217).
3. **What the stock does live beats the plan.** ‘If something should go down but doesn't, it is strong’ turned a planned FUBO short into a long read (EV-R-20250109-011-a, during execution).
4. **News changes the verdict by setup.** It is required for breakouts (KR-0213), counts against capitulations (KR-0212) and is part of the "weak stock" test for breakdown shorts (KR-0214).
5. **The grade sets aggression, not admission.** A "not very inplay" stock with a clean pattern is still traded, but as a "grade C scalp" (EV-R-20250429-018-a).

### Documented reasoning chains (observation to action)

- **FUBO, 2025-01-08 (decision-time account).**
  - Observation: on a down morning everything else dropped while FUBO held about 4.6-4.97, below the 5.07 line.
  - Rule applied: ‘should go down but doesn't’ means strong.
  - Action: no short; he read it as a daily false-breakdown support play.
  - Evidence: EV-R-20250109-011-a.
- **NIO, 2024-11-07 (review).**
  - Observation: XPEV, the group leader, was ‘very exaggerated’ (strong all day).
  - Rule applied: do not chase the extended leader.
  - Context: FXI was in an uptrend.
  - Action: chose NIO as the long instead.
  - Evidence: EV-R-20241108-009-a.
- **Chinese stocks, 2025-04-04 and 2025-04-07.**
  - Observation: FXI panicked.
  - Reasoning: ‘any Chinese stock can be shorted’, so pick the one that lets him protect himself.
  - Action: chose NIO, TAL and IQ for small spread and huge liquidity, avoiding BABA and PDD because he could not cut at 0.02-0.04. On 04-07 he picked TAL and XPEV from the watchlist and did not switch after the open because of lag.
  - Evidence: EV-R-20250405-019-a, EV-R-20250405-017-a, EV-R-20250405-022-a, EV-R-20250408-007-a.
- **HIMS, 2025-02-20 (review).**
  - Observation: SPY dropped sharply.
  - Rule applied: pick normally very strong stocks with no news that merely fell with the market; they should bounce hardest when SPY rebounds.
  - Evidence: EV-R-20250221-006-a.
- **ARVN versus OGN, 2025-05-01 (review).**
  - Observation: both gapped down. OGN went below daily support with no support beneath and held a tight range near the low premarket. ARVN stayed above its daily support and kept bouncing premarket.
  - Action: OGN ranked above ARVN for the opening-drive short; ARVN would only qualify below 6.
  - Evidence: EV-R-20250502-005-a, EV-R-20250502-009-a, EV-R-20250502-012-a, EV-R-20250502-016-a, EV-R-20250502-017-a, EV-R-20250502-019-a.
- **AIIO, 2025-09-26 (Oliver's own account in the room).**
  - Steps: Trade Ideas gap-up list, then a flat line on the chart, then the tape ("hold ask"), then "main watch".
  - Evidence: EV-S-20250926-009-a.
- **SMMT, 2025-04-25 (a miss).**
  - Observation: at 09:29 the stock was super over-extended but had not gapped.
  - Action: he did not monitor it at the open and set an alert at the daily turn level of 32.5.
  - Outcome: it broke down at about 11:33 and he called it a miss.
  - Evidence: EV-R-20250426-020-a, EV-R-20250426-026-a; TRD-20250425-SMMT-01.

## Principles

### A. Selection primacy, grading and "in play"

### KR-0200 · Picking the right stock comes before any setup
- **Statement:** Oliver treats finding an "easy" and "in play" stock as the first rule of his process ("Find Easy and In play stock to trade"). Once the right stock is found, he says, execution is simple: "you have to pick the 0.1% right stock ... if you pick the right stock, everything just simple"; "前題of course you need to find the Right stock" (前題 = ‘the prerequisite’). Spotting the stock in time is the hard part.
- **Type:** mandatory condition (judgement-based; "right" is never defined mechanically)
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on at least six separate dates; originals R-20241010-001, R-20250130-023/-027, R-20250401-030 and R-20250528-020 checked; premarket behaviour agrees (6-Dec-2024 watchlist: "today no one stock i like").
- **Applies when:** every session. **Does not apply / limits:**
  - On broad panic or rally days he said stock choice mattered little (2025-04-07).
  - With no alternative he has traded a stock that was ‘not in play’ and called the result "nothing special".
  - Several statements come from one review that discusses a cited external trader's method (see ESC-TB-R-2025-01-b-01 in the escalations file).
- **Evidence:** EV-R-20241010-001-a, EV-R-20250130-023-a, EV-R-20250130-027-a, EV-R-20250130-013-a, EV-R-20250401-030-a, EV-R-20250528-020-a, EV-R-20250603-008-a, EV-R-20250728-023-a, EV-S-20241210-003-b, EV-S-20250927-005-a
- **Counterexamples / exceptions:** EV-R-20250408-013-a (stock choice mattered little on 2025-04-07); EV-R-20240926-011-a (SNOW, not in play, traded for lack of alternatives).
- **Support timing:** decision-time accounts 1, after the fact 9, posted live 0, on 8 dates · **Period:** 2024-10-09 to 2025-09-27

### KR-0201 · Candidates are graded, and the grade sets aggression
- **Statement:** Watchlist rows carry Oliver's letter grades (A, B, C; "tier A mean A+++ stock in play") and a session "max stop" row. Grades by situation:
  - **A+:** he defines it by whether he can size very aggressively and hold longer.
  - **C:** a clean pattern in a stock that is "not very inplay" is "just grade C scalp".
  - **Many tier-A names:** he set the max stop to A.
- **Type:** practice
- **Classification:** OBSERVED · **Confidence:** HIGH — grades are visible on pre-session watchlists for four sessions (2025-04-30, 2025-05-21, 2025-08-04, 2025-09-30) and defined in words on three dates; originals R-20250522-007 and R-20250429-018 checked.
- **Applies when:** building and using the watchlist. **Does not apply / limits:** the letters are never fully defined, and no written A/B/C criteria exist. How grade maps to size is covered in [Risk_Management.md](Risk_Management.md).
- **Evidence:** EV-R-20250522-007-a, EV-R-20250522-004-a, EV-R-20250501-003-a, EV-R-20250805-001-a, EV-S-20250930-013-a, EV-R-20250429-018-a, EV-R-20250307-015-a · **Charts:** IMG-04cf95c0ef53, IMG-13434cc9f874
- **Counterexamples / exceptions:** none found. Searched watchlist and grading evidence (topic_selection, tools_platform) for a top-graded name dropped without a stated reason.
- **Support timing:** decision-time accounts 2, after the fact 5, posted live 1, on 6 dates · **Period:** 2025-03-06 to 2025-09-30

### KR-0202 · "In play" means fresh attention, confirmed by relative volume
- **Statement:** Oliver tests "in play" against today's news and today's relative volume.
  - Asked about a breakout, he answered with two screening questions: "呢隻股票今日有咩新聞? 佢今日既RVOL 係幾多?" (‘what news does this stock have today? what is its RVOL today?’).
  - He says RVOL exists "for 明確知道D 股票真係in play" (‘to know clearly that the stock is really in play’).
  - Volume must be read relatively for crowded, heavily traded names: "好多野都係相對就好了" (‘many things only need to be relative’).
  - His scanner windows require RVOL of 1.5-2.
- **Type:** discretionary judgement, with RVOL as optional confirmation
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — RVOL's purpose and the relative reading are stated on two dates (2025-09-25, 2025-10-14) and set in the 2024-12-30 scanner. The combined definition (news plus RVOL) is researcher inference, and no numeric "in play" threshold is stated.
- **Applies when:** screening and grading candidates. **Does not apply / limits:**
  - Names with very high average volume (DNN at about 100M) rarely reach RVOL 3.
  - "In play" stays a judgement.
- **Evidence:** EV-S-20251002-004-a, EV-S-20250925-027-a, EV-S-20250925-024-a, EV-R-20251015-037-a, EV-R-20250626-006-a, EV-R-20241227-002-a, EV-R-20250429-018-a, EV-S-20241231-001-d, EV-S-20241231-001-l
- **Counterexamples / exceptions:** EV-R-20240926-011-a (SNOW traded although not in play: "nothing special").
- **Support timing:** decision-time accounts 3, after the fact 6, posted live 5, on 7 dates · **Period:** 2024-12-26 to 2025-10-14

### KR-0203 · A candidate is dropped when it stops being in play or sits in "no man land"
- **Statement:** Oliver stops focusing on a name in three situations:
  - it has gone "由in play 去到變到而家唔係太in play" (‘from in play to now not so in play’);
  - its daily chart is in "no man land";
  - its theme looks played out.

  He keeps such names on a list in case a clear intraday level forms. Conversely, he keeps watching a name as long as heavy volume stays at the highs.
- **Type:** discretionary judgement
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated on four dates (2024-10-09 to 2025-03-06), all in reviews. No time-based or price-based dropping rule is documented.
- **Applies when:** reviewing the watchlist before and during the session. **Does not apply / limits:** he also records the opposite errors: leaving a name unmonitored (SMMT) and being "too slow to change stock" (KR-0227).
- **Evidence:** EV-R-20241010-001-c, EV-R-20241227-002-a, EV-R-20250307-035-a, EV-R-20250101-013-a, EV-R-20250109-034-a
- **Counterexamples / exceptions:** EV-R-20250426-020-a with EV-R-20250426-026-a (SMMT left unmonitored at the open because it did not gap; it broke down at about 11:33 and he called it a miss).
- **Support timing:** decision-time accounts 0, after the fact 5, posted live 0, on 5 dates · **Period:** 2024-10-09 to 2025-03-06

### B. The tradable universe

### KR-0204 · Liquidity, spread and slippage are first-order selection criteria
- **Statement:** Oliver prefers stocks with small spread, little slippage and a deep book, because there he can enter, exit and cut quickly.
  - He says a confirmed 0.1-0.2 move in a very liquid stock is far better than a $1-2 move in a wide-spread stock.
  - He names wide spread and slippage as reasons to size down, avoid or regret a name.
  - With platform lag, he says, he cannot trade large-spread stocks at all.
- **Type:** preference (works as a disqualifier at larger size)
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on at least eight dates (2024-10-29 to 2025-11-10); originals R-20241115-031..035, R-20250405-017, R-20250408-007, R-20250403-005..009 and R-20250128-036 checked; with a decision-time account of a pick by smallest spread (2025-04-07) and an answer about UAMY posted live (2025-10-16).
- **Applies when:** choosing among candidates and deciding size. **Does not apply / limits:**
  - Wide-spread names are still traded in small size when the setup is strong.
  - No numeric spread limit is documented.
  - He presents the liquidity preference as his own style, not a universal rule.
- **Evidence:** EV-R-20241115-031-a, EV-R-20241115-035-a, EV-R-20250405-017-a, EV-R-20250405-022-a, EV-R-20250408-007-a, EV-R-20250403-009-a, EV-R-20250128-036-a, EV-S-20251016-004-a, EV-R-20241030-025-a, EV-R-20241114-040-a, EV-R-20250523-004-a, EV-R-20250530-004-a, EV-R-20251111-013-a
- **Counterexamples / exceptions:** EV-R-20250410-010-a (WRD shorted despite low volume and a big spread, small size only); EV-R-20241113-017-a (PGY, his biggest earner that day, despite tough tape, spread and slippage).
- **Support timing:** decision-time accounts 2, after the fact 11, posted live 1, on 11 dates · **Period:** 2024-10-29 to 2025-11-10

### KR-0205 · Available liquidity sets the size a candidate can carry, and so its value
- **Statement:** Oliver judges an opportunity partly by the size the market lets him trade.
  - He estimates it from bar volume or the book: "2 min vol 270k, I think it is easy to short 20k-50k share for ideal size (not for me, I mean ideal is for the liquity this stock provided)".
  - He calls the day's best opportunity the one whose liquidity allows very large size.
  - He records losses from sizing beyond the available liquidity.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — consistent across six dates (2024-09-23 to 2025-09-29), with originals R-20240924-004..006 and R-20250305-002..004 checked, but all support is retrospective.
- **Applies when:** grading a candidate and planning size. **Does not apply / limits:**
  - He says liquidity only starts to matter at about 7k-10k shares.
  - Size rules belong to [Risk_Management.md](Risk_Management.md).
- **Evidence:** EV-R-20240924-005-a, EV-R-20241119-057-a, EV-R-20241226-017-a, EV-R-20250227-023-a, EV-R-20250305-002-a, EV-R-20250305-004-a, EV-R-20250307-015-a, EV-R-20250520-010-a, EV-R-20250930-018-a
- **Counterexamples / exceptions:** EV-R-20250312-025-a (TSLA was liquid enough for very large size, but ‘not his sweet playbook’: liquidity is necessary, not sufficient).
- **Support timing:** decision-time accounts 0, after the fact 9, posted live 0, on 8 dates · **Period:** 2024-09-23 to 2025-09-29

### KR-0206 · The float-to-price ratio is a character gauge, not a filter
- **Statement:** In one student-channel exchange Oliver:
  - called a float/price figure of about 10 "golden", and said 20-100 is better than below 3;
  - linked a higher figure to lower spread and slippage;
  - said he still considers 75 or even 3 (open to all choices);
  - recommended that beginners check it to judge whether a stock is easy or tough.
- **Type:** optional confirmation (beginner guidance)
- **Classification:** EXPLICIT · **Confidence:** LOW — one conversation (S-20250105), partly in a voice message that cannot be accessed; the unit is never stated, and no other Oliver statement was found.
- **Applies when:** gauging a stock's character before trading. **Does not apply / limits:**
  - No documented case rejects a stock on this ratio.
  - The unit (float in millions divided by price) comes from students' own calculations; Oliver did not confirm it.
- **Evidence:** EV-S-20250105-006-b, EV-S-20250105-008-b, EV-S-20250105-010-b, EV-S-20250105-012-b, EV-S-20250105-017-b
- **Counterexamples / exceptions:** EV-S-20250105-001-b (a student asks why he played SES at a ratio near 75; his answer is that the ratio is not pass or fail). Searched every OLIVER message containing "float", "golden", "ratio" or "比例" and found no other statement. ESC-DB-S-01-03 stays UNRESOLVED.
- **Support timing:** decision-time accounts 2, after the fact 3, posted live 0, on 1 date · **Period:** 2025-01-05 to 2025-01-05

### KR-0207 · Price and float bands are set per scanner window, not as one universe rule
- **Statement:** Oliver's Trade Ideas layout, shared on 2024-12-30, sets limits per window:
  - minimum price $0.50-$5 and maximum $20-$1,000;
  - minimum float 1M-50M shares, with separate low-float windows capped at 20M-50M;
  - floors on average volume (0.5M-3M over 5 days), today's volume and RVOL.

  Market capitalisation appears only in window names ("Capitulation Mid cap", "Small Capi") and in a broker-driven refocus on mid and large caps (KR-0209); no numeric market-cap threshold is documented (UNKNOWN). In words he says one ‘can avoid’ all high-priced stocks, but he traded some.
- **Type:** context-dependent
- **Classification:** OBSERVED · **Confidence:** MEDIUM — the configuration is read from his own file, but it is a single snapshot and thresholds may have changed. The verbal price preference is one LOW-confidence statement.
- **Applies when:** defining what the scanner can surface. **Does not apply / limits:**
  - Names outside the bands reach him by other routes: themes, peers and room calls (KR-0231, KR-0237).
  - He noted that his capitulation filter missed a $0.07 stock.
- **Evidence:** EV-S-20241231-001-b, EV-S-20241231-001-d, EV-S-20241231-001-e, EV-S-20241231-001-g, EV-S-20241231-001-h, EV-S-20241231-001-j, EV-S-20241231-001-k, EV-S-20241231-001-l, EV-R-20240916-006-a, EV-R-20250621-013-a, EV-R-20250523-004-a
- **Counterexamples / exceptions:** EV-R-20240913-005-a (PDD near 98, small size); EV-R-20240926-014-a (SNOW 115 breakout, 800 shares). High-priced names were traded small (CON-125).
- **Support timing:** decision-time accounts 8, after the fact 3, posted live 8, on 4 dates · **Period:** 2024-09-13 to 2025-06-20

### KR-0208 · Low-float stocks form a separate, conditional universe
- **Statement:** Oliver applies stricter conditions to low-float names:
  - A valid midday low-float breakout "一定要當日vol >100m" (‘must have day volume above 100M’). The smaller the float and the larger the volume/float multiple, the better.
  - Once daily and intraday are strong, only breakout or dip longs apply.
  - A 400k float got only a 600-share test.
  - For capitulation he wants the opposite: ‘big float rather than low float’.
- **Type:** context-dependent (mandatory conditions inside the low-float long family)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated on several dates (2025-03-31 to 2025-07-24), but partly adapted from a cited external trader's checklist, supported only in reviews, and his stance changed over the period (CON-124).
- **Applies when:** low-float long candidates. **Does not apply / limits:**
  - Low-float names were not his core universe before 2025.
  - He regards low-float sub-$1 names as having "no value" (2025-10-09).
- **Evidence:** EV-R-20241016-003-a, EV-R-20250401-002-a, EV-R-20250401-010-a, EV-R-20250506-011-a, EV-R-20250506-016-a, EV-R-20250520-010-a, EV-R-20250625-019-a, EV-R-20250722-033-a, EV-R-20250724-041-a, EV-R-20250725-007-a, EV-R-20251010-045-a
- **Counterexamples / exceptions:** EV-R-20241016-001-a (the DRUG low-float breakout was the day's best opportunity although he "rarely" played the setup); EV-R-20241226-003-a (low-float trading listed among the ‘harder paths’).
- **Support timing:** decision-time accounts 0, after the fact 11, posted live 0, on 9 dates · **Period:** 2024-10-15 to 2025-10-09

### KR-0209 · Broker constraints remove candidates and shift the direction mix
- **Statement:** Whether a name can be shorted (broker locate, SSR fills) or traded at all (sub-$1 restrictions) is part of selection.
  - Oliver writes "not shortable" and "if ssr" on graded watchlist rows.
  - He skipped easy shorts his broker would not allow.
  - After a broker "ban issue" he said shorts under SSR became almost impossible to fill: "now i more like long than short".
  - At a broker that restricted sub-$1 names he refocused on mid and large caps.
  - He tells students whose broker cannot short to focus on long setups.
- **Type:** disqualifier
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on at least seven dates (2024-10-14 to 2025-10-09), including a graded pre-session watchlist row (REPL "B, but not shortable") and a live watchlist note ("C, if ssr"); original R-20250830-009 checked.
- **Applies when:** short candidates and sub-$1 names. **Does not apply / limits:** the brokers and rules changed during the period. This is an operating constraint, not a market view.
- **Evidence:** EV-R-20241015-004-a, EV-R-20250703-008-a, EV-R-20250805-001-a, EV-S-20250930-013-a, EV-R-20250830-009-a, EV-R-20250903-009-a, EV-R-20250916-011-a, EV-R-20251010-054-a, EV-S-20250924-010-a, EV-R-20250722-034-a, EV-R-20250722-039-a, EV-R-20250722-040-a
- **Counterexamples / exceptions:** none found. Searched for shorts taken in names marked not shortable. CRCL (EV-R-20250703-008-a) shows that chart quality and tradability are judged separately: still ‘a perfect spot’, but restricted.
- **Support timing:** decision-time accounts 1, after the fact 11, posted live 2, on 10 dates · **Period:** 2024-10-14 to 2025-10-09

### KR-0210 · "Easy" stocks are preferred over "tough" ones
- **Statement:** Oliver sorts stocks by character.
  - **Easy:** readable tape and orderly moves.
  - **Tough:** heavy wicks ("chok"), crowded or ‘lightning’ tape at volumes above about 100M, wide spread and slippage.

  He warns beginners away from tough names. He repeats that even the trader he cites "if he play tough stock, he will lose also".
- **Type:** preference
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on at least six dates (2024-10-09 to 2025-10-02), including live answers on 2024-11-14 (ZETA) and 2025-10-02 (TSHA); originals R-20241010-001 and R-20250130-027 checked.
- **Applies when:** choosing among candidates, especially for less experienced traders. **Does not apply / limits:**
  - He trades tough names himself when they pay (PGY).
  - He describes his own path as moving from ‘super easy setups’ to harder ones.
- **Evidence:** EV-R-20241010-001-a, EV-R-20250130-027-a, EV-R-20241113-017-a, EV-R-20241115-040-a, EV-R-20241220-041-a, EV-S-20250105-012-b, EV-S-20251003-001-a
- **Counterexamples / exceptions:** the same PGY item (EV-R-20241113-017-a) shows him trading a tough name; EV-S-20251003-005-a ("too big" at over 100M volume, referent unclear, UNVERIFIED).
- **Support timing:** decision-time accounts 3, after the fact 4, posted live 1, on 7 dates · **Period:** 2024-10-09 to 2025-10-02

### C. Catalysts and news

### KR-0211 · News is checked as a standing selection input
- **Statement:** Oliver picks stocks to watch from the daily chart and the premarket chart ‘as well as’ the news factor.
  - He says capitulation trading requires knowing the news.
  - He says "a real news catalyst" is needed to day trade a given day.
  - He logged as his own mistake a short on a ~50% gap-down stock taken without checking the news.
  - He upgraded news sources after finding them incomplete, is building a database of news that moves stocks for a whole day, and asks an AI assistant about the news behind over-extended names.
- **Type:** mandatory condition (practice that tightened over the period)
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on at least five dates (2025-06-25 to 2025-11-10); originals R-20251031-010..016, R-20250711-020..033 and R-20250626-003..009 checked; with a screening answer posted live (2025-10-02), a news-based plan recounted after the session (2025-06-10), and his admission that he had not checked news before the ZONE short (2025-11-10).
- **Applies when:** every candidate, most of all capitulation and gap names. **Does not apply / limits:**
  - Explicit statements cluster from mid-2025. Earlier evidence shows news used case by case rather than as a stated routine.
  - Gaps in his news source were a recurring problem (2025-07-10, 2025-07-17).
- **Evidence:** EV-R-20251031-013-a, EV-R-20250711-027-a, EV-R-20250718-040-a, EV-R-20251029-038-a, EV-R-20250626-006-a, EV-S-20251002-004-a, EV-R-20250611-004-a, EV-R-20251111-007-a, EV-R-20251111-011-a, EV-R-20250711-029-a, EV-R-20250718-043-a, EV-R-20251031-009-a, EV-R-20251005-006-a
- **Counterexamples / exceptions:** EV-R-20251111-007-a (ZONE short taken without a news check; he graded it a mistake, EV-R-20251111-011-a, and said that with the news ‘the right side at ~0.5 was long’, EV-R-20251111-008-a).
- **Support timing:** decision-time accounts 3, after the fact 10, posted live 1, on 9 dates · **Period:** 2025-06-10 to 2025-11-10

### KR-0212 · Capitulation candidates: no news is preferred
- **Statement:** For capitulation ("capi") trades Oliver prefers stocks moving without news.
  - "capitulation is not good if stock have news".
  - A good capitulation needs four points, one of which is "no news".
  - "打capi 有必要知道個news ... 如果無news, 更加想打" (‘to trade capi you must know the news ... if there is no news, I want to trade it even more’).
  - He skipped or regretted capitulation shorts that had news: MCRB, REE, GEO. At GEO he called a full-size counter-trend short on day-1 election news "on9" ("stupid").
- **Type:** preference
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on five dates (2024-09-06 to 2025-07-24); originals R-20240909-013, R-20240918-001..005, R-20241107-013..018, R-20250711-020..033 and R-20250725-005..007 checked. Partly contradicted by news-driven capitulation longs (CON-120).
- **Applies when:** intraday capitulation reversals in either direction. **Does not apply / limits:**
  - Extreme news gap-downs are judged as their own long candidates (KR-0217).
  - He still trades some news capitulations after weighing the news, e.g. bounce value relative to the company's fundamentals.
- **Evidence:** EV-R-20240909-013-b, EV-R-20240918-001-a, EV-R-20240918-005-a, EV-R-20241107-015-a, EV-R-20241113-033-a, EV-R-20250711-027-a, EV-R-20250725-005-a, EV-R-20250725-009-a
- **Counterexamples / exceptions:** EV-R-20250212-008-a, EV-R-20250212-037-a (FLNC earnings capitulation, a loss and ‘a lesson he already knows’); EV-R-20251008-019-a, EV-R-20251008-024-a (HUMA "Tier 1 gap": he liked the capitulation long). See CON-120.
- **Support timing:** decision-time accounts 0, after the fact 8, posted live 0, on 6 dates · **Period:** 2024-09-06 to 2025-07-24

### KR-0213 · Breakout and momentum longs want a real catalyst and a strong daily
- **Statement:** For breakout longs Oliver lists news alongside four other conditions:
  - a good daily breakout;
  - huge volume today;
  - huge volume on the breakout;
  - a tight range near the high.

  In his words: "Strong daily , strong news -> good"; with good news, a good daily and a good intraday chart, "照做breakout" (just trade the breakout). His A+ breakout checklists add a strong sector and a strong opening drive.
- **Type:** context-dependent (close to mandatory for the day-1 breakout family)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated on five dates (2024-10-16 to 2025-06-25) with consistent examples (SMR, UPST, IONQ, XPEV), but all retrospective; daily breakouts without news were also watched (CON-121).
- **Applies when:** day-1 and day-2 breakout longs. **Does not apply / limits:** capitulation (KR-0212) and daily-structure names (KR-0220), where news is not required.
- **Evidence:** EV-R-20241017-006-a, EV-R-20241017-009-a, EV-R-20241111-006-a, EV-R-20241111-015-a, EV-R-20250227-002-a, EV-R-20250227-013-a, EV-R-20250517-011-a, EV-R-20250520-015-a, EV-R-20250626-006-a, EV-R-20240914-004-a, EV-R-20250920-005-a
- **Counterexamples / exceptions:** EV-R-20241205-004-a (U chosen for a no-news run from 17 to 24, watching the 25 daily break); EV-R-20241120-006-a (no-news ‘grinders’ he could not catch); EV-R-20250814-004-a, EV-R-20250814-005-a (PSKY moved with no news, explained as a short squeeze).
- **Support timing:** decision-time accounts 0, after the fact 11, posted live 0, on 8 dates · **Period:** 2024-09-13 to 2025-09-19

### KR-0214 · Short candidates are weak stocks with "huge potential"
- **Statement:** For the approach of shorting every breakdown, which he credits to Lance ("actually this is stupid lance short every breakdown setup"), Oliver wants "a weak stock, with a huge potential":
  - a daily over-extended stock that has turned; or
  - "bad news, with bad daily chart, break down important support day 1".

  "Earnings below esti is one of those bad news; if the esti for next year also drop that even worse". In earnings season "everyday have bad daily chart bad news".
- **Type:** strong preference (stated for repeated breakdown shorts and for bouncy-ball breakdowns)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated on 2025-01-28 and 2025-09-30, each for a narrower play than the whole family, and consistent with earlier trades (VIPS "Easiest Play" 2024-08-20; IQ premarket day-1 context 2024-08-22; NVAX ‘as normal, short the breakdown in a weak stock’ 2024-10-16); originals R-20250130-009 and S-20251001-006 checked.
- **Applies when:** day-low or support breakdown shorts. **Does not apply / limits:** a strong stock gapping down to support is expected to move ‘both sides’ (NU), and an uptrend background with little short interest kept him out (PONY).
- **Evidence:** EV-R-20250130-009-a, EV-S-20251001-006-a, EV-R-20240826-004-a, EV-R-20241017-001-a, EV-R-20240821-002-a, EV-R-20241114-026-a, EV-R-20250101-002-a, EV-R-20251031-031-a, EV-R-20251101-021-a
- **Counterexamples / exceptions:** boundary cases rather than violations. EV-R-20250109-011-a (FUBO refused to fall, so the short was dropped); EV-R-20250429-006-a (PONY); EV-R-20241115-046-a (NU). One taken short without the "huge potential" condition: SNAP on the 7.50 break (2025-04-30), although he did not think it could have a big drop (EV-R-20250501-018-a, EV-R-20250501-024-a, EV-R-20250501-044-a).
- **Support timing:** decision-time accounts 1, after the fact 8, posted live 1, on 9 dates · **Period:** 2024-08-20 to 2025-10-31

### KR-0215 · How Oliver weighs a news item
- **Statement:** Oliver judges news on three stated factors: how long ago it came out, how big a move it has already caused, and the daily chart. He adds further tests:
  - **Size of the surprise:** a "key metric" reading of results. A capitulation bounce is more credible in a profitable company than in a loss-maker that misses badly.
  - **Freshness:** a "Tier 1 gap" on fresh news traps both long-term and short-term holders and favours an opening drive.
  - **Story stage:** a further bad-news gap after a long fall can be an "exhaustion gap", and a later headline that ends the story can end the move.
- **Type:** discretionary judgement
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — each element is stated once or twice (2025-02-11 to 2025-10-07); no documented case shows all factors applied together before a decision.
- **Applies when:** gap and news names. **Does not apply / limits:** grades such as "super A+ news" (EV-R-20250218-002-a) are defined only by example.
- **Evidence:** EV-R-20250618-005-a, EV-R-20250212-031-a, EV-R-20250212-034-a, EV-R-20250212-037-a, EV-R-20250218-002-a, EV-R-20250213-002-a, EV-R-20251008-003-a, EV-R-20250624-004-a, EV-R-20250226-011-a, EV-R-20250228-006-a
- **Counterexamples / exceptions:** none found. Searched topic_selection for news he graded highly and then rejected without comment.
- **Support timing:** decision-time accounts 0, after the fact 10, posted live 0, on 8 dates · **Period:** 2025-02-11 to 2025-10-07

### KR-0216 · Offering headlines are read by type, size and price
- **Statement:** For offering news Oliver checks three things:
  1. whether it is a direct offering, which he calls very poor for holders;
  2. the number of shares as a percentage of the float;
  3. the offering price, which he says ‘equals the target price for the move’ and which can "spoil" a chart-only read.

  He also observed that few offering gap-downs keep running lower unless the offering is huge or serial, and that a direct offering with a huge gap down has a high probability of going up.
- **Type:** discretionary judgement (a study in progress)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — an explicit checklist with five cases (DFLI, LGO, CODX, CLF, INTS), but all within one month (2025-10-06 to 2025-10-31). He described himself as still gathering observations, and the direction rule is unsettled (CON-127).
- **Applies when:** gap-down names with offering headlines. **Does not apply / limits:** covers October 2025 only.
- **Evidence:** EV-R-20251007-014-a, EV-R-20251016-084-a, EV-R-20251029-011-a, EV-R-20251029-013-a, EV-R-20251029-014-a, EV-R-20251029-018-a, EV-R-20251029-019-a, EV-R-20251031-022-a, EV-R-20251101-003-a
- **Counterexamples / exceptions:** CODX, a short toward the offering price (EV-R-20251029-014-a, EV-R-20251029-018-a; TRD-20251028-CODX-01), against LGO's ‘high probability up’ (EV-R-20251016-084-a). See CON-127.
- **Support timing:** decision-time accounts 0, after the fact 9, posted live 0, on 5 dates · **Period:** 2025-10-06 to 2025-10-31

### KR-0217 · Extreme gap-downs become long candidates
- **Statement:** When a premarket gap down exceeds about 30%, Oliver says he often also considers the long side and asks how much room is left. Related statements:
  - A stock down about 80% that shows premarket strength is a long candidate.
  - Gaps of 70-80% can then ‘gap up crazily’.
  - Shorting a 50-60% gap-down risks a management good-news announcement.
  - A daily over-extended-down stock gapping further on earnings gives him a long bias.

  The opening drive decides.
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on six dates (2025-01-15 to 2025-11-10), first as an account of his premarket thinking on 2025-01-15; originals R-20250116-029..035, R-20250916-005, R-20250905-024 and R-20251111-009..011 checked.
- **Applies when:** large premarket gap-downs. **Does not apply / limits:** this generates candidates only; the trade itself belongs to [Entry_Logic.md](Entry_Logic.md).
- **Evidence:** EV-R-20250116-029-a, EV-R-20250208-003-a, EV-R-20250905-024-a, EV-R-20250916-005-a, EV-R-20250930-003-a, EV-R-20251111-010-a, EV-R-20251111-008-a
- **Counterexamples / exceptions:** EV-R-20251031-004-a (FMC was not a long: a first-day gap down on fresh news in a long-term downtrend with bad fundamentals; ‘do not fight the trend until it is truly capitulating’).
- **Support timing:** decision-time accounts 1, after the fact 6, posted live 0, on 6 dates · **Period:** 2025-01-15 to 2025-11-10

### KR-0218 · The candidate mix follows the earnings cycle
- **Statement:** Oliver says the season changes what is available:
  - Outside earnings season there are more second-day and daily over-extended plays and fewer fresh-news plays.
  - On 2024-12-30 his names were "non earning season 既當炒股" (‘non-earnings-season hot stocks’) that he had followed for a month.
  - In earnings season the bad-daily-plus-bad-news pattern recurs every day.

  His scanner includes an "Earning" window around report dates.
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated on four dates (2024-09-13 to 2025-10-31), posted live on 2024-12-30, but it is a general observation, not a tested rule.
- **Applies when:** watchlist composition across the year. **Does not apply / limits:** regime effects are in [Market_Context.md](Market_Context.md).
- **Evidence:** EV-R-20240914-017-a, EV-S-20241231-004-a, EV-R-20241024-012-a, EV-R-20250626-006-a, EV-R-20251101-021-a, EV-S-20241231-001-k
- **Counterexamples / exceptions:** none found. Searched topic_selection for "earning" season statements.
- **Support timing:** decision-time accounts 2, after the fact 4, posted live 2, on 5 dates · **Period:** 2024-09-13 to 2025-10-31

### D. The daily chart

### KR-0219 · The daily chart outranks the premarket picture
- **Statement:** "daily > pre market". Oliver says the stocks to focus on should be chosen by their daily chart set-up, and he names the daily chart, the premarket chart and the news as the inputs for picking. When a student's daily context did not fit the setup, he told the student to "study more daily chart".
- **Type:** preference (ranking rule)
- **Classification:** EXPLICIT · **Confidence:** HIGH — the ranking is stated outright on 2025-08-04 and the daily-first practice shows on pre-session watchlists with daily levels ("25 daily break" 2024-12-04, daily support 76 on 2025-04-30, "daily break 18.5" 2025-08-04); originals R-20250805-001..010 checked.
- **Applies when:** ranking watchlist candidates. **Does not apply / limits:**
  - A striking premarket can still change the read: OPAD bounced all premarket after an after-hours flush and he read it as "not that weak".
  - He also said premarket ‘basically cannot tell’ which strong stock will run in the first hour (2025-07-09).
- **Evidence:** EV-R-20250805-005-a, EV-R-20250805-004-a, EV-R-20250805-018-a, EV-R-20251031-013-a, EV-S-20251001-006-a, EV-R-20241205-014-a, EV-R-20250501-003-a, EV-R-20250805-001-a · **Charts:** IMG-4ff0e8a0f523, IMG-04cf95c0ef53, IMG-13434cc9f874
- **Counterexamples / exceptions:** EV-R-20250830-005-a (OPAD); EV-R-20250710-010-a.
- **Support timing:** decision-time accounts 1, after the fact 7, posted live 1, on 5 dates · **Period:** 2024-12-04 to 2025-10-30

### KR-0220 · Daily-chart families organise the watchlist
- **Statement:** Oliver's watchlist sheet has columns for:
  - "Day 1 Fresh News" (up and down) and "Day2";
  - "Daily Over extend (Up)" and "Up and Turn Backside";
  - "Daily Over extend (Down)" and "Down and Trun Backside" (as written);
  - "Daily 123 Breakout".

  For over-extended names his preferred attack day is the first day price breaks the prior daily bar low. He sets alerts on strong, high-volume day-1 names to catch a later small pullback and second breakout. In September 2025 he widened his scope to daily, day-2 and low-float names.
- **Type:** practice
- **Classification:** OBSERVED · **Confidence:** HIGH — the sheet is visible (2025-10-20), and the same families appear in watchlist notes and statements from 2024-12-04 on.
- **Applies when:** building the multi-day watchlist. **Does not apply / limits:** in September 2025 he said he did not yet know how to handle a list full of daily up-trend over-extended names.
- **Evidence:** EV-R-20251021-019-a, EV-R-20250101-002-a, EV-S-20241231-009-a, EV-R-20241205-014-a, EV-R-20251005-039-a, EV-R-20251003-013-a, EV-R-20250507-024-a, EV-R-20250507-029-a, EV-R-20250904-008-a, EV-R-20251021-050-a, EV-R-20250515-010-a · **Charts:** IMG-55077d54cbd3, IMG-4ff0e8a0f523
- **Counterexamples / exceptions:** EV-R-20250925-028-a (unsure how to handle daily up-trend over-extended names).
- **Support timing:** decision-time accounts 2, after the fact 9, posted live 1, on 9 dates · **Period:** 2024-12-04 to 2025-10-20

### E. Premarket screening and the watchlist

### KR-0221 · A pre-open watchlist with levels, alerts, grades and a risk row
- **Statement:** Before the open Oliver posts a watchlist containing:
  - names with a level or plan ("25 daily break", "alert pm low", "tough, only wait break high", "daily break 18.5");
  - alerts at premarket highs or prior-bar lows;
  - letter grades and a "max stop" risk row;
  - sometimes a session note: "today no one stock i like"; "watch all chinese name ... look for the strongest to play in open"; ‘short bias only if SPY breaks Monday's low’, with no specific stock.

  For about a month before 2025-10-14 he also filled a watchlist spreadsheet "every afternoon", which he called that month's big improvement.
- **Type:** practice
- **Classification:** OBSERVED · **Confidence:** HIGH — watchlist screenshots or posts from at least eight sessions (2024-10-07 to 2025-09-30) and statements on 2025-10-14, 2025-10-20 and 2025-11-24.
- **Applies when:** every session he prepares. **Does not apply / limits:**
  - Some lists say nothing is attractive (KR-0224).
  - When the afternoon sheet is made, relative to US hours, is not stated.
- **Evidence:** EV-R-20241008-017-a, EV-R-20241205-014-a, EV-S-20241210-003-a, EV-S-20241210-003-b, EV-R-20241220-002-a, EV-S-20241231-009-a, EV-R-20250410-002-a, EV-R-20250501-003-a, EV-R-20250522-004-a, EV-R-20250805-001-a, EV-S-20250930-013-a, EV-R-20251015-056-a, EV-R-20251021-019-a, EV-R-20251125-036-a · **Charts:** IMG-e538757f667b, IMG-4ff0e8a0f523, IMG-f0d0c453653e, IMG-04cf95c0ef53, IMG-13434cc9f874, IMG-55077d54cbd3
- **Counterexamples / exceptions:** EV-R-20250402-005-a (CORT traded from an alert, not from the watchlist); EV-S-20241231-004-a (the quantum names came from a month of tracking, not the scanner).
- **Support timing:** decision-time accounts 10, after the fact 4, posted live 2, on 14 dates · **Period:** 2024-10-07 to 2025-11-24

### KR-0222 · Premarket chart preferences: tight range, steady trend, clear direction
- **Statement:** Oliver's premarket preferences:
  - His ‘first choice’ is the stock ranging tightest premarket, because its premarket high becomes the breakout level.
  - The premarket he likes and teaches is a small range with a steady trend into the open: an uptrend ranging at the high, or a downtrend ranging at the low.
  - Premarket structure reveals the direction to hold.

  He reads premarket with the same price-action principles as regular hours ("actually same price action apply to pre market only", followed by "futu yesterday is a good example of good pre market price action").
- **Type:** preference
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on four dates (2024-12-09, 2025-01-03, 2025-03-28, 2025-05-29), with a decision-time account for 2025-01-03, and matched by alerts placed at premarket highs on the 2024-12-09 watchlist; originals R-20241210-005/-006, R-20250107-014..016 and S-20241210-001..004 checked.
- **Applies when:** ranking names for the opening drive. **Does not apply / limits:** these are selection preferences; the entry trigger belongs to [Entry_Logic.md](Entry_Logic.md).
- **Evidence:** EV-R-20241210-005-a, EV-R-20250107-014-a, EV-R-20250530-010-a, EV-R-20250329-006-a, EV-R-20250530-006-a, EV-S-20241210-001-a, EV-S-20241210-004-a, EV-S-20241210-003-a, EV-R-20250502-012-a, EV-R-20250502-019-a
- **Counterexamples / exceptions:** EV-R-20250710-010-a (in July 2025 premarket could not show which stock would run).
- **Support timing:** decision-time accounts 2, after the fact 8, posted live 0, on 6 dates · **Period:** 2024-12-09 to 2025-05-29

### KR-0223 · Premarket over-extension and a missing gap lower a candidate
- **Statement:** Signals that lower a candidate in premarket:
  - **Over-extension in the trade direction:** he dislikes chasing a premarket move that is already stretched ("i dont like chasing").
  - **Weak premarket in the wrong context:** a weak premarket favours an opening drive down only on a stock breaking daily support or in an over-extended uptrend, not on one already far extended down (EA, 170 to 140 to 117).
  - **Too big a drop:** names down about 30% premarket "all drop too much for me".
  - **No gap:** an over-extended stock that had not gapped was not monitored at the open.
- **Type:** disqualifier (context-dependent)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — his decision-time views on 2025-01-02, 2025-01-08, 2025-01-23 and 2025-04-25, all posted after those sessions, so none is a live premarket record; originals R-20250106-010..012 and R-20250124-014..018 checked.
- **Applies when:** final premarket ranking. **Does not apply / limits:**
  - Extreme gap-downs flip to long candidates (KR-0217).
  - The SMMT case shows the no-gap choice can cost a later move.
- **Evidence:** EV-R-20250106-010-a, EV-R-20250109-002-a, EV-R-20250124-014-a, EV-R-20250124-018-a, EV-R-20250426-020-a, EV-R-20241108-009-a, EV-R-20250502-016-a, EV-R-20250502-017-a
- **Counterexamples / exceptions:** EV-R-20250426-026-a (SMMT broke down at about 11:33 after being left unmonitored; he called it a miss).
- **Support timing:** decision-time accounts 5, after the fact 3, posted live 0, on 6 dates · **Period:** 2024-11-07 to 2025-05-01

### KR-0224 · An empty premarket means wait, not force
- **Statement:** When premarket offers nothing, Oliver:
  - plans a "safe day";
  - waits for Trade Ideas alerts and intraday opportunities;
  - says he needs only one or two opportunities he can capture.

  Several reviews credit a day's profit to intraday alerts rather than premarket preparation ("today my winning not from pre market ... from 即市trade idea capitulation call out"). A live note records the lesson that he must listen to trade ideas when premarket suggests no opportunity.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on at least eight dates (2024-09-13 to 2025-10-23), with decision-time accounts (the 2024-12-06 watchlist, and reviews of 2024-12-10, 2025-04-01 and 2025-04-09), all posted after the session.
- **Applies when:** the premarket watchlist is empty or graded C. **Does not apply / limits:** no-trade and loss-limit decisions are covered in [Risk_Management.md](Risk_Management.md) and [Market_Context.md](Market_Context.md).
- **Evidence:** EV-R-20240916-002-a, EV-R-20240916-003-a, EV-R-20240916-011-a, EV-S-20241210-003-b, EV-R-20241212-002-a, EV-R-20241213-002-a, EV-R-20250219-001-a, EV-R-20250402-005-a, EV-R-20250410-002-a, EV-R-20250603-002-a, EV-R-20250603-003-a, EV-S-20250923-009-a, EV-R-20251023-031-a
- **Counterexamples / exceptions:** EV-R-20250917-002-a (on a dull day the waiting turned into constant switching between stocks, though he never sized big).
- **Support timing:** decision-time accounts 4, after the fact 9, posted live 2, on 10 dates · **Period:** 2024-09-13 to 2025-10-23

### F. Scanner and intraday discovery

### KR-0225 · The Trade Ideas layout is organised by setup, with liquidity floors
- **Statement:** Oliver's Trade Ideas Pro layout (shared on 2024-12-30) has 13 top lists and 4 alert windows. The alerts are spoken aloud. Each window is named after one of his setups or situations:
  - "Vol Price Spike", "Volume Leaders", "Earning";
  - "Low float downtrend", "Gappers > 4% low float";
  - "Capitulation Upside" / "Capitulation Downside", "Capitulation Mid cap", "Small Capi upside" / "Small Capi downside";
  - "Bouncy Ball", "Down Gappers", "Second Day Play".

  Each window has its own floors for price, float, RVOL and volume, and they cover NYSE, ARCA, AMEX and Nasdaq including outside market hours. In October 2024 he said his alert set was "almost only for short" and that he needed to build long-side trade ideas.
- **Type:** practice
- **Classification:** OBSERVED · **Confidence:** HIGH — the structure is read from his own file and corroborated by a "Capitulation Mid cap" alert window credited with a day's profit (2025-09-23) and by reviews. The exact thresholds are a single 2024-12-30 snapshot and carry only MEDIUM confidence.
- **Applies when:** premarket and intraday discovery. **Does not apply / limits:**
  - Some filters have undocumented meanings (inverted min/max ranges; a "U0" field).
  - The layout after 2024-12-30 is UNKNOWN.
- **Evidence:** EV-S-20241231-001-a, EV-S-20241231-001-b, EV-S-20241231-001-c, EV-S-20241231-001-d, EV-S-20241231-001-f, EV-S-20241231-001-g, EV-S-20241231-001-h, EV-S-20241231-001-i, EV-S-20241231-001-j, EV-S-20241231-001-k, EV-S-20241231-001-l, EV-S-20250923-009-a, EV-R-20241029-019-a · **Charts:** IMG-258d6411e60c
- **Counterexamples / exceptions:** EV-R-20250621-013-a (his capitulation filter missed a $0.07 stock); EV-S-20241231-004-a (the day's names did not come from the scanner).
- **Support timing:** decision-time accounts 11, after the fact 2, posted live 12, on 3 dates · **Period:** 2024-10-28 to 2025-09-23

### KR-0226 · Intraday discovery: alerts, the 10:30 re-scan and the gap list
- **Statement:** During the session Oliver finds names in three ways:
  1. live Trade Ideas capitulation and setup alerts;
  2. around 10:30 ET, a check of the "up most from the open" list for strong stocks ranging near the high, with alerts set at those highs;
  3. the gap list, followed by a chart and tape check: "i check the gap up stock in trade idea ... and see flat line ... that interest me ... then i check the tape ... saw hold ask ... then become my main watch".

  He keeps monitoring what is strong today and sets alerts at those highs.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — described on at least six dates (2024-12-10 to 2025-10-23), with a same-day account of the 10:30 scan finding NIO (2025-06-04) and his answer in the room about AIIO (2025-09-26); originals R-20250214-010..016, R-20250605-003..007 and S-20250926-006..012 checked.
- **Applies when:** the premarket list is thin or new leaders emerge. **Does not apply / limits:** he called the 10:30 scan a "new playbook" in February 2025; how often he ran it later is not documented.
- **Evidence:** EV-R-20250214-012-a, EV-R-20250605-005-a, EV-R-20250605-006-a, EV-R-20250530-024-a, EV-S-20250926-009-a, EV-S-20250923-009-a, EV-R-20251023-031-a, EV-R-20241212-002-a, EV-R-20250710-012-a, EV-R-20250710-052-a, EV-R-20250402-005-a
- **Counterexamples / exceptions:** none found. Searched trade selection rationales mentioning "alert", "scan" or "searched".
- **Support timing:** decision-time accounts 4, after the fact 7, posted live 3, on 9 dates · **Period:** 2024-12-10 to 2025-10-23

### KR-0227 · Switch quickly to the moving stock, but do not churn on dull days
- **Statement:** Oliver's lessons on switching pull in opposite directions:
  - **Too slow:** "Im still too slow to change stock ... need to be fast and actively change the stock" is a repeated mistake, as is missing opportunities while "too focus keep watching sub 1".
  - **Too restless:** on a dull day he faults himself for continually changing stocks while never sizing big.
  - **Keep watching strength:** after an early scalp he missed the later move.

  On 2025-04-07 lag stopped him switching after the open.
- **Type:** discretionary judgement
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated on six dates (2025-04-07 to 2025-10-14) in reviews; no rule reconciles the opposing lessons.
- **Applies when:** managing focus during the session. **Does not apply / limits:** none documented.
- **Evidence:** EV-R-20250829-004-a, EV-R-20250829-006-a, EV-R-20251015-002-a, EV-R-20250917-002-a, EV-R-20250408-007-a, EV-R-20250410-003-a, EV-R-20250708-010-a
- **Counterexamples / exceptions:** EV-R-20250917-002-a (that day the switching itself was the fault).
- **Support timing:** decision-time accounts 1, after the fact 6, posted live 0, on 6 dates · **Period:** 2025-04-07 to 2025-10-14

### G. Relative strength, sectors and themes

### KR-0228 · The group leader or index frames which stock to trade
- **Statement:** Oliver selects names through their group:
  - FXI or KWEB for Chinese stocks;
  - NVDA, monitored ‘as an index’, for AI names;
  - SPY and QQQ for large caps.

  He looks for the previous session's strongest sector for opening drives and watches the whole industry when news hits it (‘if you watch NKE you should also watch KSS, LULU and GAP’). On 2025-01-27 he waited for NVDA's day-low break, then shorted as many AI stocks as he could.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on at least six dates (2024-10-03 to 2025-11-24), with decision-time accounts for 2025-01-27; originals R-20250128-031/-032, R-20250405-025..029, R-20241210-001..003 and R-20241108-005..013 checked.
- **Applies when:** sector and theme days. **Does not apply / limits:** index and regime reading itself belongs to [Market_Context.md](Market_Context.md).
- **Evidence:** EV-R-20241004-019-a, EV-R-20241008-028-a, EV-R-20241108-009-a, EV-R-20241210-002-a, EV-R-20241210-029-a, EV-R-20250128-016-a, EV-R-20250128-022-a, EV-R-20250128-024-a, EV-R-20250128-031-a, EV-R-20250405-004-a, EV-R-20250405-027-a, EV-R-20250405-028-a, EV-R-20251125-029-a
- **Counterexamples / exceptions:** none found. Searched topic_selection for sector days where he traded against the leader's direction.
- **Support timing:** decision-time accounts 4, after the fact 9, posted live 0, on 7 dates · **Period:** 2024-10-03 to 2025-11-24

### KR-0229 · Relative strength and weakness pick the name and can overturn the plan
- **Statement:** Oliver uses relative behaviour in four ways:
  - **‘If something should go down but doesn't, it is strong’:** this turned a planned FUBO short into a long read.
  - **Shorts:** he picks the weakest in a group, e.g. RGTI over QUBT and QBTS, because RGTI's prior daily bar was red.
  - **Longs:** he picks large caps that hold up against SPY and QQQ, or normally strong no-news stocks that merely fell with the market.
  - **Pullbacks:** over-extended names should pull back most easily when the group or market pulls back.
- **Type:** discretionary judgement
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on at least five dates (2024-09-26 to 2025-03-04), applied in trades on 2024-09-26 and 2025-01-08; originals R-20250109-010..017, R-20250305-016..019 and R-20240927-001..011 checked.
- **Applies when:** choosing within a group and re-checking the plan at the open. **Does not apply / limits:** a stock holding at the top while its peers fall was read as an exhaustion short in one setting and as strength in another (CON-122).
- **Evidence:** EV-R-20250109-011-a, EV-R-20241220-010-a, EV-R-20250305-016-a, EV-R-20250305-018-a, EV-R-20250221-006-a, EV-R-20250123-028-a, EV-R-20240927-001-a, EV-R-20240927-005-a, EV-R-20240927-011-a
- **Counterexamples / exceptions:** EV-R-20240927-011-a (TME held at the top while peers dropped, and he shorted it). See CON-122.
- **Support timing:** decision-time accounts 4, after the fact 5, posted live 0, on 6 dates · **Period:** 2024-09-26 to 2025-03-04

### KR-0230 · Choosing among peers: spread, extension and protection
- **Statement:** When a whole group moves together, Oliver:
  - picks the member that lets him protect himself: the smallest spread and largest liquidity (NIO, TAL, IQ; TAL and XPEV);
  - avoids names where, if price turns, he ‘cannot cut at 0.02 or 0.04’ (BABA, PDD);
  - avoids chasing the most extended leader and trades a peer instead (NIO rather than XPEV).

  Once he traded a laggard (WULF) after missing the leader (CORZ).
- **Type:** preference
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — the statements are clear, but the spread-based pick comes from one regime (Chinese stocks, 2025-04-04 and 2025-04-07) and the extension-based pick from one case (2024-11-07).
- **Applies when:** sector-wide moves. **Does not apply / limits:** the laggard trade conflicts with his usual strongest-or-weakest pick (CON-126).
- **Evidence:** EV-R-20250405-017-a, EV-R-20250405-019-a, EV-R-20250405-022-a, EV-R-20250408-007-a, EV-R-20241108-009-a, EV-R-20250708-013-a, EV-S-20250708-004-a
- **Counterexamples / exceptions:** EV-R-20250708-013-a (the laggard); see CON-126.
- **Support timing:** decision-time accounts 1, after the fact 6, posted live 0, on 4 dates · **Period:** 2024-11-07 to 2025-07-07

### KR-0231 · Hot themes are tracked for weeks and dropped when they cool
- **Statement:** Some of Oliver's best periods came from following one theme rather than the scanner.
  - **December 2024:** his names were quantum stocks that "今日果D scanner 係無出現架" (‘did not appear on the scanner today’); "我追住佢地黎睇左成個月" (‘I have followed them for a whole month’). About 90% of December P&L came from that one sector.
  - **2025-01-08:** he felt the theme was probably nearly played out.
  - **November 2025:** he put a group of partner stocks on the watchlist after the leader broke out, and waited for a pullback.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated during the session on 2024-12-30 and in reviews on 2024-12-26, 2024-12-31 and 2025-01-08, with a separate premarket instance on 2025-11-24.
- **Applies when:** a sector is repeatedly in play. **Does not apply / limits:** the strongest documentation is a single theme (quantum, December 2024 to January 2025).
- **Evidence:** EV-S-20241231-004-a, EV-S-20241231-009-a, EV-R-20241220-002-a, EV-R-20241227-002-a, EV-R-20250101-011-a, EV-R-20250109-034-a, EV-R-20251125-029-a, EV-R-20251125-036-a
- **Counterexamples / exceptions:** EV-S-20241224-001-a (SOUN, in the same hot group, was not watched for personal reasons).
- **Support timing:** decision-time accounts 5, after the fact 3, posted live 2, on 6 dates · **Period:** 2024-12-19 to 2025-11-24

### H. Direction and setup

### KR-0232 · Selection conditions depend on direction and setup
- **Statement:** Oliver attaches a daily context to each setup before he looks for it:
  - **"bouncy ball" breakdown shorts:** only on a gap down or a daily over-extended uptrend ("如果唔係gap down, 或daily over extended up trend, 我唔會去搵bouncy ball breakdown" — ‘if it is not a gap down or a daily over-extended uptrend, I won't look for a bouncy ball breakdown’);
  - **capitulation longs:** a strong daily with an intraday capitulation down;
  - **capitulation shorts:** a weak stock with an intraday capitulation up;
  - **good capitulation candidates:** far from the EMA;
  - **a strong stock gapping down to support:** can go both ways;
  - **gaps generally:** whether the gap opens above or below daily support changes the read.

  An upside extension that is too small is "not an A".
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — each pairing is stated once or twice (2024-11-14 to 2025-10-14). The setup definitions themselves belong to the setup documents and [Entry_Logic.md](Entry_Logic.md).
- **Applies when:** matching a candidate to a setup. **Does not apply / limits:** low-float long conditions are separate (KR-0208).
- **Evidence:** EV-S-20251001-006-a, EV-R-20251015-022-a, EV-R-20250116-023-a, EV-R-20250402-025-a, EV-R-20241115-046-a, EV-R-20250307-031-a, EV-R-20250211-002-a, EV-R-20250502-005-a, EV-R-20250502-009-a, EV-R-20250123-015-a
- **Counterexamples / exceptions:** EV-R-20250222-009-a (ABR, 2025-02-21: his "perfect example" of a bouncy-ball short opened at the level of the day before, in a weak daily, so it had neither context; it is seven months older than the rule). Nothing else found in the trade selection rationales.
- **Support timing:** decision-time accounts 0, after the fact 10, posted live 1, on 9 dates · **Period:** 2024-11-14 to 2025-10-14

### KR-0233 · The direction mix: early short bias, later long preference
- **Statement:** In October 2024 Oliver realised "我是如此short bias" (‘I am so short-biased’), because "我pre market 同開市時搵的股票都係做short 既可能性既多" (‘the stocks I find in premarket and at the open are mostly short possibilities’). He aimed for something like 60/40 instead of 80/20 and set out to build long-side alerts. Later:
  - In 2025 he added long breakouts and low-float longs.
  - In August 2025, after broker restrictions: "now i more like long than short".
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — clear statements on six dates (2024-10-23 to 2025-09-24); trade-level direction counts were not computed for this document.
- **Applies when:** interpreting what his scans surface. **Does not apply / limits:** this records an evolution, not a fixed rule (CON-123).
- **Evidence:** EV-R-20241024-003-a, EV-R-20241024-025-a, EV-R-20241029-019-a, EV-R-20250528-022-a, EV-R-20250625-019-a, EV-R-20250830-009-a, EV-S-20250924-010-a
- **Counterexamples / exceptions:** not applicable (an evolution record).
- **Support timing:** decision-time accounts 0, after the fact 7, posted live 1, on 6 dates · **Period:** 2024-10-23 to 2025-09-24

### I. Timing, rejection, evolution and feedback

### KR-0234 · Selection is layered across the day
- **Statement:** The documented sequence runs:
  1. a watchlist spreadsheet made "every afternoon" (from about September 2025);
  2. a pre-open watchlist post with levels, alerts and grades;
  3. focus at the open on the names that gap and the strongest or weakest in their group;
  4. live Trade Ideas alerts through the session;
  5. a re-scan around 10:30 ET.

  Over-extended names that did not gap were set to alert-only at the open.
- **Type:** practice
- **Classification:** INFERRED · **Confidence:** MEDIUM — each step is documented, but the sequence is assembled by the researcher. The pre-open timing rests on the clock times (08:48 to 09:21) on watchlist posts visible in five screenshots. These are read as US Eastern because the screenshots' "今天/昨天" (today/yesterday) labels only fit the archive posting times on that basis.
- **Applies when:** sessions he prepares. **Does not apply / limits:**
  - Many watchlist screenshots were reposted later in reviews, so the archive posting time is not the preparation time.
  - The afternoon sheet's time zone is not stated.
- **Evidence:** EV-R-20251015-056-a, EV-S-20241210-003-a, EV-R-20241205-014-a, EV-R-20250410-002-a, EV-R-20250426-020-a, EV-R-20250214-012-a, EV-R-20250605-005-a, EV-S-20250923-009-a, EV-R-20251023-031-a · **Charts:** IMG-e538757f667b, IMG-4ff0e8a0f523, IMG-f0d0c453653e, IMG-04cf95c0ef53, IMG-13434cc9f874
- **Counterexamples / exceptions:** EV-R-20250710-010-a and EV-R-20250710-012-a (in July 2025 he said premarket could not tell which stock would run, and he simply watched what was up most in the day).
- **Support timing:** decision-time accounts 5, after the fact 4, posted live 2, on 9 dates · **Period:** 2024-12-04 to 2025-10-23

### KR-0235 · Rejection reasons are specific, not a single filter
- **Statement:** Oliver's recorded reasons for rejecting or ignoring a named stock fall into recurring groups:
  - news on a capitulation;
  - a daily chart in "no man land", or the wrong daily context for the setup;
  - already too extended premarket;
  - no longer in play;
  - strength where weakness was expected, or the reverse;
  - tradability: not shortable, SSR fills, spread, tiny float, no exit liquidity;
  - an offering price or fresh news spoiling a chart-only read;
  - personal history with the stock.
- **Type:** disqualifier (catalogue)
- **Classification:** OBSERVED · **Confidence:** MEDIUM — each reason is documented, mostly in single cases; the grouping is the researcher's.
- **Applies when:** see the table below. **Does not apply / limits:** rejections recorded after the session may be shaped by the outcome.
- **Evidence:** EV-R-20240909-013-b, EV-R-20241010-001-c, EV-R-20241108-009-a, EV-S-20241224-001-a, EV-R-20241227-002-a, EV-R-20250109-002-a, EV-R-20250109-011-a, EV-R-20250123-015-a, EV-R-20250124-018-a, EV-R-20250307-035-a, EV-R-20250429-006-a, EV-R-20250501-008-a, EV-R-20250502-005-a, EV-R-20250520-010-a, EV-R-20250805-001-a, EV-S-20251003-001-a, EV-R-20251031-004-a, EV-R-20251031-022-a
- **Counterexamples / exceptions:** EV-S-20241224-001-a (the SOUN rejection is ‘purely personal’; he says the stock itself is fine).
- **Support timing:** decision-time accounts 7, after the fact 11, posted live 2, on 16 dates · **Period:** 2024-09-06 to 2025-10-30

| Ticker (trading date) | Reason recorded | Evidence |
|---|---|---|
| MCRB (2024-09-06) | News behind an upside capitulation; he was scared to trade it | EV-R-20240909-013-b |
| REE (2024-09-16) | Capitulation with news rated "not easy" | EV-R-20240918-001-a |
| Chinese names (2024-10-09) | Daily in "no man land"; ignore while there | EV-R-20241010-001-c |
| XPEV (2024-11-07) | Most extended leader; did not chase | EV-R-20241108-009-a |
| SOUN (2024-12-23) | Personal loss history; quantum peers preferred | EV-S-20241224-001-a |
| Quantum trio (2024-12-26) | No longer really in play; daily "no man land" | EV-R-20241227-002-a |
| QBTS, RGTI (2025-01-08) | Down about 30% premarket: ‘dropped too much to short’ | EV-R-20250109-002-a |
| FUBO (2025-01-08) | Refused to fall: short dropped | EV-R-20250109-011-a |
| RXRX (2025-01-22) | Upside capitulation not extended enough: not an A | EV-R-20250123-015-a |
| EA (2025-01-23) | Weak premarket but already far extended down | EV-R-20250124-018-a |
| CORZ (2025-03-06) | Strong premarket rebound, "not a super weak stock", "no man land" | EV-R-20250307-035-a |
| SMMT (2025-04-25) | No gap: alert-only at the open (later a miss) | EV-R-20250426-020-a |
| PONY (2025-04-28) | Uptrend background, little short interest | EV-R-20250429-006-a |
| SBUX, SNAP (2025-04-30) | No good "bouncy ball" breakdown expected | EV-R-20250501-008-a |
| ARVN (2025-05-01) | Still above daily support; premarket kept bouncing | EV-R-20250502-005-a, EV-R-20250502-016-a |
| PTIX (2025-05-19) | 400k float: 600-share test only | EV-R-20250520-010-a |
| REPL (2025-08-04) | "B, but not shortable" | EV-R-20250805-001-a |
| TSHA (2025-10-02) | Wicks on every bar ("chok") | EV-S-20251003-001-a |
| FMC (2025-10-30) | No long: long-term downtrend, bad fundamentals, fresh news, first-day gap | EV-R-20251031-004-a |
| CLF (2025-10-30) | Offering price spoils the chart-only read | EV-R-20251031-022-a |
| ZONE (2025-11-10, after the fact) | News made the short wrong; no liquidity to exit | EV-R-20251111-011-a, EV-R-20251111-013-a |

### KR-0236 · The available pool changes with the cycle, and the watch scope follows
- **Statement:** Oliver describes selection as cycle-dependent:
  - "past 2 month, everyday fresh news have good stuffs"; "sub 1 stock already disappear"; "I need to expand my play into watch more daily, day 2 , long low float world" (2025-09-03);
  - December to January had been a daily over-extended period;
  - in October 2025 many profits came from names that were not day-1 news movers, after his new watchlist.
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated on five dates (2024-09-13 to 2025-10-20), in reviews only.
- **Applies when:** periodic review of what to watch. **Does not apply / limits:** regime classification itself is in [Market_Context.md](Market_Context.md).
- **Evidence:** EV-R-20250904-008-a, EV-R-20250904-009-a, EV-R-20240914-017-a, EV-R-20250109-034-a, EV-R-20251021-050-a, EV-R-20251015-002-a, EV-R-20250722-040-a
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 0, after the fact 7, posted live 0, on 6 dates · **Period:** 2024-09-13 to 2025-10-20

### KR-0237 · Outside idea sources are occasional leads
- **Statement:** A few candidates came from outside Oliver's own scans:
  - a call in a private Discord that he missed (LAES);
  - a third-party live room whose alerts matched his own shorts (NFE). He says he can find such shorts without alerts but gets more opportunities from the room's calls;
  - a chat member's reading of minor news, which shaped a premarket long plan (UNCY).

  He also planned to have another person share live trade ideas in Discord.
- **Type:** practice (optional)
- **Classification:** EXPLICIT · **Confidence:** LOW — three episodes (2024-12-26, 2025-06-10, 2025-09-08) and one plan (2025-07-09).
- **Applies when:** as leads only. **Does not apply / limits:** he does not describe outside calls as a selection rule.
- **Evidence:** EV-R-20241227-015-a, EV-R-20250611-004-a, EV-R-20250611-006-a, EV-R-20250909-016-a, EV-R-20250909-020-a, EV-R-20250710-052-a
- **Counterexamples / exceptions:** EV-R-20250912-017-a (he did not follow the room's NIO long because he was watching another name).
- **Support timing:** decision-time accounts 1, after the fact 5, posted live 0, on 4 dates · **Period:** 2024-12-26 to 2025-09-08

### KR-0238 · Misses feed back into selection tools
- **Statement:** Oliver asks after sessions why he missed a move, what change would prevent the miss, and what scanner setting would surface it first. Misses led to four changes:
  - a 10:30 strong-stock scan (2025-02-13);
  - adding names beyond day 1 and day 2, such as PONY, to the watchlist (2025-05-06);
  - keeping a capitulation candidate list with alerts (2025-05-14);
  - the afternoon watchlist sheet (by 2025-10-14).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated on six dates (2025-02-13 to 2025-10-20) in reviews. The improvement he reports is his own impression.
- **Applies when:** post-session review. **Does not apply / limits:** none documented.
- **Evidence:** EV-R-20250728-024-a, EV-R-20250214-012-a, EV-R-20250507-024-a, EV-R-20250507-029-a, EV-R-20250515-010-a, EV-R-20251015-056-a, EV-R-20251021-050-a, EV-R-20250625-024-a
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 0, after the fact 8, posted live 0, on 7 dates · **Period:** 2025-02-13 to 2025-10-20

## Contradictions

### CON-120 · Capitulation with news: avoid, or trade?
- **Position A (avoid, or rate lower):**
  - MCRB, 2024-09-06: EV-R-20240909-013-b.
  - REE, 2024-09-16: EV-R-20240918-005-a.
  - GEO, 2024-11-06: EV-R-20241107-015-a.
  - "如果無news, 更加想打", 2025-07-10: EV-R-20250711-027-a.
  - The four-point capitulation checklist including "no news", 2025-07-24: EV-R-20250725-005-a.
- **Position B (news-driven capitulations traded or liked):**
  - FLNC earnings capitulation, 2025-02-11, a loss: EV-R-20250212-008-a, EV-R-20250212-037-a.
  - HUMA "Tier 1 gap", 2025-10-07, ‘liked the capitulation long’: EV-R-20251008-019-a, EV-R-20251008-024-a.
- **Possible explanation:** a setup difference. The no-news preference targets intraday capitulation reversals. Fresh-news gaps are judged as a separate family where the news itself is weighed (bounce value relative to fundamentals, KR-0215; Tier 1 gap, EV-R-20251008-003-a). The FLNC loss and his remark that he already knew the lesson fit Position A.
- **Status:** OPEN (partly explained).
- **Later evidence:** settled (Tradable but hard; no news is the easy case). He names the condition: without news, a tape-driven capitulation is easy mode; with news it is hard unless you are very sure of the impact. On IBRX he says that, once he knew the news, he waited for a doubled-volume bar. His own list of lots says that the first two of four, small and without a stop, came before it. EV-R-20260325-051-a, EV-R-20260325-031-a, EV-R-20260325-043-a, EV-R-20260325-015-a

### CON-121 · "A real news catalyst" versus no-news candidates
- **Position A:**
  - ‘a real news catalyst is needed to day trade’, 2025-06-25: EV-R-20250626-006-a.
  - News in the breakout checklist, 2025-05-19: EV-R-20250520-015-a.
  - Good news plus good daily, 2024-10-16: EV-R-20241017-006-a.
- **Position B:**
  - No news preferred for capitulation: EV-R-20250711-027-a.
  - No-news daily runners watched or traded: U, 2024-12-04, EV-R-20241205-004-a; WULF, 2024-10-21, EV-R-20241022-025-a.
  - Normally strong no-news stocks bought after an SPY drop, 2025-02-20: EV-R-20250221-006-a.
  - Profits from names that were not day-1 news movers, 2025-10-20: EV-R-20251021-050-a.
- **Possible explanation:** a setup difference. The catalyst requirement belongs to day-1 momentum and breakout longs. Capitulation and daily-structure plays treat the absence of news as neutral or positive.
- **Status:** EXPLAINED (setup difference; researcher inference, MEDIUM).

### CON-122 · Holding up while peers fall: short or long?
- **Position A:** TAL and TME stayed at the top after other Chinese stocks dropped, and he shorted them as "Capitulation" (2024-09-26): EV-R-20240927-001-a, EV-R-20240927-005-a, EV-R-20240927-011-a.
- **Position B:**
  - FUBO ‘should go down but doesn't’, so it is strong and the short was dropped (2025-01-08): EV-R-20250109-011-a.
  - Large caps holding against SPY and QQQ became longs (2025-03-04): EV-R-20250305-016-a, EV-R-20250305-018-a.
- **Possible explanation:** the daily position decides how relative strength is read. In A the names had just spiked to an upside extreme with their group, so holding at the top read as exhaustion. In B the names were holding near support during a market sell-off.
- **Status:** OPEN. The Position A shorts were small or impulsive and have no documented result, and four days later he regretted shorting the front side (EV-R-20241001-014-a). A change of method explains the pair as well as the daily position does, and the evidence cannot separate them.
- **Later evidence:** no new evidence. No later case of a name holding up while its peers fall.

### CON-123 · Short bias versus long preference
- **Position A:**
  - "我是如此short bias" (‘I am so short-biased’); scans surface shorts (2024-10-23): EV-R-20241024-003-a.
  - Alerts "almost only for short" (2024-10-28): EV-R-20241029-019-a.
- **Position B:**
  - More long breakouts (2025-05-27): EV-R-20250528-022-a.
  - Low-float longs, his own estimate of about 70% of June profit (2025-06-24): EV-R-20250625-019-a.
  - "now i more like long than short" (2025-08-29): EV-R-20250830-009-a.
- **Possible explanation:** evolution, through a deliberate effort to add longs (2024-10), new long setups learned in 2025, and broker short and SSR restrictions (2025-08).
- **Status:** EXPLAINED (evolution).

### CON-124 · Low-float names: rarely, then the main earner, then a refocus
- **Position A:** he "rarely" plays the low-float breakout (2024-10-15), EV-R-20241016-003-a; low float is a ‘harder path’ (2024-12), EV-R-20241226-003-a.
- **Position B:** low-float longs gave about 70% of June 2025 profit (his estimate), EV-R-20250625-019-a; OP-type low floats were his main recent profit (2025-07-21), EV-R-20250722-033-a.
- **Position C:**
  - At the new broker he refocused on mid and large caps (2025-07-21): EV-R-20250722-040-a.
  - He planned to expand into the "low float world" again (2025-09-03): EV-R-20250904-008-a.
  - Low-float sub-$1 names have "no value" (2025-10-09): EV-R-20251010-045-a.
- **Possible explanation:** evolution, broker constraints and the market cycle (KR-0236).
- **Status:** EXPLAINED (evolution).

### CON-125 · ‘Can avoid’ high-priced stocks versus trades in them
- **Position A:** ‘one can avoid all high-priced stocks’ (2024-09-13), EV-R-20240916-006-a; ENPH, a high-priced name with heavy slippage (2025-05-22), EV-R-20250523-004-a.
- **Position B:**
  - PDD near 98 (2024-09-12): EV-R-20240913-005-a.
  - SNOW 115 (2024-09-25): EV-R-20240926-014-a.
  - TSLA (2025-03-11): EV-R-20250312-025-a.
  - AVGO, a lag loss (2025-01-27): EV-R-20250128-036-a.
- **Possible explanation:** ‘can avoid’ is permissive, not a ban. When he traded these names, size was small and he noted slippage.
- **Status:** EXPLAINED (wording).

### CON-126 · Strongest in the group versus the laggard
- **Position A:**
  - "look for the strongest to play in open" (2024-12-09): EV-S-20241210-003-a.
  - Strongest sector for opening drives: EV-R-20241210-002-a.
  - Weakest for shorts: EV-R-20241220-010-a.
- **Position B:** a WULF long as the laggard after missing the leader CORZ (2025-07-07): EV-R-20250708-013-a, EV-S-20250708-004-a.
- **Possible explanation:** a substitute trade after a missed leader. It is a single case.
- **Status:** OPEN.
- **Later evidence:** still open. He still selects the names most in play by premarket volume. Once he bought TSLA, up 1%, rather than chase robotics names up over 10%: a single swing trade. EV-R-20260130-003-a, EV-R-20260115-008-a, EV-R-20251204-030-a

### CON-127 · Offering gap-downs: bounce or continuation?
- **Position A:**
  - Few offering gap-downs run lower unless huge or serial (2025-10-06): EV-R-20251007-014-a.
  - A direct offering with a huge gap down has a high probability of going up (2025-10-15): EV-R-20251016-084-a.
- **Position B:**
  - CODX (2025-10-28): a direct offering of a very large share of the float, rated "very bad"; the offering price is the target, so a short toward it was sensible (EV-R-20251029-011-a, EV-R-20251029-014-a, EV-R-20251029-018-a; TRD-20251028-CODX-01).
  - Stocks that gap down on an offering open around the offering price: EV-R-20251029-019-a.
- **Possible explanation:** the ‘unless huge’ clause, and where the stock opens relative to the offering price, may reconcile them. Oliver described this as an observation in progress.
- **Status:** OPEN.
- **Later evidence:** settled (Price versus offering price decides). The offering price is the target: room above it favours continuation down; once there, no short chase and a bounce long is possible. An offering priced at the market (LAES) names no such price; he then looks at float and size. After SIDU he adds that he does not like trading offering names. EV-R-20260421-005-a, EV-R-20260421-011-a, EV-R-20260317-005-a, EV-R-20260317-021-a

## Open questions and evidence gaps

1. **Numeric thresholds.** No numeric limit is documented for spread, RVOL ("in play"), market capitalisation or price, apart from the 2024-12-30 scanner snapshot (UNKNOWN). The scanner layout after that date is also UNKNOWN.
2. **Float/price ratio.** Its unit and status rest on one conversation (KR-0206; ESC-DB-S-01-03 UNRESOLVED).
3. **Grade criteria.** The A/B/C criteria are never written down. How grade maps to size is for [Risk_Management.md](Risk_Management.md).
4. **Class playbook template.** It is unproven that the class playbook checklist (which starts with "stock in play") is Oliver's own template (ESC-DB-S-01-01, ESC-DB-S-02-02 UNRESOLVED). Oliver's "rule 1" and his letter grades agree with it, but authorship is not shown.
5. **Timing of preparation.** The afternoon spreadsheet's timing is not stated. The pre-open timing depends on reading screenshot clocks as US Eastern (KR-0234).
6. **How candidates were found.** Of 345 non-student trades with a selection rationale in `01_Data/Trades.jsonl`, a keyword match on the extraction paraphrase gives:

   | Discovery route | Trades |
   |---|---|
   | News | 28 |
   | Watchlist or premarket plan | 21 |
   | Multi-day or day-2 tracking | 17 |
   | Trade Ideas alert | 9 |
   | Liquidity or spread | 9 |
   | Sector, peer or index | 8 |
   | Room or third-party call | 5 |
   | Intraday scan | 3 |

   Most rationales describe the chart, not how the stock was found. These are researcher keyword counts on paraphrases and are indicative only; a manual coding pass would be needed for reliable shares.
7. **Open contradictions.** CON-120, CON-126 and CON-127 remain open. The offering study (KR-0216) covers one month only.
8. **Late-period practices.** Whether the news database, the offering checklist, the afternoon sheet and the long preference lasted after 2025-11-30: see the section ‘Later evidence’ here and in [Strategy_Evolution.md](Strategy_Evolution.md).
9. **Charts.** No selection claim depended on a disputed chart reading. The watchlist and scanner screenshots cited were viewed directly: IMG-e538757f667b, IMG-4ff0e8a0f523, IMG-f0d0c453653e, IMG-04cf95c0ef53, IMG-13434cc9f874, IMG-55077d54cbd3, IMG-258d6411e60c.

<!-- later-evidence:start topic -->
## Later evidence (December 2025 to June 2026)

The rules above were frozen on evidence up to 30 November 2025. They were compared with the later months through the 60 master rules ([Holdout_Rule_Check.md](../06_Validation/Holdout_Rule_Check.md)); a rule that is not listed here gained nothing new. New rules: [Later_Evidence.md](Later_Evidence.md), [Support_After_a_Fall.md](Support_After_a_Fall.md).

| Rules here | What the later months add | Source |
|---|---|---|
| KR-0232 | **Contradicted in that part; read it as a preference.** This is about the part that limits the bouncy-ball short to a gap down or a daily over-extended uptrend. NFE (March 2026, his "A+ Trade") had neither, and on DVLT (January 2026) a gap up had faded. The rest of the rule stands. | EV-R-20260319-001-a, EV-R-20260319-004-a, EV-R-20260110-004-a |
| KR-0217 | **Adds.** Trigger and stop: buy the first move up, stop at the day low. A bankruptcy stays a short. | EV-R-20251212-014-a, EV-R-20251217-002-a; KR-1308 |
| KR-0216 | **Adds.** First ask whether a price is named. KR-0404 now has five dates instead of two. | KR-1322, KR-1323 |
| KR-0201 | **Through KR-0005.** His 4 February watchlist sheet grades names with numbers (1, 2, 3, 7), not letters. An A+ grade can rest on news knowledge (IRBT bankruptcy), implying holding rather than quick covering. | EV-R-20260109-012-a, EV-R-20251217-002-a, EV-R-20251218-017-a, EV-R-20251223-004-a |
| KR-0219 | **Through KR-0024.** A very strong open drive, or a premarket uptrend that breaks its high, can override the bigger-picture bias for the day. | EV-S-20260131-033-a, EV-R-20260305-013-a, EV-S-20260607-003-a, EV-R-20260310-005-a |
| KR-0211, KR-0212, KR-0213, KR-0214, KR-0215 | **Through KR-0028.** News type matters: offerings are judged by price, size and at-the-market terms; capitulation on news is 'hard mode'. For swing longs he now checks gap-up news first. | EV-R-20251209-004-a, EV-S-20251209-007-a, EV-R-20251224-010-a, EV-R-20260317-005-a |
| KR-0228, KR-0229, KR-0230 | **Through KR-0030.** On a theme day he bought the laggard so as not to chase peers that had already gapped (a swing, not a day trade). A leveraged ETF can replace a wide-spread stock. | EV-R-20251204-030-a, EV-R-20251204-027-a, EV-R-20251202-008-a |
| KR-0221 | **Through KR-0035.** Prepared plans can be two-sided (long above, short below a range). A watchlist sheet also carries a market view and a day-level risk grade. | EV-R-20251205-047-a, EV-R-20260130-008-a, EV-R-20260310-010-a, EV-R-20260310-014-a |
| KR-0222, KR-0223 | **Through KR-0037.** After a massive gap down, a premarket range with no opening selling supports a long against the gap. A name's own opening habit can replace the premarket structure. | EV-R-20251202-003-a, EV-R-20260320-010-a, EV-R-20260310-005-a, EV-R-20260116-005-a |

Contradictions logged here, by June 2026: CON-120 settled, CON-122 no new evidence, CON-126 still open, CON-127 settled. Each block above has the details.
<!-- later-evidence:end topic -->

## Related documents

- [Market_Context.md](Market_Context.md): market regime, index and sector context.
- [Entry_Logic.md](Entry_Logic.md): triggers and confirmation once a stock is selected.
- [Exit_Logic.md](Exit_Logic.md): exits and targets.
- [Risk_Management.md](Risk_Management.md): position size, stops and daily limits (including how grade and liquidity set size).
- [Psychology.md](Psychology.md): discipline and review habits.
- [Working notes for this task](../08_Intermediate/Synthesis/P5-SEL/notes.md).
