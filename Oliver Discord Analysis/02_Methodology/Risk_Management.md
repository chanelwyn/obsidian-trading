---
title: Risk Management
type: methodology
status: final
version: 1.0
phase: 5
task_id: P5-RISK
generated_by: risk-psychology-analyst
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, methodology, risk, position-sizing, stops]
---
# Risk Management

## Purpose and scope

This document reconstructs how Oliver controls risk in his discretionary day trading. It covers position sizing and risk allocation, stop placement and adjustment, scaling in and out, loss containment, the conditions under which he reduces exposure or stops for the day, and his recurring risk mistakes. For each point it separates what Oliver **says** (EXPLICIT) from what he **does** in documented trades, fill tables and watchlist screenshots (OBSERVED), and notes where the two differ.

- Training material only: ET trading dates up to 2025-11-30. What came later is added in the parts marked ‘Later evidence’. Existing summaries and rulebooks were not used.
- Trade management while a position is open and exit targets are treated in [Trade_Management.md](Trade_Management.md) and [Exit_Logic.md](Exit_Logic.md). This document covers only their risk side (where the stop sits, how size is reduced). Emotional state, discipline and fatigue are treated in [Psychology.md](Psychology.md). Here they appear only as conditions that change exposure.
- This is research into a documented method, not advice. Dollar figures are Oliver's own statements about his trades or examples. They are not account data, and none of them were verified against broker records.
- Working notes and the verification log are in `08_Intermediate/Synthesis/P5-RISK/notes.md`.

## Summary

- Oliver sizes by **setup grade and expected value (EV)**, capped by **liquidity, spread and slippage**. He does not use a fixed dollar risk or "R" unit. He defines "A+" by whether he can "size very aggressively and hold longer" (KR-0600, KR-0602, KR-0604).
- In February 2025 he stated a tiered procedure: return to a base of about 1,800 (units not stated, presumably shares) after an A setup, and move up to the 4k, 7k or 14k tier only after a conscious EV check at entry (KR-0601).
- **Stops are tight by default.** The usual reference is the trigger bar (1-minute breakout bar low or high) or one cent beyond the level. He gives his average loss as about 0.03-0.04 per share, with 0.02 as the best case (KR-0607, KR-0608). He uses a wider **day-low stop** for strong-news, capitulation and daily or swing setups, and pairs it with smaller size (KR-0609).
- His loss-control logic depends on time: a trade that "should go right away" and does not is cut or reduced, because "EV go down a lot" while it sits (KR-0613).
- Scaling is asymmetric in his own trades. He adds on fresh triggers in his favour (KR-0614) and splits exits, taking part on momentum loss or a target and leaving the rest on a bar stop (KR-0616). No general rule on averaging down was found. Repeated entries against a move appear mainly as self-declared mistakes (KR-0615).
- **Daily loss cap ("max stop").** From April 2025 his premarket watchlist carries a `max stop: A/B/C` row. C means "give up" after a loss of about 300 (200-400 on boring days), and A means about 700-800 on rare "A+++" days. In November 2025 he set a day-trading maximum loss of about 200 USD (KR-0617).
- He reduces exposure on low-opportunity or "boring" days, later in the session (after about 10:30-10:40 ET), when the platform lags, and when volume or tape confirmation is missing (KR-0620 to KR-0624). The triggers he states for stopping for the day are the max-stop loss, a drawdown from the day's peak, fatigue, and no opportunity by about 10:30 (KR-0625).
- **Recurring risk mistakes** (catalogue of 32 dated items): size too large for the liquidity, causing first-minute losses of 0.8k-1.8k on several dates; overtrading on boring or laggy days; chasing over-extended moves with a tight stop; repeated entries against a strengthening move; and, in the opposite direction, under-sizing or cutting A+ trades too early (KR-0626 to KR-0629).
- **Stated rules and observed behaviour diverge in five places** (CON-040 to CON-044): how long to trade each day, the 1-minute versus 2-minute bar trail, daily caps versus single losses above them, cutting size after losses, and ‘hold half on the bar stop’ versus full early exits.
- Almost all support comes from Oliver's post-session reviews. Only a few items were posted live (PRE/RTH) or are artefacts of the session itself (fill tables, watchlist screenshots). No win rate or R multiple can be computed from the trade records (see the next section).

## Evidence base and documentation statistics

**Evidence slice.** `topic_risk.tsv` holds 526 evidence records (485 by Oliver, 41 by students). By temporal class they are 311 RETROSPECTIVE, 78 POST_OUTCOME, 114 DURING_EXECUTION and 23 PRE_DECISION. Most DURING_EXECUTION records are review accounts of how he executed, written after the session. I also searched `evidence_digest.tsv` and `topic_psychology.tsv` by keyword (max loss, shut down, tired, overtrading, average down, size down, tier, chop, drawdown) and searched the original text with `show.py`.

**Trade records** (`01_Data/Trades.jsonl`, 656 trade records; 288 have status `taken`, and all 288 rest on Oliver-authored evidence):

| Field documented in the 288 taken trades | Trades | Missing |
|---|---|---|
| Numeric entry price | 120 | 168 |
| Numeric exit price | 59 | 229 |
| Stop rule or level stated (any form, e.g. "2-min bar low") | about 53 | about 235 |
| Numeric stop level | 20 | 268 |
| Size mentioned (any form, incl. "small", "huge") | 104 | 184 |
| Numeric size (units often not stated) | 58 | 230 |
| P&L note containing a number | 119 | 169 |
| Result labelled (win 100, loss 26, mixed 6, scratch 2) | 134 | 154 unknown |
| `r_multiple` filled | 0 | 288 |
| Numeric entry + numeric stop + share size + result | 1 (TRD-20241111-CLSK-01, whose stop is the break-even stop on the remainder, not the initial stop) | 287 |

Counting method: `../07_Scripts/doc_counts.py`. The ‘stop rule stated’ count uses a lenient text match and excludes entries written "not stated".

**Consequences.** No win rate, average loss, R multiple or expectancy can be computed from the trade records. The 100:26 win-to-loss ratio among labelled results reflects what Oliver chose to review: he often reports losses only as day totals or names them without a trade. It is not a win rate. Oliver's own **stated** figures are: "my win rate only 3x%" (EV-R-20250507-045-a, 2025-05-06); later "now my win rate become 40-50%" after work on selectivity, with journal-app screenshots of three days showing 18, 43 and 32 trades and 41-50% winners per day (EV-S-20250927-005-a, EV-S-20250927-007-a); and "Avg loss 0.03-0.04 around not 0.02" per share (EV-S-20250927-002-a). These are his self-reports and were not recomputed.

**Size range (observed, qualitative).** Stated sizes run from 20 shares (ASML near 739, EV-R-20241016-018-a) to "about 70k" (TLRY, a stock under $1; EV-R-20250710-019-a). In 2024 stated sizes are mostly hundreds of shares up to about 6k. In 2025 they reach 10k-70k, especially in names under $1. Units are often not stated.

## Principles

### A. Position sizing and risk allocation

### KR-0600 · Size follows setup grade: A+ means size aggressively and hold longer
- **Statement:** Oliver lets the grade of the opportunity set the size. "Easy but not A+" trades are taken small. An A+ trade is one where he can "Size very aggressively and hold longer". When one appears he wants to switch to "killer mode" (higher alertness, larger size, longer hold). A good day needs only one such opportunity, sized up.
- **Type:** discretionary judgement (core sizing principle)
- **Classification:** EXPLICIT · **Confidence:** HIGH. Direct statements on at least six separate review dates (2024-09-12 to 2025-11-13), consistent with the sizes he reports for A+ versus "C setup" trades.
- **Applies when:** grading an opportunity before entry; **Does not apply / limits:** the grade itself is discretionary; his scale is in KR-1004 ([Discretionary_Reasoning.md](Discretionary_Reasoning.md)). Liquidity caps size independently (KR-0602).
- **Evidence:** EV-R-20240913-001-a ("Today not many A+ opp for me to really size big"), EV-R-20240913-016-a, EV-R-20250307-015-a, EV-R-20250307-022-a, EV-R-20241220-044-a, EV-R-20251114-015-a, EV-R-20250201-008-a, EV-R-20250522-005-a, EV-R-20250916-008-a, EV-R-20250917-038-a · **Charts:** IMG-79dcf1a0a44b
- **Counterexamples / exceptions:** he often fails to apply it, under-sizing A+ trades (KR-0628). On 2025-03-20 he played "super small size in every C setup" and still made 1.2k from many small trades (EV-R-20250321-015-a, EV-R-20250321-031-a), so C setups are traded, only small.
- **Support timing:** decision-time accounts 0, after the fact 10, posted live 0, on 8 dates · **Period:** 2024-09-12 to 2025-11-13

### KR-0601 · Tiered base size with an explicit EV check before stepping up (February 2025)
- **Statement:** Noting that since sizing up he was ‘too easily’ trading 7k-14k ("我size up 到之後太易打7k-14k"), he stated a procedure: after an A setup, go back to a base of 1,800 and stay ready. Before each entry, ask whether the coming trade's EV is high or low, and only if high "change tier to 4k or 7k or 14k". He wants ‘more exponential bet sizing’, which requires knowing exactly how much he is buying at each entry rather than clicking casually.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM. One dated statement of the procedure (2025-02-11). It is consistent with "4 tier" language in July 2025 and with the 2024 idea of exponential sizing, but compliance is not documented.
- **Applies when:** large-size phases of 2025; **Does not apply / limits:** units are not stated (shares assumed). The tiers are approximate numbers, and how stepping between tiers worked in practice is not shown.
- **Evidence:** EV-R-20250212-024-a, EV-R-20250212-027-a, EV-S-20250724-005-a ("if you got heavy, like 4 tier then can cut to 1 tier or 2"), EV-R-20241101-031-a (200 shares when losing 0.04, 800 when winning 0.50-1.00, hypothetical), EV-R-20241212-034-a, EV-R-20250607-012-a · **Charts:** IMG-5b8c6896ea74
- **Counterexamples / exceptions:** none found that contradict the procedure itself. INFERRED, LOW: many stated or filled sizes are multiples of 600 (600, 1,800, 2,400, 4,800, 7,200, 9,600, 14,400; RXRX fills of 2×2,400), which suggests fixed size units, but no message defines them.
- **Support timing:** decision-time accounts 1, after the fact 5, posted live 0, on 5 dates · **Period:** 2024-10-31 to 2025-07-24

### KR-0602 · Liquidity, spread and slippage cap the size
- **Statement:** The maximum sensible size is set by the stock's liquidity, not by the setup alone. Thick books and slow, liquid stocks allow very large size for small moves. Wide spread or heavy slippage forces small size. After a first-minute loss of 1.2k on 2025-03-04 he stated the lesson that ‘after I start trading big, I must first watch liquidity; if I trade bigger than the liquidity provided, I very easily eat spread and slippage and lose a lot’ (translation). He added that this matters only once size reaches about 7k-10k shares.
- **Type:** mandatory condition (for large size)
- **Classification:** EXPLICIT · **Confidence:** HIGH. Stated on at least nine separate dates (2024-09-23 to 2025-09-29) and matched by observed behaviour: small size in GRPN, WRD, SMMT and EOSE; very large size in NU, ATYR and BYND.
- **Applies when:** choosing size, especially above a few thousand shares; **Does not apply / limits:** liquidity limits apply asymmetrically to shorts (KR-0606). His ‘maximum size the market offered’ figures are mostly hindsight estimates.
- **Evidence:** EV-R-20240924-005-a, EV-R-20240924-006-a (review question: what was the maximum size the market offered?), EV-R-20241114-040-a, EV-R-20241115-031-a, EV-R-20241115-035-a, EV-R-20250305-002-a, EV-R-20250305-004-a, EV-R-20250410-010-a, EV-R-20250603-017-a, EV-R-20250930-018-a, EV-R-20250530-017-a, EV-S-20250105-017-b · **Charts:** IMG-92a1e16ede9d, IMG-9b9118a3317f
- **Counterexamples / exceptions:** he broke this repeatedly; oversizing against liquidity is his most expensive recurring mistake (KR-0626).
- **Support timing:** decision-time accounts 1, after the fact 11, posted live 0, on 9 dates · **Period:** 2024-09-23 to 2025-09-29

### KR-0603 · Test size for unfamiliar, out-of-playbook or unconfirmed trades
- **Statement:** When a trade is outside his usual playbook, in an unfamiliar stock type, in an extreme float, or lacks tape confirmation, he takes a "test" or "very small" size. Examples: CLSK long with 600 shares because ‘I don't normally trade this type’; DRUG, where he would try 400-500 shares "for learning"; a very small WULF short ‘not my usual approach’; TSLA ‘very small size as a test’; PTIX with 600 shares because the float was about 400k; HIVE short only 5k because there was no tape confirmation; WWR "very small" because the tape was not very weak.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH. Stated across nine dates with matching reported sizes.
- **Applies when:** new playbook, unfamiliar sector or stock type, missing confirmation; **Does not apply / limits:** "small" is relative to his size at the time (hundreds of shares in 2024, thousands in 2025).
- **Evidence:** EV-R-20241016-035-a, EV-R-20241022-030-a, EV-R-20241030-023-a, EV-R-20241112-008-a, EV-R-20241112-013-a (‘test lot 400-600 shares’), EV-R-20250312-023-a, EV-R-20250312-025-a, EV-R-20250520-010-a, EV-R-20250228-010-a, EV-R-20251021-031-a, EV-R-20251021-046-a, EV-R-20250904-006-a · **Charts:** IMG-18ba7bbf956c, IMG-e10350374727
- **Counterexamples / exceptions:** TSLA as a test made 1.5k, and he notes he ‘could size up hugely’ but needs time to build confidence (EV-R-20250312-025-a). So size lags confidence, not only setup quality.
- **Support timing:** decision-time accounts 4, after the fact 8, posted live 0, on 9 dates · **Period:** 2024-10-15 to 2025-10-20

### KR-0604 · Risk per trade is worked out from size and stop distance, not from a fixed "R"
- **Statement:** When he works through per-trade risk, he multiplies size by the distance to the stop and judges whether the loss is acceptable. Examples: FUTU, where with a day-low stop at 92.99 ‘200 shares = risk 300 USD, 100 shares = risk 150 USD, totally acceptable’, so the better response to a high fill was to cut size, not to exit; AIIO, "long 9600 share 2.51 and risk 2.49, best case lose 200 USD" (slippage could make it 300-400); WOLF, "if win then may be ok 600 usd, if lose, then may be 35 usd". He corrected a student's memory of risking ‘$20 per trade / 2 cents’: his average loss is 0.03-0.04 per share.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM. Three worked examples on three dates, all posted after the session (the FUTU one the next morning). No fixed per-trade dollar or percentage risk is ever stated, and "R" is not used as a unit (only "RR 1:5" once, in hindsight, EV-R-20240913-010-a).
- **Applies when:** a fill is worse than planned, or a wider stop is needed; **Does not apply / limits:** per-trade dollar risk can be reconstructed for very few trades (a numeric stop and a share size are both on record for only 3 of 288 taken trades: TRD-20241111-CLSK-01, TRD-20250425-PONY-01 and TRD-20250926-AIIO-01).
- **Evidence:** EV-R-20241210-014-a, EV-R-20241210-016-a, EV-S-20250927-003-a, EV-R-20250401-046-a, EV-S-20250927-001-a (student recollection, corrected), EV-S-20250927-002-a
- **Counterexamples / exceptions:** none found. Searched for "R multiple", "1R/2R", "risk reward", "1:N".
- **Support timing:** decision-time accounts 0, after the fact 6, posted live 0, on 3 dates · **Period:** 2024-12-09 to 2025-09-26

### KR-0605 · When sizing up, the downside should grow more slowly than the upside
- **Statement:** He wants about 80% of results to come from skill. When he sizes up, P&L volatility should not grow equally: ‘win 50 lose 10 → size up → win 200 (4x), lose 20 (2x)’. He links this to exponential sizing: small size when a trade is losing, larger when it is winning. Separately he says any single loss must stay within a percentage of the account. The ‘it's only a rounding error later’ view does not excuse a huge loss.
- **Type:** preference (risk philosophy)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM. Stated on three dates; the mechanism (cut slow trades, add on confirmation) is supported by KR-0613 and KR-0614, but the asymmetry itself cannot be measured.
- **Applies when:** periods of increasing size; **Does not apply / limits:** first-minute oversize losses (KR-0626) are the documented exceptions.
- **Evidence:** EV-R-20241212-038-a, EV-R-20241212-041-a, EV-R-20241101-031-a, EV-R-20251113-014-a
- **Counterexamples / exceptions:** EV-R-20250220-008-a (1.8k first-minute loss from size), EV-R-20250305-003-a (1.2k first minute).
- **Support timing:** decision-time accounts 0, after the fact 4, posted live 0, on 3 dates · **Period:** 2024-10-31 to 2025-11-12

### KR-0606 · Short-side size is limited by execution constraints; longs are preferred for size
- **Statement:** He sizes shorts smaller than equivalent longs. For example, on PDD (2024-09-12) he would long 1,000-1,500 shares but short only about 500. From August 2025, after a broker "ban issue", he says shorting under SSR became "almost impossible to get enough share", so "long no limit, that make the EV much higher for me". He grades a DVLT long "A+" partly because SSR would not limit the size.
- **Type:** context-dependent
- **Classification:** CONTEXT_DEPENDENT · **Confidence:** MEDIUM. Explicit on several dates, but tied to the broker and short-locate conditions of each period.
- **Applies when:** short-sale restriction (SSR), hard-to-borrow names, broker limits; **Does not apply / limits:** in 2024 to early 2025 he also took large shorts (14,000 QUBT, 2×20k BMBL, 30k ABSI).
- **Evidence:** EV-R-20240913-015-a, EV-R-20250830-009-a, EV-R-20250830-010-a, EV-R-20251030-015-a, EV-R-20250916-011-a, EV-R-20250903-009-a · **Charts:** IMG-a1ecd71f80c4
- **Counterexamples / exceptions:** EV-R-20250728-013-a (ABSI short 30k, long 20k, July 2025).
- **Support timing:** decision-time accounts 0, after the fact 6, posted live 0, on 5 dates · **Period:** 2024-09-12 to 2025-10-29

### B. Stop placement and adjustment

### KR-0607 · Tight stops are the default
- **Statement:** ‘I will use tight stop for everything’ (2025-09-24; translation). The usual risk is a few cents: "with tight stop as usual … just a few cent" (2024-11-08). His stated average loss is about 0.03-0.04 per share, with 0.02 as the best case. In thick-spread stocks he accepts that he ‘directly risks 0.02’ wherever he enters. He links this to the result distribution "Breakeven, small lose, small win, or big win" (KR-0618).
- **Type:** practice (default)
- **Classification:** EXPLICIT · **Confidence:** HIGH. Direct statements on at least four dates; trade accounts with 0.01-0.02 stops on further dates (KSS, AIIO, PONY, M, NU).
- **Applies when:** intraday breakout, breakdown and level trades; **Does not apply / limits:** strong-news, capitulation and daily setups use the day low (KR-0609). Fast or wide stocks realise far larger losses than the planned stop (KR-0619).
- **Evidence:** EV-R-20241111-028-a, EV-S-20250925-006-a, EV-S-20250927-002-a, EV-R-20241101-028-a, EV-R-20241127-004-a, EV-R-20250917-028-a, EV-R-20241030-025-a · **Charts:** IMG-0f41fb91c29d
- **Counterexamples / exceptions:** a wide stop is rejected rather than accepted: ‘unless you put stop 28, which is not my style’ (EV-R-20251016-017-a).
- **Support timing:** decision-time accounts 1, after the fact 6, posted live 0, on 7 dates · **Period:** 2024-10-29 to 2025-09-26

### KR-0608 · The initial stop sits at the trigger structure: the breakout bar, or one cent past the level
- **Statement:** For breakout longs he uses "the 1min breakout bar low as stop" (several examples on 2024-11-08). For capitulation breakdown shorts he uses "1 min bar low break as entry and 1 min bar high for stop". For level trades the stop is one cent beyond the level: short 14.58/14.59 under the 14.60 premarket high with a stop at 14.61; short M at 16.00 with a 16.01 stop; short near 15.00 with risk at 15.01; buy 129.71 with a stop at 129.69; buy 13 with a stop at 12.98 under the 2-minute bar low; long 2.51 with risk at 2.49. A large run-up in the entry bar "allow[s] me to use 1min bar low as stop" (OKLO).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH. Stated on several dates; 14 items over 12 dates, with stop prices given in his own trade accounts.
- **Applies when:** intraday trigger-based entries; **Does not apply / limits:** numeric stops appear in only 20 of 288 taken trades, so frequency cannot be quantified. The stop distance also drives selection: ‘the 2min bar low just 0.01-0.02 below the entry price’ was a reason to take NIO (EV-R-20250605-007-a).
- **Evidence:** EV-R-20241111-012-a, EV-R-20241111-028-a, EV-R-20241114-036-a, EV-R-20241114-040-a, EV-R-20241119-015-a, EV-R-20241115-015-a, EV-R-20241212-013-a, EV-R-20250213-013-a, EV-R-20250508-024-a, EV-R-20250524-005-a, EV-S-20250927-003-a, EV-R-20250917-012-a, EV-R-20250605-007-a, EV-R-20250426-009-a · **Charts:** IMG-acdf674f0b2a, IMG-692e230b886f, IMG-35d131137d13
- **Counterexamples / exceptions:** PONY short with the stop at the lower high 8.66, a structure stop rather than one cent past the level (EV-R-20250426-009-a); QUBT short "stop day high because the risk only 0.0x" (EV-R-20241119-042-a).
- **Support timing:** decision-time accounts 5, after the fact 9, posted live 0, on 12 dates · **Period:** 2024-11-08 to 2025-09-26

### KR-0609 · Day-low (or day-high) stop for strong-news, capitulation and daily or swing setups
- **Statement:** For setups whose thesis is the day's extreme, the stop is the day low (for longs). Examples: FUTU on strong news, where ‘the hold should use the day low … don't stop all using min bar low’ (posted the next morning); LICY pullback long at 0.94 "stop day low"; EDU capitulation, where the second half was left on the day-low stop; HIMS flush long; SMMT, with "stop loss = day low"; and his swing approach, ‘find the setup on the daily chart, enter intraday, risk the day low’. For daily over-extended turns he would short the prior daily bar low break and risk the prior bar high.
- **Type:** context-dependent
- **Classification:** CONTEXT_DEPENDENT · **Confidence:** HIGH. Stated on at least nine dates with trades; the FUTU statement was posted the next morning (2024-12-10).
- **Applies when:** strong news catalysts, capitulation turns, daily-chart setups, swing attempts; **Does not apply / limits:** the wider stop is paired with smaller size (FUTU: cut to 100-200 shares, KR-0604). HUMA (2025-10-07) gave ‘only half for the day low stop’.
- **Evidence:** EV-R-20241210-022-a, EV-R-20250116-037-a, EV-R-20250122-013-a, EV-R-20250221-012-a, EV-R-20250116-051-a, EV-R-20250603-016-a, EV-R-20250920-007-a, EV-R-20250920-012-a, EV-R-20251031-006-a, EV-R-20251008-036-a, EV-R-20241119-042-a · **Charts:** IMG-548ce50fb920, IMG-044733188d64
- **Counterexamples / exceptions:** chasing a short far from the high, where only a distant stop would survive, is rejected (EV-R-20251016-017-a).
- **Support timing:** decision-time accounts 5, after the fact 6, posted live 0, on 9 dates · **Period:** 2024-11-18 to 2025-10-30

### KR-0610 · Tape-based stops: exit when the key bid breaks or momentum disappears
- **Statement:** Some stops are defined by the order book rather than by price bars. Examples: a long off the 1.50 breakout is stopped ‘when [the] bid drop 1.50’, meaning the 1.50 bid breaking, not merely a 1.50 bid showing (he corrected the student's reading); ‘if it is losing and the 30 bid is broken ('穿', pierced), cut immediately’; NIO was finally exited "when 5.70 big bid drop". Where he trusts a breakdown, ‘would be first to exit if it failed to push lower’.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM. Four Oliver statements on four dates in 2025, two of them answers in the student room (one posted live); the tape itself is not visible in most cases.
- **Applies when:** level trades where a large bid or ask defines the level; **Does not apply / limits:** he says he cannot read the tape in some fast stocks and then relies on the bar stop (EV-R-20250408-012-a).
- **Evidence:** EV-S-20250927-015-a, EV-S-20250821-001-a, EV-R-20250911-003-a, EV-R-20250501-051-a, EV-S-20250612-003-a · **Charts:** IMG-166514c4bd65
- **Counterexamples / exceptions:** none found. Searched ‘bid drop|bid break|穿’ in Oliver's text.
- **Support timing:** decision-time accounts 2, after the fact 3, posted live 1, on 5 dates · **Period:** 2025-04-30 to 2025-09-27

### KR-0611 · Stop adjustment: trail with the 2-minute (sometimes 1-minute) bar to ‘sit the trend’; break-even is rare
- **Statement:** After a breakout with rising volume, "just stop at 2min bar low, can sit whole trend". Shorts are trailed with the 2-minute bar high (CPRI, APLD, MQ). When the bar stop has fallen far behind after a fast move, he banks profit instead of waiting for it (MQ, NIO blow-off). In May 2025 he said "for the long side, i like to use 1 min bar". In his own trades, moving the stop to break-even is documented once (CLSK 2024-11-11: 200 shares ‘left at breakeven’). A "50% breakeven, 50% stop by 2min bar high" plan is attributed to another trader, not to himself.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH. Statements and trade accounts on 12 dates; the timeframe choice is unresolved (CON-041).
- **Applies when:** a trade has started working; **Does not apply / limits:** full management detail is in [Trade_Management.md](Trade_Management.md). Note: the RXRX message says "min bar low" without "2", although its extraction summary says 2-minute.
- **Evidence:** EV-R-20241017-019-a, EV-R-20241018-012-a, EV-R-20250408-009-b, EV-R-20250408-012-a, EV-R-20250607-010-a, EV-R-20250911-003-a, EV-R-20241115-009-a, EV-R-20250416-016-a, EV-R-20250522-042-a, EV-R-20241112-011-a, EV-R-20240906-002-c, EV-R-20250605-012-a, EV-R-20241106-008-a · **Charts:** IMG-f1552cd160b9, IMG-8b05530a69cd, IMG-166514c4bd65
- **Counterexamples / exceptions:** he often exits the whole position before the bar stop is hit and calls it a mistake (EV-R-20250715-008-a; CON-044).
- **Support timing:** decision-time accounts 6, after the fact 7, posted live 0, on 12 dates · **Period:** 2024-09-05 to 2025-09-10

### KR-0612 · If the entry location makes the proper stop too far, skip, reduce size or take a quick profit
- **Statement:** Entry location decides whether the trade is affordable. On UPS (2025-01-30) the fill was poor and "if i risk the proper stop at high 118, that risk me more than $1", so he took profit very fast. In an FXI panic he picks "the one I can protect myself if thing go wrong": chasing BABA or PDD means "you never can cut at 0.02 or 0.04". He rejects a FIG 55 breakdown short because "fig can spike into 55.50 in 1 second". When chasing CRML after a $2 drop, ‘if the stop is very close, you basically lose’ (translation), and a stop at 28 "is not my style". The alternative he names is to cut size so that the loss to the proper stop is acceptable (FUTU).
- **Type:** disqualifier (for full size)
- **Classification:** EXPLICIT · **Confidence:** HIGH. Stated on six dates; behaviour is consistent (UPS quick profit, BYND smaller size after chasing).
- **Applies when:** bad fills, chases, wide-spread or fast stocks; **Does not apply / limits:** FUTU shows that a high fill can still be positive EV with smaller size.
- **Evidence:** EV-R-20250131-015-a, EV-R-20250131-021-a, EV-R-20250405-019-a, EV-R-20250405-022-a, EV-R-20250905-011-a, EV-R-20251016-017-a, EV-R-20241210-014-a, EV-R-20250930-016-a · **Charts:** IMG-c6eda1960a33, IMG-e305b7a1a0bc
- **Counterexamples / exceptions:** he still chased VSAT (2025-02-11), BITF (2025-10-15) and BYND (2025-09-29), all self-declared mistakes (KR-0629).
- **Support timing:** decision-time accounts 2, after the fact 6, posted live 0, on 6 dates · **Period:** 2024-12-09 to 2025-10-15

### KR-0613 · Time stop: if it does not work right away, cut or reduce
- **Statement:** For setups that "should go right away", lack of momentum is itself the exit signal. ROKU: "for every breakdown, if no momentum I just cut it so fast". The pullback long: ‘if after buying there is a slow bounce or none, stop out, because this setup should bounce immediately’ (paraphrase). Multi-day breakouts: "if no momentum, then cut it". The general lesson after IBRX (2024-12-11): with full or bigger-than-normal size, "if something slow and didn't go right away in you favour, then need to consider cuting size", because EV is highest at the moment of entry and "the EV go down a lot" while the stock sits. Observed: RUN short of 10k "didn't go immediately, i cut down to 3.6k".
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH. Stated on five dates, with one documented application (RUN) and a student-room restatement in tier terms.
- **Applies when:** momentum setups (breakouts, breakdowns, pullback longs, capitulation turns); **Does not apply / limits:** slow, liquid trend trades held on a bar stop (KR-0611).
- **Evidence:** EV-R-20241101-021-a, EV-R-20241101-024-a, EV-R-20241212-032-a, EV-R-20241212-034-a, EV-R-20250117-030-a, EV-R-20250507-039-a, EV-R-20250507-043-a, EV-R-20250301-030-a, EV-S-20250724-005-a · **Charts:** IMG-0487b134dff2
- **Counterexamples / exceptions:** NAK (2025-07-17), where he ‘sat hoping for a rebound’ after a failed long (EV-R-20250718-024-a), is the self-declared breach.
- **Support timing:** decision-time accounts 0, after the fact 9, posted live 0, on 6 dates · **Period:** 2024-10-31 to 2025-07-24

### C. Scaling in and out

### KR-0614 · Add to winners on a fresh trigger in the trade's favour
- **Statement:** His documented adds are made after the trade has moved his way, at a new trigger. Examples: CPRI, "hold and added when breakdown the higher low 20.53 area"; M, "final add breakdown 15.90"; FUBO, "long near the pullback low, and break $5 add more"; WOLF, an "ok size" long on the 0.63 break, then "this break 0.66 i go huge"; NFE, "opening range breakdown 1.68, and 1.60 bouncy ball add"; ATYR, a huge long at the 1.00 hold and "add into the 1.1 break"; AIIO, "then 2.50 add more into this"; GPUS, a first leg of only 20k and then 50k on the second pullback to a big ask; QSI, a planned full-size add on a break of about 4.27 that did not trigger. The RXRX execution table shows two 2,400-share buys ten seconds apart at 5.109 and 5.105.
- **Type:** practice
- **Classification:** OBSERVED · **Confidence:** HIGH. Eleven dates of trade accounts by Oliver plus one execution screenshot. EXPLICIT wording of the adds is in the cited messages, but no general ‘only add to winners’ rule is stated.
- **Applies when:** a level or bar break in the trade's direction after entry; **Does not apply / limits:** add sizes are rarely numeric. TSLA (2025-03-11) shows that adds also happen at test size.
- **Evidence:** EV-R-20241115-006-a, EV-R-20241212-016-a, EV-R-20250109-022-a, EV-R-20250625-008-a, EV-R-20250625-013-a, EV-R-20250909-003-a, EV-R-20250916-008-a, EV-R-20250928-012-a, EV-R-20251010-040-a, EV-R-20250107-041-a, EV-R-20250607-012-a, EV-R-20250312-023-a · **Charts:** IMG-5b8c6896ea74, IMG-d7f34d2ed606, IMG-920d6b667123
- **Counterexamples / exceptions:** see KR-0615 (entries added against the move).
- **Support timing:** decision-time accounts 8, after the fact 4, posted live 0, on 11 dates · **Period:** 2024-11-14 to 2025-10-09

### KR-0615 · No general averaging-down rule; adding against the move appears as planned small scale-ins or as admitted mistakes
- **Statement:** No statement permitting or forbidding averaging down was found. Two kinds of adding against the move are documented. (1) Scale-ins into support. ASML (about 739) was small and pre-planned: ‘my method: catch 20 here, catch again if it falls to 72x, maybe stop at 71x’ (translation). CAN (2025-07-15) was heavy, "around 60-70k" (EV-R-20250716-018-a), with no numeric stop stated: ‘buy buy buy, not right, cut cut cut, finally when it looked right add back again’ (translation). In the QSI spike short he shorted 4.60 and 4.55. (2) Repeated entries against a strengthening move, which he later calls errors. ACHR (2025-02-28): "i keep shorting it, go higher mean higher EV for me", then "i know im fucking wrong", about -1k. PLRX (2025-02-10) kept shorting resistance and gave back most of the profit. In November 2024 he guessed that capitulation trades had cost about 5k that month. NAK (2025-07-17) is a single failed long that he held, not a repeated entry: bought at 1.45 and sat hoping.
- **Type:** discretionary judgement (no rule)
- **Classification:** INFERRED · **Confidence:** MEDIUM. Built from eight documented cases on seven dates; the absence of a stated rule is a search result, not a statement.
- **Applies when:** capitulation and over-extension trades, where he scales into a spike or flush; **Does not apply / limits:** in group (1) only ASML has small size and a stated stop; CAN was heavy size, reduced on tape and price action.
- **Evidence:** EV-R-20241016-020-a, EV-R-20250716-024-a, EV-R-20250301-012-a, EV-R-20250301-016-a, EV-R-20250211-011-a, EV-R-20241113-036-a, EV-R-20250718-024-a, EV-R-20250107-044-a · **Charts:** IMG-5bdbf1550d80, IMG-c3c464d42de7
- **Counterexamples / exceptions:** searched Oliver's text for "average", "溝", "add more", "加注", "加倉" and ‘add again’; every hit was an add in the trade's favour.
- **Support timing:** decision-time accounts 3, after the fact 5, posted live 0, on 7 dates · **Period:** 2024-10-15 to 2025-07-17

### KR-0616 · Split exits: part on momentum loss or a first target, the remainder on the bar or day-low stop
- **Statement:** ‘I will use tight stop for everything, and exit in parts, as I said in class: one part I exit when there is no momentum or it slows (my own judgement), the other part I exit with the bar low (for a long)’ (2025-09-24, translation). Documented cases: SNOW, long 800, cut 400 at 115.09 and held 400 to the 2-minute bar low; CLSK, 400 out near 16.8x and 200 at break-even; OKLO, half at 18.70; EDU, half at 46.20 and half on the day-low stop; QUBT, most at 5.85 and a small part stopped at 6.00; XYZ, "keep reducing size and hold 1/3 2min bar low stop"; HUMA, half cut at 1.64; BULL, profit at the 20 EMA and the rest out on the prior-bar-low break; ANNX, scaled out with the last piece on a 2-minute bar break. RXRX fill table: sells of 1,200, 1,200, 600 and 1,800 within about 70 seconds.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH. One explicit statement of the rule, plus OBSERVED cases on 11 dates including one execution screenshot.
- **Applies when:** trades that have started working; **Does not apply / limits:** split ratios vary (half, three-quarters, two-thirds). Exit targets are covered in [Exit_Logic.md](Exit_Logic.md).
- **Evidence:** EV-S-20250925-006-a, EV-R-20240926-014-a, EV-R-20241112-011-a, EV-R-20241119-018-a, EV-R-20250122-010-a, EV-R-20250122-013-a, EV-R-20241212-021-a, EV-R-20250504-030-a, EV-R-20251008-032-a, EV-R-20251008-040-a, EV-R-20250607-012-a, EV-R-20250711-015-a, EV-R-20251009-009-a · **Charts:** IMG-5b8c6896ea74, IMG-b3d3ac69437f
- **Counterexamples / exceptions:** full early exits that he labels mistakes (HUMA, RGTI, HIMS, PSKY; CON-044).
- **Support timing:** decision-time accounts 9, after the fact 4, posted live 0, on 11 dates · **Period:** 2024-09-25 to 2025-10-08

### D. Loss containment

### KR-0617 · Daily loss cap graded in the premarket watchlist (‘max stop: A/B/C’)
- **Statement:** From late April 2025 his watchlist carries a RISK row, `max stop: C`. The text of his own screenshot reads: "i add this column for adjusting my risk tolerance / C mean today may be if lose 300 then give up / A may be lose 700-800 then give up … i don't want to lose too much on boring days". His argument: five boring days a month capped at 200 cost 1,000, against 4,000 uncapped at 800, and "the lost will compound". On boring days max stop C cuts the day's maximum loss to "200-400". If many tier-A stocks are in play, max stop = A, which is "rare" and means "today have to go big" (tier A = "A+++ stock in play"). In November 2025 he says "now i just set my max day trading loss about 200 usd".
- **Type:** mandatory condition (self-imposed daily limit)
- **Classification:** EXPLICIT · **Confidence:** HIGH. Explained on three dates (2025-04-29, 2025-04-30, 2025-05-21) and a fourth figure on 2025-11-24. Watchlist screenshots with a `max stop` row are OBSERVED on 2025-05-21 (A), 2025-08-04 (C) and 2025-09-30 (B). I viewed IMG-b07c81557104 myself.
- **Applies when:** each session, set before the open; **Does not apply / limits:** B is never defined. Whether he stopped because the cap was hit is not documented for any day (CON-042). The nearest case is 2025-06-13: down 300 at 10:30 with nothing left to trade, he left (EV-R-20250614-004-a); the reason he gives is the lack of opportunity. The cap limits the day, not a single trade.
- **Evidence:** EV-R-20250429-019-a, EV-R-20250501-003-a, EV-R-20250501-006-a, EV-R-20250522-004-a, EV-R-20250522-005-a, EV-R-20250805-001-a, EV-S-20250930-013-a, EV-R-20251125-008-a, EV-R-20250614-008-a · **Charts:** IMG-b07c81557104, IMG-79dcf1a0a44b, IMG-04cf95c0ef53
- **Counterexamples / exceptions:** documented single-day or single-trade losses above the C level after April 2025: ENPH about 1k (2025-05-22), a 1,000 loss (June 2025), 1.4k "goose play" (2025-06-25), GPUS about 1k in one second (2025-10-09). See CON-042.
- **Support timing:** decision-time accounts 2, after the fact 7, posted live 1, on 7 dates · **Period:** 2025-04-29 to 2025-11-24

### KR-0618 · Cut losers fast so the result distribution is ‘breakeven, small loss, small win or big win’
- **Statement:** Fast cutting of failed trades produces what he calls the "magic formula": "Breakeven, small lose, small win, or big win". His illustrative sequence (which he says is random, not actual results) is "Lose 0.03, win 0.20, lose 0.03, lose 0.05, win 0.70 …". On a day without his setups ‘the worst case is breakeven, small win or small loss … there will never be a big loss’ (translation, 2024-09-13). ‘Easy money doesn't have to be a lot, but at least don't lose much’ (2025-07-08, translation). In the moment: ‘if it is losing and the 30 bid is broken, cut immediately’; on ACHR, "give up and move on to other stock"; on ENPH, he closed the wrong-ticker position within two seconds. He says his win rate is "only 3x%", so holding winners matters more than winning.
- **Type:** practice (core loss-containment logic)
- **Classification:** EXPLICIT · **Confidence:** HIGH. Stated on at least five dates; consistent with KR-0613. The distribution itself cannot be verified (no per-trade results).
- **Applies when:** all intraday trades; **Does not apply / limits:** gap and flush losses in fast stocks (KR-0619) break the ‘small loss’ assumption.
- **Evidence:** EV-R-20241101-024-a, EV-R-20241101-028-a, EV-R-20240916-003-a, EV-R-20250709-012-a, EV-S-20250821-001-a, EV-R-20250301-016-a, EV-R-20250523-006-a, EV-R-20250507-045-a · **Charts:** IMG-5bdbf1550d80
- **Counterexamples / exceptions:** NAK (EV-R-20250718-024-a), where he sat hoping; ACHR, where he kept shorting before giving up (EV-R-20250301-012-a).
- **Support timing:** decision-time accounts 0, after the fact 8, posted live 1, on 7 dates · **Period:** 2024-09-13 to 2025-08-21

### KR-0619 · Realised loss can far exceed the planned stop in fast, wide or laggy conditions
- **Statement:** He repeatedly notes that the stop distance he planned is not the loss he took. AVGO: ‘an intended 0.10 stop became a 0.40 loss’ because of lag (2025-01-27). IBRX: a 10k short at 3.20 spiked to 3.29 ‘in one second’, losing 800. QUBT: ‘a sudden spike to 2.54 hit all my order’, 14,000 shares. GPUS: ‘about 40k shares’, about 1k lost ‘in one second’ with no bid to exit into. AIIO: a "best case" 200 USD loss ‘could be 300-400’ with slippage. ENPH: ‘20k size there could have caused a major loss’. The lesson he draws is to size by the stock's spread and slippage (KR-0602) and avoid such stocks when lagging (KR-0623).
- **Type:** context-dependent (risk qualifier)
- **Classification:** EXPLICIT · **Confidence:** HIGH. Seven dates of his own loss accounts.
- **Applies when:** opening minutes, wide-spread or high-priced stocks, sub-$1 low floats, platform lag; **Does not apply / limits:** liquid, slow stocks such as NU and RXRX (EV-R-20250607-014-a).
- **Evidence:** EV-R-20250128-036-a, EV-R-20241212-027-a, EV-R-20241120-015-a, EV-R-20241120-020-a, EV-R-20251010-020-a, EV-R-20251010-025-a, EV-S-20250927-003-a, EV-R-20250403-009-a, EV-R-20250523-004-a · **Charts:** IMG-cd513677b987, IMG-ac22d82482e3
- **Counterexamples / exceptions:** none. Searched loss accounts with ‘slippage|spike|one second|lag’.
- **Support timing:** decision-time accounts 1, after the fact 8, posted live 0, on 7 dates · **Period:** 2024-11-19 to 2025-10-09

### E. Reducing exposure

### KR-0620 · Size down and "play safe" on low-opportunity or boring days
- **Statement:** When premarket or intraday offers little, he reduces size and accepts a flat day. Examples: "size down and wait" (2024-11-19); a "defense day" with ‘all test lot 400-600 shares’ (2024-11-11); "pre market nothing interesting to me, play safe day" (2025-02-18); "if boring day, nothing interest me, then risk adjust max stop C" (2025-04-30); ‘when there is no opportunity, just trade smaller; losing 200-300 on bad days does little harm’ (2025-06-13, translation); ‘on days without much opportunity, breaking even or winning a little is already good’ (2025-07-08, translation); "monday without news, without good daily, not a day to be aggressive … protect protect protect" (2025-10-27). On US election day: "be safe today again" (2024-11-05).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH. Direct statements on nine separate dates; reported sizes on 2024-10-21 and 2024-11-11 are consistent (500 shares; 400-600 test lots).
- **Applies when:** few in-play names, no news, no good daily charts, event risk; **Does not apply / limits:** he criticises himself for still overtrading on such days (KR-0627).
- **Evidence:** EV-R-20241105-008-a, EV-R-20241112-013-a, EV-R-20241120-010-a, EV-R-20250219-001-a, EV-R-20250501-006-a, EV-R-20250614-008-a, EV-R-20250709-013-a, EV-R-20251028-001-a, EV-R-20241022-002-a
- **Counterexamples / exceptions:** on 2025-06-16, with ‘no big opportunities’, he still traded 50k-80k in names under $1 and made a larger scalp day (EV-R-20250617-010-a, EV-R-20250617-014-a). "Small" there means fewer setups, not small size.
- **Support timing:** decision-time accounts 1, after the fact 8, posted live 0, on 9 dates · **Period:** 2024-10-21 to 2025-10-27

### KR-0621 · Size down later in the session
- **Statement:** "At that moment already 10:40 US time, normally I size down a lot" (2025-02-18, on a SOUN breakout he says deserved about 14k). He ‘normally limits’ his trading to about 10:30 ET (2025-07-11), and on 2025-06-04 he did a ‘last scan’ at about 10:30 before stopping.
- **Type:** preference
- **Classification:** EXPLICIT · **Confidence:** MEDIUM. One direct statement of the size rule plus two statements of the 10:30 limit. Later-session trades and an experiment with trading to 1:30 (CON-040) limit its scope.
- **Applies when:** after the first hour; **Does not apply / limits:** some of his named A+ breakouts form after 10:30 (EV-R-20250520-016-a, EV-R-20250227-002-a), and he regrets missing them.
- **Evidence:** EV-R-20250219-015-a, EV-R-20250714-012-a, EV-R-20250605-005-a
- **Counterexamples / exceptions:** EV-R-20250714-008-a (afternoon chop scalping "almost another 4k", 2025-07-11).
- **Support timing:** decision-time accounts 1, after the fact 2, posted live 0, on 3 dates · **Period:** 2025-02-18 to 2025-07-11

### KR-0622 · After a large early loss: small-size scalps of easy chop, aiming for break-even
- **Statement:** After losing heavily at the open he deliberately switches to small size and easy trades. BBY (2025-03-04): "because I lost so much on the open, i just want to scalp some easy chop with small size", which added up to "9xx usd". On 2025-02-21, after a lag freeze cost 1.2k at the open, "my goal is just come back to breakeven", and he graded his patience A. GPUS (2025-10-09): after a 1k flush loss he re-entered with only 20k ‘because still shaken’, then added to 50k when the setup repeated.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM. Three dated cases; the same behaviour is criticised when it carries into an A+ day (CON-043).
- **Applies when:** the day starts with a large loss; **Does not apply / limits:** this is not a rule to stop trading. He also says earlier capitulation losses made him close the real turn too early (EV-R-20241113-005-a).
- **Evidence:** EV-R-20250305-025-a, EV-R-20250222-006-a, EV-R-20250222-021-a, EV-R-20251010-040-a, EV-R-20250724-040-a, EV-R-20241113-005-a · **Charts:** IMG-d7f34d2ed606
- **Counterexamples / exceptions:** IXHL (2025-07-23), where he "size[d] down a lot" because of the previous day and says usual size "can be 20k day" (EV-R-20250724-040-a).
- **Support timing:** decision-time accounts 1, after the fact 5, posted live 0, on 5 dates · **Period:** 2024-11-12 to 2025-10-09

### KR-0623 · Platform lag or broker limits mean no large size and no wide-spread stocks
- **Statement:** ‘When the internet is lag, i can't play large spread and large slippage stock … i can't control the loss’ (2025-01-27). On 2025-05-16, "my TD very lag, so that today i can't play big", and overtrading on a "boring day and lag day is stupid". After a total DAS freeze (2025-02-21) his lesson is to check for software updates as soon as frequent lag appears.
- **Type:** disqualifier (for large size)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM. Stated on three dates, each after a loss.
- **Applies when:** execution quality is degraded; **Does not apply / limits:** broker short restrictions are covered in KR-0606.
- **Evidence:** EV-R-20250128-036-a, EV-R-20250222-002-a, EV-R-20250517-005-a, EV-R-20250128-002-a · **Charts:** IMG-ac22d82482e3
- **Counterexamples / exceptions:** none found. Searched "lag" in Oliver's text.
- **Support timing:** decision-time accounts 1, after the fact 3, posted live 0, on 3 dates · **Period:** 2025-01-27 to 2025-05-16

### KR-0624 · Aggressiveness depends on confirmation: volume x2, tape, price and volume on the same bar
- **Statement:** ‘Now i trade capitulation, always look for the 2x vol as a signal … if the vol never spike x2 or more, i don't want to be aggressive’ (2025-07-14). Volume and price expansion should normally appear on the same bar, ‘but it is a probability matter: best if present; if not, adjust sizing to the situation’ (2025-10-14, translation, posted premarket). A volume capitulation ‘allows larger size than an ordinary turn’ (2025-09-02). Without tape confirmation: HIVE short "only 5k"; CORZ ‘did not like the tape … played everything small’.
- **Type:** optional confirmation (sizing modifier)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM. Five dates; closely tied to setup definitions documented elsewhere.
- **Applies when:** capitulation and breakout entries; **Does not apply / limits:** thresholds (x2) are his capitulation criterion and may not transfer to other setups.
- **Evidence:** EV-R-20250715-017-a, EV-S-20251014-013-a, EV-R-20250903-008-a, EV-R-20251021-031-a, EV-R-20251021-046-a, EV-R-20250307-011-a
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 1, after the fact 5, posted live 0, on 5 dates · **Period:** 2025-03-06 to 2025-10-20

### KR-0625 · Conditions for stopping for the day
- **Statement:** The stated reasons for stopping are: (1) the day's max-stop loss ("if lose 300 then give up", KR-0617); (2) a drawdown from the day's peak, as on 2025-11-12 when overtrading after a fast 1.5k cut the day to 500 and, after three losing days, he ‘control[led] my drawdown 1.5k->500 then i turn off my computer early’; (3) fatigue: ‘if he could avoid trading on very tired days he would save a lot of money’ (quoting another trader, 2025-05-20), because self-control depends on mental energy (personal context paraphrased); (4) no opportunity by about 10:30: on day 3 of a losing streak, ‘by 10:30 there was no opportunity, lost 300 and left’ (translation). After the two UPS trades he ‘stopped trading for the day’ (2025-01-30). He also judges trading until 2-3 a.m. HKT ‘not worth it’ for sleep reasons.
- **Type:** practice (stop conditions)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM. Each trigger is stated on one to three dates, all in reviews. He equally criticises stopping too early on good days (CON-040).
- **Applies when:** intraday, after losses or late in the morning; **Does not apply / limits:** see [Psychology.md](Psychology.md) for fatigue and mindset.
- **Evidence:** EV-R-20251113-002-d, EV-R-20250614-004-a, EV-R-20250521-008-a, EV-R-20250521-010-a, EV-R-20241108-019-a, EV-R-20250429-019-a, EV-R-20251023-002-a, EV-R-20250131-028-a · **Charts:** IMG-b07c81557104
- **Counterexamples / exceptions:** day 1 of the June 2025 streak, when he was -400 at 10:30, ‘kept trading to 11:30 and lost 1000’ (EV-R-20250614-004-a). Self-criticism for stopping with 1.1k on a 3-5k day (EV-R-20241116-001-a) and for stopping too early on 2025-01-30 (EV-R-20250131-038-a).
- **Support timing:** decision-time accounts 0, after the fact 8, posted live 0, on 7 dates · **Period:** 2024-11-07 to 2025-11-12

### F. Recurring risk mistakes

### KR-0626 · Recurring mistake: size too large for the stock's liquidity, giving first-minute losses
- **Statement:** A recurring error he names is taking more size than the stock's liquidity supports, at the open in three of the six cases below (BMBL, 2025-03-04, IBRX). BMBL (2025-02-19): "I lost big in BMBL, slippage … only because i take too much size; first min lost 1.8k", and "I short 2 time 20k, both result lose 1k and 1.8k". 2025-03-04: ‘this is also a previous problem … first minute lost 1.2k because of this mistake’ (translation). QSG (2025-04-02): "i got 5.36 huge size and stop out", and "i under estimate the spread even for $5 dollar stock". ENPH (2025-05-22) was first a wrong-ticker error: he meant to short 20k WOLF but sent it to ENPH, a high-priced, wide-spread stock, and lost about 1k by his account. IBRX (2024-12-11): 10k at the open, 800 lost in one second. GPUS (2025-10-09): about 40k shares, 1k in one second. Stated remedies: check liquidity before sizing up (KR-0602); "think more about what I really want to see in order to get huge size"; with oversize, cut if it does not work immediately (KR-0613).
- **Type:** disqualifier (stated lesson)
- **Classification:** EXPLICIT · **Confidence:** HIGH. Self-reported on six dates; the BMBL, 4-Mar and QSG reviews each name size as the cause.
- **Applies when:** opening minutes, high-priced or wide-spread stocks, sub-$1 flushes; **Does not apply / limits:** amounts are his statements and were not verified.
- **Evidence:** EV-R-20250220-008-a, EV-R-20250220-012-a, EV-R-20250220-017-a, EV-R-20250305-002-a, EV-R-20250305-003-a, EV-R-20250403-008-a, EV-R-20250403-009-a, EV-R-20250523-003-a, EV-R-20250523-004-a, EV-R-20241212-027-a, EV-R-20241212-032-a, EV-R-20251010-020-a, EV-R-20251010-025-a · **Charts:** IMG-62ad5d28e7e7, IMG-cd513677b987
- **Counterexamples / exceptions:** large size in deep-liquidity names worked: NU, 7,000 shares taking 0.10 (EV-R-20241115-031-a); ATYR, huge size (EV-R-20250916-011-a).
- **Support timing:** decision-time accounts 0, after the fact 13, posted live 0, on 6 dates · **Period:** 2024-12-11 to 2025-10-09

### KR-0627 · Recurring mistake: overtrading, especially on boring or laggy days
- **Statement:** He names overtrading as a problem on at least five dates. 2024-10-08/09: "many loss from bouncy ball short chinese name … outside my playbook … I clearly over trading". 2025-04-02: "Classic over trading day". 2025-05-16: "over trading in boring day and lag day is stupid". 2025-05-20: traded "out of control" when tired. 2025-11-12: "many over trading and mistake" after a fast 1.5k. He also says watching the tape without a chart setup "just make me easily over trading". His journal screenshots show his losing day of the three cards had the most trades (43 trades, -$359, against 18 and 32 trades on winning days). Remedies he states: make fixing overtrading and stock focus the day's only goal ("I don't need to make money"), cap the boring-day loss (KR-0617), and look at the tape only when a chart setup exists.
- **Type:** disqualifier (stated lesson)
- **Classification:** EXPLICIT · **Confidence:** HIGH. Stated on five separate dates, plus his posted journal cards.
- **Applies when:** low-opportunity days, after a quick profit, when tired or lagging; **Does not apply / limits:** three journal cards are not a trade-count statistic. No trade counts exist for other days.
- **Evidence:** EV-R-20241010-001-d, EV-R-20241010-001-e, EV-R-20250403-001-a, EV-R-20250517-005-a, EV-R-20250521-002-a, EV-R-20251113-002-c, EV-S-20250925-019-a, EV-S-20250927-007-a, EV-R-20251114-015-a · **Charts:** IMG-b504cc3e4870
- **Counterexamples / exceptions:** 2025-07-11, when afternoon scalping of chop "almost another 4k" (EV-R-20250714-008-a). Many trades are not always overtrading.
- **Support timing:** decision-time accounts 0, after the fact 9, posted live 0, on 8 dates · **Period:** 2024-10-09 to 2025-11-13

### KR-0628 · Recurring mistake (the other direction): under-sizing A+ trades and reducing or exiting winners too early
- **Statement:** He criticises himself repeatedly for too little size or too early reduction on good trades. OKLO (2024-11-15): "both play I only play 600 share", with ‘no fighting spirit’ that day, and he stopped at 1.1k on a day with ‘conditions for 3-5k’. MSTR (2024-11-21): the difference with others is that "they play big and hold", and he asks why he cannot. RGTI (2025-03-06): exited everything early on an A+ capitulation short; the lesson is to hold and switch to "killer mode". IXHL (2025-07-23): "because of yesterday i size down a lot … can be 20k day". ABSI (2025-07-25): "i cut my size very quick to underperformance", and "still have problem in trading management holding winning size longer". PSKY (2025-08-13): a 20k short was too big and showed a profit too fast, so he left too soon (paraphrase). RZLV (2025-09-11): "i didn't play big enough", "only play 2400 and earn 1k". NAKA (2025-09-16): sold most at the first stall. HUMA (2025-10-07): "decided to close all … bad decision, i should just let the bar stop for me".
- **Type:** disqualifier (stated lesson)
- **Classification:** EXPLICIT · **Confidence:** HIGH. Self-criticism on at least nine dates.
- **Applies when:** A+ setups and winning positions; **Does not apply / limits:** most ‘could have made X’ figures are hindsight estimates (e.g. EV-R-20250522-045-a, "can be 10k day").
- **Evidence:** EV-R-20241116-019-a, EV-R-20241116-001-a, EV-R-20250724-040-a, EV-R-20250728-015-a, EV-R-20250728-020-a, EV-R-20250814-037-a, EV-R-20250912-026-a, EV-R-20250917-033-a, EV-R-20251008-040-a, EV-R-20250307-018-a, EV-R-20250307-021-a, EV-R-20241122-018-a · **Charts:** IMG-95fcb9ab4406
- **Counterexamples / exceptions:** none. This mistake and KR-0626 are opposite failures of the same sizing judgement (CON-043).
- **Support timing:** decision-time accounts 0, after the fact 12, posted live 0, on 9 dates · **Period:** 2024-11-15 to 2025-10-07

### KR-0629 · Recurring mistake: chasing over-extended moves (FOMO), or fighting the trend at full size
- **Statement:** VSAT (2025-02-11): chased the short at the open with 14,400 (unit unlabelled) and lost about 1,209 within seconds; he calls chasing ‘an old problem’ and says he normally does not chase. BYND (2025-09-29): "1.85 is the perfect spot", "but i chase 1.87 so i didn't have huge size". CRML and BITF (2025-10-15): with a daily short bias he chased the low of day out of "fomo", called it an "on9 trade" (stupid trade) and lost 700 at the open. His lesson: "any over extended run into S/R level, don't chase", which he puts at "90% lose". GEO (2024-11-06): shorting a capitulation against the trend at full size was ‘stupid ('on9') … out of control’.
- **Type:** disqualifier (stated lesson)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM. Five dates; overlaps with entry rules documented elsewhere.
- **Applies when:** opening minutes, after missing the first move, strong daily bias; **Does not apply / limits:** the "90%" is his estimate, not a statistic.
- **Evidence:** EV-R-20250212-002-a, EV-R-20250212-004-a, EV-R-20250212-052-a, EV-R-20251016-017-a, EV-R-20251016-020-a, EV-R-20251016-030-a, EV-R-20250930-016-a, EV-R-20241107-015-a, EV-R-20250718-024-a · **Charts:** IMG-e305b7a1a0bc
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 3, after the fact 6, posted live 0, on 5 dates · **Period:** 2024-11-06 to 2025-10-15

### KR-0630 · Swing, overnight and halt risk: hold beyond the day only with a cushion, stop at the day low
- **Statement:** He holds part of a day trade as a swing only "if the intraday align with daily, and win immediately so that i can sit without lossing", and says "I hate something random". The swing stop is the day low (2025-09-19; JOBY idea 2025-08-04). On 2024-12-04 a day-trade stop meant U ‘could not become a swing’. Halts: for NFE (2025-05-15), "if go up immediately [after the halt reopens], then hold … if go down immediately, then cut it" at the halt-open price. On RCKT (2025-05-27) he "out all" because it was "trying to halt". A broker screenshot after the 2025-11-21 session lists overnight positions (a 2,000-share CYPH short and a short call), so overnight exposure existed late in the period.
- **Type:** context-dependent
- **Classification:** CONTEXT_DEPENDENT · **Confidence:** LOW. Few cases; swing trading is described as something he is still learning.
- **Applies when:** daily-aligned winners, halts; **Does not apply / limits:** sizing for swing positions is not documented.
- **Evidence:** EV-R-20250805-013-a, EV-R-20250805-012-a, EV-R-20250920-007-a, EV-R-20251122-004-a, EV-R-20241205-011-a, EV-R-20250516-024-a, EV-R-20250528-004-a · **Charts:** IMG-f03d0a028641
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 2, after the fact 5, posted live 0, on 6 dates · **Period:** 2024-12-04 to 2025-11-21

## Mistake catalogue (risk and execution)

All entries are Oliver's own descriptions in reviews (RETROSPECTIVE or POST_OUTCOME); amounts are as he stated them (currency USD where stated). Dates are ET trading dates. Categories: **SIZE** oversize against liquidity or speed; **OVER** overtrading; **CHASE** chasing or FOMO; **FIGHT** repeated entries against a strengthening move; **UNDER** under-sizing or exiting winners too early; **HOPE** holding a loser without a stop; **PLAT** platform or lag; **CONT** continuing after a loss.

| # | Date | Ticker | Cat. | What happened (his account) | Remedy he states | Evidence |
|---|---|---|---|---|---|---|
| 1 | 2024-09-30 | TAL | FIGHT | Shorted the front side while it rose; "Lost big" at the top | Wait for the trend to turn, then the breakdown is easy | EV-R-20241001-023-a, EV-R-20241001-014-a |
| 2 | 2024-10-08/09 | Chinese names | OVER | Many bouncy-ball short losses outside the playbook | Day's mission: focus on easy in-play stocks and stop overtrading | EV-R-20241010-001-d, EV-R-20241010-001-e |
| 3 | 2024-10-17 | PRQR | UNDER | Failed to manage; the 2-min bar low would have held the move | Use the 2-min bar low stop | EV-R-20241018-012-a |
| 4 | 2024-11-06 | GEO | FIGHT | Full-size capitulation short against the trend, with news | (lesson: no capitulation with news) | EV-R-20241107-015-a |
| 5 | 2024-11 (month) | various | FIGHT | Capitulation shorts cost about 5k in the month | Other setups compensated | EV-R-20241113-036-a, EV-R-20241113-008-a |
| 6 | 2024-11-15 | OKLO | UNDER | 600 shares on both plays; stopped at 1.1k on a 3-5k day | ‘really unacceptable’ | EV-R-20241116-019-a, EV-R-20241116-001-a |
| 7 | 2024-11-19 | QUBT | SIZE | 14,000-share short hit by a spike; exit at 2.54 | (none stated) | EV-R-20241120-015-a, EV-R-20241120-012-a |
| 8 | 2024-12-11 | IBRX | SIZE | 10k short at the open, 800 lost in one second | Cut size if a big position is slow | EV-R-20241212-027-a, EV-R-20241212-032-a |
| 9 | 2025-01-27 | AVGO | PLAT | Lag turned a 0.10 stop into 0.40 | No wide-spread stocks while lagging | EV-R-20250128-036-a |
| 10 | 2025-02-10 | PLRX | FIGHT | Kept shorting resistance and gave back most of the profit | (none stated) | EV-R-20250211-011-a |
| 11 | 2025-02-11 | VSAT | CHASE/SIZE | Chased the open short, bad fill, about -1,209 | ‘normally does not chase’ | EV-R-20250212-002-a, EV-R-20250212-052-a |
| 12 | 2025-02-19 | BMBL | SIZE | Two 20k shorts, -1k and -1.8k, the 1.8k in the first minute | Define what he must see before huge size | EV-R-20250220-008-a, EV-R-20250220-017-a |
| 13 | 2025-02-21 | (open) | PLAT | DAS freeze, -1.2k at the open | Check for updates when lag appears; aim for break-even | EV-R-20250222-002-a, EV-R-20250222-006-a |
| 14 | 2025-02-28 | ACHR | FIGHT | Kept shorting a stock that turned positive; about -1k | Read premarket strength and key levels; give up and move on | EV-R-20250301-012-a, EV-R-20250301-022-a |
| 15 | 2025-03-04 | (unnamed) | SIZE | Size above liquidity, -1.2k in the first minute | Check liquidity before sizing up | EV-R-20250305-002-a, EV-R-20250305-003-a |
| 16 | 2025-03-06 | RGTI | UNDER | Exited everything early on an A+ capitulation short | Hold; "killer mode" for A+ | EV-R-20250307-018-a, EV-R-20250307-022-a |
| 17 | 2025-04-02 | QSG | SIZE/OVER | Huge size filled at 5.36 and stopped; "Classic over trading day" | Respect spread even on a $5 stock | EV-R-20250403-008-a, EV-R-20250403-009-a, EV-R-20250403-001-a |
| 18 | 2025-05-16 | (day) | OVER/PLAT | Overtrading on a boring, laggy day; -300 | "stupid" | EV-R-20250517-005-a |
| 19 | 2025-05-20 | (day) | OVER | Very tired; traded "out of control"; no big loss | Avoid trading very tired days; rest | EV-R-20250521-002-a, EV-R-20250521-008-a |
| 20 | 2025-05-22 | ENPH | SIZE | Wrong-ticker 20k short; closed in 2 s; about -1k | (luck within bad luck) | EV-R-20250523-003-a, EV-R-20250523-006-a, EV-R-20250523-007-a |
| 21 | 2025-06 (3 days to 06-13) | various, GME | CONT | Day 1: -400 at 10:30, kept trading to 11:30, -1,000 | Know when the strategy does not work; size down | EV-R-20250614-004-a, EV-R-20250614-008-a |
| 22 | 2025-06-25 | (BBAI context) | unclassified | -1.4k on a "goose play" (never defined; best read as range trading in the style of an outside trader he studies, ESC-TB-R-2025-06-a-02) | (none stated) | EV-R-20250626-001-a |
| 23 | 2025-07-17 | NAK | HOPE | Bought 1.45 early, sat hoping; -400 in a flash | Wait for the x2 capitulation bar | EV-R-20250718-024-a, EV-R-20250718-035-a |
| 24 | 2025-07-23 | IXHL | UNDER | Sized down a lot "because of yesterday" | (regret: usual size "20k day") | EV-R-20250724-040-a |
| 25 | 2025-07-25 | ABSI | UNDER | Cut size too quickly | Hold winning size longer | EV-R-20250728-015-a, EV-R-20250728-020-a |
| 26 | 2025-08-13 | PSKY | UNDER | 20k short felt too big, so exited too early | (self-critique) | EV-R-20250814-037-a |
| 27 | 2025-09-11 | RZLV | UNDER | "only play 2400" | (size lament) | EV-R-20250912-026-a |
| 28 | 2025-09-29 | BYND | CHASE | Chased 1.87 instead of 1.85, so no huge size | (none stated) | EV-R-20250930-016-a |
| 29 | 2025-10-07 | HUMA | UNDER | Closed all in the 1.70 range instead of the bar stop | Let the bar stop work or cut another half | EV-R-20251008-040-a |
| 30 | 2025-10-09 | GPUS | SIZE | About 40k long hit by a flush, 1k in one second | "right side of the V" in sub-$1 low floats | EV-R-20251010-020-a, EV-R-20251010-045-a |
| 31 | 2025-10-15 | CRML, BITF | CHASE | FOMO chase of the low of day against an open that went up; -700 | Never chase an over-extended run into a level | EV-R-20251016-020-a, EV-R-20251016-030-a |
| 32 | 2025-11-12 | (after PSNY) | OVER | Overtrading after a fast 1.5k; down to 500 | Shut down to control the drawdown; fix the process | EV-R-20251113-002-c, EV-R-20251113-002-d |

Counts by category (32 items; #11, #17 and #18 carry two categories): SIZE 8, UNDER 8, OVER 5, FIGHT 5, CHASE 3, PLAT 3, HOPE 1, CONT 1, unclassified 1. These are counts of documented episodes, not frequencies. Losing trades are under-reported in the archive (26 labelled losses among 282 taken trades).

## Contradictions

### CON-040 · How long to trade: stop around 10:30, or keep trading?
- **Position A (limit the session):** ‘normally I limit myself to trading until 10:30’ (2025-07-11, EV-R-20250714-012-a, translation); "at that moment already 10:40 US time, normally I size down a lot" (2025-02-18, EV-R-20250219-015-a); last scan at about 10:30 before stopping (2025-06-04, EV-R-20250605-005-a); kept trading past a -400 at 10:30 and lost 1,000 (June 2025, EV-R-20250614-004-a).
- **Position B (trade longer):** building a habit "hoping can trade until 12:00" because of missed trades (2024-08-21, EV-R-20240822-008-a). Self-criticism for stopping early on good days: 2024-11-15 (EV-R-20241116-001-a), 2025-01-30 (EV-R-20250131-038-a), 2025-05-21, when he shut down and then ‘missed the best opportunity’ (EV-R-20250522-027-a). In July 2025 he tried trading to 1:30 and made "almost another 4k" (EV-R-20250714-008-a, EV-R-20250714-016-a).
- **Possible explanation:** Oliver frames it himself on 2024-11-15: his habit was to keep trading until 11:30-12:00 on poor days and finish very early on good days, and he calls this behaviour 好唔要得 (‘really not acceptable’, translated; R-20241116-003, EV-R-20241116-004-a). The implied rule ties session length to opportunity quality, not to the clock. The July 2025 change is an explicit experiment to raise income ("trade more time", EV-R-20250714-016-a), so evolution also plays a part.
- **Status:** OPEN. No consolidated rule is stated after July 2025.
- **Later evidence:** leans to one side (B: keep trading while setups last). No later post states a 10:30 limit. He regrets resting early and missing an A+ short, and reviews trades taken after 10:30. 22 December gives no reason for the rest. EV-R-20251223-004-a, EV-R-20260214-006-a, EV-R-20260115-013-a

### CON-041 · Trailing stop timeframe: 1-minute or 2-minute bar?
- **Position A:** "just stop at 2min bar low, can sit whole trend" (2024-10-17, EV-R-20241017-019-a); 2-minute bar high for shorts (2024-11-14, EV-R-20241115-009-a; 2025-04-15, EV-R-20250416-016-a); "using 2min bar low close" on NIO (2025-09-10, EV-R-20250911-003-a); hold 1/3 on a "2min bar low stop" (2025-05-02, EV-R-20250504-030-a).
- **Position B:** "for the long side, i like to use 1 min bar … if i use 1min bar low as stop, today can be 10k day" (2025-05-21, EV-R-20250522-042-a); RXRX "min bar low" (2025-06-06, EV-R-20250607-010-a).
- **Possible explanation:** the 1-minute bar is used for the initial stop (KR-0608) and possibly for trailing fast low-float longs. The 2-minute bar is used for slower or larger stocks and for shorts. This is not stated (escalation ESC-TB-R-2025-05-b-01). It could also be evolution, but September 2025 again uses 2-minute bars.
- **Status:** OPEN.
- **Later evidence:** still open. He faults a 1-minute stop on TTD and not holding by the 2-minute low on IRBT, but advises the 1-minute low to a student far from target. EV-R-20260227-009-a, EV-R-20260227-012-a, EV-R-20251208-014-a, EV-S-20251220-010-a

### CON-042 · Stated daily loss caps versus documented losses above them
- **Position A (stated):** max stop C means "give up" after about 300, 200-400 on boring days, A about 700-800 (2025-04-29/30, EV-R-20250429-019-a, EV-R-20250501-006-a); "max day trading loss about 200 usd" (2025-11-24, EV-R-20251125-008-a); ‘losses on bad days 200-300’ (2025-06-13, EV-R-20250614-008-a).
- **Position B (observed losses):** about 1k on ENPH (2025-05-22, EV-R-20250523-007-a); -1,000 on day 1 of the June streak (EV-R-20250614-004-a); 1.4k "goose play" (2025-06-25, EV-R-20250626-001-a); about 1k in one second on GPUS (2025-10-09, EV-R-20251010-020-a); 700 at the open on BITF (2025-10-15, EV-R-20251016-020-a).
- **Possible explanation:** a daily give-up level cannot bound a single gap or flush loss (KR-0619). The max-stop grade for these days is documented only for 2025-05-21 (A), not for the loss days. Compliance with the cap therefore cannot be tested.
- **Status:** OPEN.
- **Later evidence:** no new evidence. No later statement of a daily loss cap and no documented day large enough to test one.

### CON-043 · Reduce size after losses, or keep A+ size regardless of recent losses?
- **Position A:** after a big open loss he goes small and aims for break-even (2025-02-21, 2025-03-04; EV-R-20250222-006-a, EV-R-20250305-025-a); after the GPUS flush, ‘the first leg only 20k because still shaken’ (EV-R-20251010-040-a); after three losing days he shut down early (EV-R-20251113-002-d).
- **Position B:** "because of yesterday i size down a lot in ixhl … can be 20k day" (EV-R-20250724-040-a); "i cut my size very quick to underperformance" (EV-R-20250728-015-a); earlier capitulation losses made him close the real turn too early (EV-R-20241113-005-a).
- **Possible explanation (INFERRED):** his stated sizing rule keys on the EV of the current opportunity (KR-0600, KR-0601). Reductions driven by recent P&L are acceptable on ordinary setups but criticised when the setup is A+.
- **Status:** OPEN. Same evidence and tension as CON-062, which is OPEN; Oliver never states the split, and EV-R-20250728-015-a is about trimming a position, not about sizing after a loss.
- **Later evidence:** no new evidence. No later evidence on sizing an A+ setup after recent losses.

### CON-044 · ‘Hold part on the bar stop’ versus full early exits
- **Position A (stated):** exits are split, with one part left to the bar-low stop (2025-09-24, EV-S-20250925-006-a); "hold winning position … trust the bar low stop" (2025-05-21, EV-R-20250522-042-a).
- **Position B (observed):** RGTI, exited everything early (2025-03-06, EV-R-20250307-018-a); HIMS, cut three quarters at 61.5 and called it "on9" (2025-02-20, EV-R-20250221-014-a); HUMA, "decided to close all … bad decision" (2025-10-07, EV-R-20251008-040-a); PSKY, exited too early because the size felt too big (2025-08-13, EV-R-20250814-037-a).
- **Possible explanation:** an execution gap, not a change of rule. Oliver labels each case a mistake, and in July 2025 says he "still ha[s] problem … holding winning size longer" (EV-R-20250728-020-a).
- **Status:** EXPLAINED (stated rule stands; behaviour breaks it).

## Open questions and evidence gaps

1. **No per-trade risk data.** Only 20 of 288 taken trades have a numeric stop, 58 a numeric size, and none an R multiple. Per-trade dollar risk is worked out in only three examples (KR-0604). Win rate, expectancy, average loss and R distribution cannot be computed. Oliver's stated figures (win rate 3x%, later 40-50%; average loss 0.03-0.04 per share) remain self-reports.
2. **Units.** Most sizes and tiers (1,800, 4k, 7k, 14k, "4 tier") have no stated unit. The multiples-of-600 pattern (KR-0601) is an inference.
3. **Max stop grade B** is never defined. Whether the cap was honoured on any day is undocumented (CON-042).
4. **Break-even stops** appear in one of his own trades (CLSK). Whether he moves stops to break-even routinely is unknown.
5. **Averaging down:** no explicit rule either way (KR-0615).
6. **1-minute versus 2-minute trailing bar** has no stated condition (CON-041; ESC-TB-R-2025-05-b-01).
7. **Daily session length** after the July 2025 experiment is unresolved (CON-040).
8. **Swing and overnight sizing** is undocumented (KR-0630).
9. **Escalations touched:** ESC-TB-R-2025-05-b-01 and ESC-TB-R-2025-07-b-02 remain unresolved (see `08_Intermediate/Synthesis/P5-RISK/escalations.md`). ESC-TB-R-2025-02-a-02 is resolved: the SOUN 11.40 breakout is read as taken at a reduced size (MEDIUM).
10. **Temporal limitation:** nearly all support is post-session review. Items posted during a session are few: the FUTU review (posted the next morning, 2024-12-10), the max-stop screenshot (2025-04-29 RTH), student-room answers (2025-08-21, 2025-10-14), and the 2025-09-30 watchlist screenshot. Rules here describe how Oliver explains his risk control after the fact. Real-time compliance is largely unobserved.

<!-- later-evidence:start topic -->
## Later evidence (December 2025 to June 2026)

The rules above were frozen on evidence up to 30 November 2025. They were compared with the later months through the 60 master rules ([Holdout_Rule_Check.md](../06_Validation/Holdout_Rule_Check.md)); a rule that is not listed here gained nothing new. New rules: [Later_Evidence.md](Later_Evidence.md), [Support_After_a_Fall.md](Support_After_a_Fall.md).

| Rules here | What the later months add | Source |
|---|---|---|
| KR-0607, KR-0609 | **Confirms, adds the reason.** The width follows the reward still open. He still set stops too tight on HUMA and TTD. | KR-1327 |
| KR-0630 | **Narrows.** Daily chart in, daily chart out, size steps; set aside since March 2026. | KR-1333 |
| KR-0600 | **Through KR-0005.** His 4 February watchlist sheet grades names with numbers (1, 2, 3, 7), not letters. An A+ grade can rest on news knowledge (IRBT bankruptcy), implying holding rather than quick covering. | EV-R-20260109-012-a, EV-R-20251217-002-a, EV-R-20251218-017-a, EV-R-20251223-004-a |
| KR-0617 | **Through KR-0010.** The row now reads 'Risk today: B' rather than 'max stop'. No amount, stopping use or link to losses is shown. | EV-S-20260205-003-a |
| KR-0625, KR-0621 | **Through KR-0012.** A choppy range can end his day after a productive morning; yet a name without a smooth move can also be scalped all day in small slices. | EV-R-20251217-031-a, EV-R-20251217-033-a, EV-R-20260113-003-a, EV-S-20260320-068-a |
| KR-0600, KR-0601, KR-0604, KR-0605, KR-0603 | **Through KR-0060.** Short-sale restriction and scarce borrow lower EV. For swings he gives a ladder of equity: 2-3%, 5%, at most 10%, or 20% for large caps. | EV-R-20260109-012-a, EV-R-20260110-008-a, EV-R-20251218-018-a, EV-R-20251204-032-a |
| KR-0624 | **Through KR-0061.** He often enters only when he can watch the book. A held-ask break he had watched premarket can itself be the trigger for huge size. | EV-R-20260321-004-a, EV-R-20260424-012-a, EV-R-20260325-040-a, EV-S-20260127-002-a |
| KR-0614, KR-0615 | **Through KR-0063.** In a flush he planned starter lots, a second lot lower with no new trigger, then adds only on the turn, the largest last. Add-backs are also made on pullbacks. | EV-R-20260312-021-a, EV-R-20260113-038-a, EV-R-20260310-018-a, EV-R-20260325-025-a |
| KR-0613, KR-0618, KR-0619 | **Through KR-0071.** In a capitulation, small starter lots carried no price stop until a 2x volume bar printed, sized to sit through further fall. A one or two tick pullback is not invalidation. | EV-S-20260131-028-a, EV-R-20260113-042-a, EV-S-20260211-003-a, EV-R-20260325-031-a |
| KR-0611, KR-0616 | **Through KR-0072.** Partials also go at 10 EMA, 20 EMA and VWAP, and size can be added back. Choose between momentum exit, 1-minute and 2-minute bar by the reward still left. | EV-R-20260130-011-a, EV-R-20260424-011-a, EV-S-20260131-028-c, EV-R-20260113-037-a |
| KR-0628 | **Through KR-0073.** A further reconciliation: set the potential reward before entry, then keep the bar stop while far from it and tighten near it. He calls a 1-minute stop too tight on big movers. | EV-R-20260227-012-a, EV-R-20260313-005-a, EV-R-20260410-006-a, EV-R-20260214-008-a |
| KR-0626, KR-0627, KR-0628 | **Through KR-0089.** Named errors also include a stop too tight for the reward (TTD, HUMA) and dropping a working name after one leg (DCH). | EV-R-20260107-013-a, EV-R-20260313-005-a, EV-R-20260325-036-a, EV-R-20260227-009-a |

Contradictions logged here, by June 2026: CON-040 leans to one side, CON-041 still open, CON-042 no new evidence, CON-043 no new evidence. Each block above has the details.
<!-- later-evidence:end topic -->

## Related documents

- [Psychology.md](Psychology.md): emotional state, discipline, fatigue, FOMO, mindset after losses.
- [Trade_Management.md](Trade_Management.md): managing open positions, bar-stop holding, adding.
- [Exit_Logic.md](Exit_Logic.md): targets, profit-taking and exit triggers.
- Working notes: `08_Intermediate/Synthesis/P5-RISK/notes.md`.
