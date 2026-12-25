---
title: Exit Logic
type: methodology
status: draft
version: 0.2
phase: 5
task_id: P5-EXIT
generated_by: methodology-researcher
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, methodology]
---
# Exit Logic

## Purpose and scope

This document gives the cross-setup view of how Oliver takes profit and leaves trades: where his targets come from, when he sells into speed and when he holds, partial and trailing exits, invalidation exits, time-based exits, exits on halts and news, how exit logic differs by setup family, and the documented tension between selling the first spike and holding winners.

It does not restate the 22 setup entries. Setup-specific invalidation, stops, profit-taking and management are in sections 13, 14, 16 and 17 of each entry in [Setups/](Setups/); this document links them where the cross-setup pattern needs them. Stop placement, trailing mechanics, split exits and sizing are in [Risk_Management.md](Risk_Management.md) (KR-0607 to KR-0616, KR-0619, KR-0628, KR-0630) and are cited, not repeated. The behavioural side of holding winners is in [Psychology.md](Psychology.md) (KR-0806, KR-0807, KR-0809, KR-0810, KR-0815). Managing an open position (adds, re-entries, flips, fills, overnight holds) is in [Trade_Management.md](Trade_Management.md).

Training material only (US Eastern trading dates before 2025-12-01). This is a research reconstruction of a documented discretionary method, not advice.

**Data limits.** Of the 287 trades with status `taken` in `01_Data/Trades.jsonl`, 117 have at least one documented exit, 59 have an exit price, and 14 have two or more recorded exits; 154 have no documented result. Most exit evidence is therefore Oliver's own account in review posts, not fill data. Counts come from `../07_Scripts/doc_counts.py`.

**Support timing** in each block counts the cited evidence items by their extraction temporal class: decision-time accounts = `PRE_DECISION` or `DURING_EXECUTION`, after the fact = `POST_OUTCOME` or `RETROSPECTIVE`. Most decision-time accounts were posted after the session closed; *posted live* counts the messages posted in the premarket or regular session of the trading day.

**Terms.** "eat" / "食" = take profit (see the escalation verdict in `08_Intermediate/Synthesis/P5-EXIT/escalations.md`); "cut", "stop", "out all", "flat all" = defensive or losing exits; "cover" = closing a short; "sit" / "坐" = hold; "on9" = stupid; "T" on his charts = target or take-profit mark where he defines it.

## Summary

- Targets are named at or before entry, and the room to the target is part of his expected-value (EV) judgement; a trade whose target has already been reached is not taken (KR-0400).
- Mean-reversion trades of any label target the 10 EMA first, then the 20 EMA and VWAP; continuation and level trades target the next level on the chart: day high, premarket high or low, a prior-day or daily level, a big ask or bid, a higher-timeframe level (KR-0401, KR-0402). Measured moves and offering prices are occasional targets (KR-0403, KR-0404).
- His most frequent documented exit is into speed: he banks a sudden spike or flush, and leaves when a fast move turns slow (KR-0405).
- He names specific reasons to stay in a winner: sustained volume after entry, a fast unretraced move, an unusual hold bid, room on the daily, the index still moving his way, 2-minute bars holding (KR-0406). Most are stated after he failed to act on them.
- Partial exits pair the first portion with the first target and leave the rest to a bar stop or the next level; trailing exits fire on the break (sometimes the close) of the prior 1- or 2-minute bar (KR-0407, KR-0408).
- For a winning trend position he concluded that the bar, not the tape, should decide the exit, because the tape gives him reasons to leave early; tape exits at defined levels remain part of the method (KR-0409, CON-161).
- Invalidation exits are price-, time- or evidence-based and are taken at once; in several reviews he spells out what would "prove me wrong" (KR-0410).
- Time is an exit signal before a trade works, not after: closing a working position because it stalled is on his own list of mistakes (KR-0412, CON-162). No clock-time or end-of-day exit rule is documented.
- Halts and news are separate exit triggers: leave a stock that is "trying to halt", plan the halt reopen, use the offering price as a magnet, and respect good-news risk after extreme gap-downs (KR-0413, KR-0414).
- Selling the first spike versus holding winners is the central unresolved tension. His stated reconciliations are split exits, setup grade and daily room; the behaviour stays on the quick-exit side through November 2025 (KR-0416, CON-160).

## Principles

### A. Where profit is taken

### KR-0400 · Targets are named at entry, and the room to them is part of the EV judgement
- **Statement:** Before or at entry Oliver names where the trade should go, and he treats the distance to that target as part of whether the trade is worth taking. CORT (2025-04-01): the 10 EMA was "$4 dollar away which is good for me to define good capi target". OKLO (2024-11-18): "i just expected the VWAP as potential reward". KSS (2024-11-26): "I long 14.30 breakout ... hold to VWAP". MVST (2025-08-12): "target ema VWAP 2.23,2.32 or prior bar low stop". PONY (2025-04-25): "at that moment i target daily prior bar high 7.7". The same logic removes trades whose target is already used up: DFLI gapped "到去我本身做short 既目標價.. no good" (‘straight to my own short target price ... no good’), and on CODX the EV was "still very high" at 0.70-0.65 but "everything just settle down" once price reached the 0.55 target. After MSTR (2024-11-21) he set himself the check: "ask every trade, how far it can go by how much prob".
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — named targets on at least seven dates; CORT, OKLO, PONY, CODX and MSTR checked in the original messages.
- **Applies when:** planned setups with a reference line or level in view; **Does not apply / limits:** tape scalps (PDD's "stupid seller", KR-0405) and trades where he admits he had no reason for the exit (LYFT). The MSTR line "im so stupid to have strong longer term target mindset (which I know is my weakness and path to grow)" is ambiguous; in context (other traders "play big and hold ... why can't I") it reads as regret at lacking longer targets, not as a rule against them.
- **Evidence:** EV-R-20250402-011-a, EV-R-20241119-016-a, EV-R-20241127-010-a, EV-R-20250813-004-a, EV-R-20250426-011-a, EV-R-20251007-020-a, EV-R-20251029-035-a, EV-R-20241122-022-a, EV-R-20241122-013-a
- **Counterexamples / exceptions:** LYFT, "cut profit all near 13.25 without any reason" (EV-R-20250213-018-a). Searched Oliver's exit evidence for ‘no target|without any reason’.
- **Support timing:** decision-time accounts 4, after the fact 5, posted live 0, on 8 dates · **Period:** 2024-11-18 to 2025-10-28

### KR-0401 · Mean-reversion trades of any label target the 10 EMA first, then the 20 EMA and VWAP
- **Statement:** Whenever the trade bets on a snap-back, the target is the nearest moving average, then the 20 EMA and VWAP. He states the order as a rule on 2025-04-01: "10 EMA 係最近既target / 之後就20 ema 同vwap" (‘the 10 EMA is the nearest target, then the 20 EMA and VWAP’). The same targets appear outside the capitulation labels: a three-push down-move without capitulation, "trade for bounce to ema or vwap" (NIO, 2024-09-12); a day-low bounce long held "to VWAP" (KSS); the first short of a turn, "first short target EMA" (PSKY); a sector laggard still at its day low when its peer had returned to the EMA, "long the 2 min bar high break and target ema" (WULF); a dip buy, "2.60 vwap flat all" (AIIO); and the general observation "Every time with Big Vol x2 bar, just go back to EMA" (RR). Whether to hold past the 10 EMA ‘depends on whether the stock still has strength’; on CORT he ‘would definitely take profit first’ there ("我一定會食左先講"). Capitulation cases are listed in [SET-CAPITULATION](Setups/SET-CAPITULATION.md); the lines themselves are KR-0124 in [Market_Context.md](Market_Context.md).
- **Type:** practice (default target)
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated as a rule (checked in R-20250402-015 to R-20250402-017) and used on at least 12 dates across capitulation, ANTI, bounce, pullback and laggard trades.
- **Applies when:** mean-reversion entries far from the averages; **Does not apply / limits:** continuation trades (KR-0402); stocks whose daily chart gives more room, where he later called VWAP too close (VFF, [CON-205](Setups/SET-CAPITULATION.md)).
- **Evidence:** EV-R-20250402-014-a, EV-R-20250402-017-a, EV-R-20240913-004-a, EV-R-20241127-010-a, EV-R-20250814-032-a, EV-R-20250708-014-a, EV-R-20250928-014-a, EV-R-20250925-011-a, EV-R-20241113-005-a, EV-R-20250619-008-a, EV-R-20251009-022-a, EV-R-20250813-004-a, EV-R-20251030-017-a
- **Counterexamples / exceptions:** VFF, "target wrongly at VWAP ... give it more room" (EV-R-20250905-044-a); INDO, the 4.30 EMA target was not reached and he took profit near 4.13 (EV-R-20250617-009-a).
- **Support timing:** decision-time accounts 4, after the fact 9, posted live 0, on 12 dates · **Period:** 2024-09-12 to 2025-10-29

### KR-0402 · Continuation and level trades target the next level on the chart
- **Statement:** For breakouts, breakdowns, pullbacks and support trades the target is the next level the chart shows:
  - the day high: XYZ "my target is simply day high 45.7"; CAN "my target is day high"; TLRY long from the 0.6200 retest, "hold to near day high"; OKLO's second half "near day high and near 20 area";
  - premarket levels: CAVA "spike to pre market high take profit"; ELF "take profit at pre market resistance 67.50 area"; MQ near the 3.54 premarket support (TRD-20241105-MQ-01);
  - prior-day and daily levels: UPS covered at the prior-day support 114.25; RGTI took all profit at the 9.2 daily support; PONY's target was the prior daily bar high 7.7; QBTS "close all near 8.5 level";
  - a big ask: ATYR "1.20 big ask there take profit";
  - a higher-timeframe level: BURU's 0.32, "the 15min chart 0.32 area is the equilibrium level".
  For shorts the daily level is also where others take profit: an over-extended drop "into daily support: if you are short seller, win so much, what you want to do if here hold and range..." (teaching, 2025-06-17).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — named targets on at least 12 dates; XYZ, TLRY and UPS are execution accounts.
- **Applies when:** continuation, breakout, breakdown and level trades; **Does not apply / limits:** the target is often reached only after he has left (HUMA's 1.78, ELF's run to about 70), so it describes the plan more reliably than the fill.
- **Evidence:** EV-R-20250504-029-a, EV-R-20250716-020-a, EV-R-20250710-026-a, EV-R-20241119-020-a, EV-R-20241114-019-a, EV-R-20250208-015-a, EV-R-20250201-003-a, EV-R-20250507-007-a, EV-R-20250426-011-a, EV-R-20250106-020-a, EV-R-20250917-016-a, EV-R-20251023-016-a, EV-R-20250618-010-a
- **Counterexamples / exceptions:** HUMA, the 1.78 target reached after his exit, "what a shame" (EV-R-20251008-029-a); ELF ran to about 70 after the 67.50 exit (EV-R-20250208-017-a).
- **Support timing:** decision-time accounts 6, after the fact 7, posted live 0, on 13 dates · **Period:** 2024-11-13 to 2025-10-22

### KR-0403 · Measured-move targets are occasional
- **Statement:** Twice he projects a target from the size of an earlier move: ASML, "860-790 =$70 ... Leg 2 = 790-70 =720" (2024-10-15); IXHL, "the target is just same as the range ... 0.91 +0.4=0.95" (2025-07-23; the "0.4" means 0.04).
- **Type:** optional (target method)
- **Classification:** EXPLICIT · **Confidence:** LOW — two retrospective statements nine months apart.
- **Applies when:** a clean first leg or a tight range; **Does not apply / limits:** no measured-move exit is documented as executed.
- **Evidence:** EV-R-20241016-015-a, EV-R-20250724-020-a, EV-R-20250724-018-a · **Charts:** IMG-6bd21b20020c
- **Counterexamples / exceptions:** none found; searched ‘leg|range|same as|measured’ in Oliver's exit evidence.
- **Support timing:** decision-time accounts 0, after the fact 3, posted live 0, on 2 dates · **Period:** 2024-10-15 to 2025-07-23

### KR-0404 · News can set the target: the offering price as a magnet
- **Statement:** In two late-period cases the news itself fixes the target. CODX (2025-10-28): "可以講呢條係breaking news trade / news -> make the target price near 0.55"; "去到0.55 左右, 0.56 0.57, 已經係咁平倉, 等long 機會" (‘around 0.55, 0.56, 0.57, just close the position and wait for a long opportunity’). INTS (2025-10-31): "short bias to 0.8", the offering price.
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** LOW — two stocks in one week of October 2025, both retrospective; no earlier use found.
- **Applies when:** offering or pricing news that names a price; **Does not apply / limits:** other news exits are in KR-0414.
- **Evidence:** EV-R-20251029-018-a, EV-R-20251029-034-a, EV-R-20251029-027-a, EV-R-20251029-035-a, EV-R-20251101-009-a
- **Counterexamples / exceptions:** none found; searched ‘offering|news|headline’ in Oliver's exit and management evidence (14 records).
- **Support timing:** decision-time accounts 0, after the fact 5, posted live 0, on 2 dates · **Period:** 2025-10-28 to 2025-10-31

### B. When to sell: speed, and reasons to stay

### KR-0405 · The documented default is to exit into speed: bank the spike or flush, and leave when fast turns slow
- **Statement:** His most frequent documented exit is into a sudden burst in his favour:
  - LUMN: "無諗過佢直接炸落$7, 所以我食左先講" (‘I didn't expect it to blow straight down to $7, so I took the profit first’);
  - GPUS: "一秒炸落0.51 take profit" (‘dropped to 0.51 in one second, take profit’);
  - HIVE: "too fast too dip, eat all near 5.8"; QUBT: most profit at the 5.85 flush; KULR: covered within about 39 seconds;
  - RXRX: sold into the 5.37-5.42 spike (fill table); PTIX: all out at 10.20 after the 10.70 reopen spike faded; UNCY: "eat the same bar at the spike"; NIO: cut into the blow-off.

  The mirror is the exit when speed fades: RR "when it go up fast and slow i take all"; LAC "個頂捉完, 跌得唔順, 我都係好快食左" (‘after catching the top it did not fall smoothly, so I took profit quickly’); and for capitulation longs, "I try to catch the bottom and bounce with first momentum, if momentum gone, then i take profit" (ELBM, 2025-10-15). On low-grade days he describes the whole style as "just easy fast in fast out".
- **Type:** practice (behavioural default)
- **Classification:** OBSERVED · **Confidence:** HIGH — trade accounts on at least 13 dates (2024-10-21 to 2025-10-20), two with fill tables (RXRX, KULR), and explicit statements of the speed-fade exit on 2025-01-22 and 2025-10-15.
- **Applies when:** momentum and reversal scalps, low floats, any vertical move where the bar stop has fallen far behind (KR-0611 in [Risk_Management.md](Risk_Management.md)); **Does not apply / limits:** the trend holds in KR-0406. He criticises many of these exits afterwards (KR-0416, CON-160).
- **Evidence:** EV-R-20241022-011-a, EV-R-20251010-012-a, EV-R-20251021-031-a, EV-R-20241212-021-a, EV-R-20241227-011-a, EV-R-20250607-012-a, EV-R-20250520-014-a, EV-R-20250611-007-a, EV-R-20250605-011-a, EV-R-20250123-009-a, EV-R-20241030-020-a, EV-R-20251016-067-a, EV-R-20250617-011-a · **Charts:** IMG-5b8c6896ea74
- **Counterexamples / exceptions:** SNAP held full size to the 7.68 area (EV-R-20250501-060-a); CAN 2025-07-15 "hold Veru well" to the day high (EV-R-20250716-020-a); TAL and XPEV ridden on the bar low (EV-R-20250408-012-a).
- **Support timing:** decision-time accounts 7, after the fact 6, posted live 0, on 13 dates · **Period:** 2024-10-21 to 2025-10-20

### KR-0406 · Named reasons to stay in a winner
- **Statement:** Against that default he names conditions that should keep him in:
  1. **Volume after entry:** "please make the habit after entry, check the Vol"; "vol spike and sustain -> Super Big signal to tell : hey oliver, you have to sit" (CAN, 2025-07-14).
  2. **A fast, unretraced move:** "depends, 例如如果佢跌得好快好勁, 無回過就緊係坐" (‘for example, if it drops very fast and hard without retracing, of course I sit’, 2025-06-12).
  3. **An unusual hold bid:** "Simple saying, 30 bid drop cut, but because this is unusual hold bid, if win, we need to hold longer until reason to sell", because a "big buyer may indicate bigger move" (student room, posted 10:23 ET on 2025-08-21).
  4. **Room on the daily:** KDP "hold it becuase consider the daily, this one can bounce a lot"; VFF "I should consider the dailly and give it more room".
  5. **The index still moving his way:** on 2025-01-27 he held AI-stock shorts while "I keep monitoring nvda as index / i want nvda momentum keep dropping"; SNAP was held on the tape, the daily and SPY.
  6. **The 2-minute bars holding:** OTLK "2 min bar hold, until 1.16"; see KR-0408.
  7. **For longs taken against a short-bias day, a break and range above the day high:** "不過D long 我都係食個快 / 除非佢地break day high, 再range above day high" (‘but those longs I take quickly, unless they break the day high and then range above it’), said on the NVDA day when his main plan was to "short every thing i can".
- **Type:** optional confirmation (hold signals)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — each condition is stated, on six separate dates between 2025-01-27 and 2025-09-04, but most statements are retrospective and only SNAP and the NVDA-led shorts show a documented hold that followed them.
- **Applies when:** a position that is already working; **Does not apply / limits:** condition 7 is context-dependent (checked in R-20250128-014 to R-20250128-016): it governs counter-bias longs on a weak-index day, not longs in general.
- **Evidence:** EV-R-20250715-009-a, EV-R-20250715-011-a, EV-S-20250612-002-a, EV-S-20250821-003-a, EV-S-20250821-007-a, EV-R-20250828-009-a, EV-R-20250905-044-a, EV-R-20250128-024-a, EV-R-20250128-029-a, EV-R-20250501-060-a, EV-R-20250829-010-a, EV-R-20250128-014-a
- **Counterexamples / exceptions:** he mostly names these signals after not acting on them: CAN 2025-07-14 "out all 0.81 and missed the whole trend" (EV-R-20250715-006-a). The NVDA-led shorts "suddenly 4k more" (EV-R-20250128-029-a) are the documented case where the index condition kept him in.
- **Support timing:** decision-time accounts 2, after the fact 10, posted live 2, on 8 dates · **Period:** 2025-01-27 to 2025-09-04

### C. Partial and trailing exits

### KR-0407 · Partial exits: the first portion goes at the first target, the rest rides a stop or the next level
- **Statement:** The split rule itself is KR-0616 in [Risk_Management.md](Risk_Management.md): ‘one part I exit when there is no momentum or it slows ... the other part I exit with the bar low’. Across setups the portions map onto the target ladder: the first portion at the nearest reference (VWAP, the 10 or 20 EMA, a quick bounce, the first pullback), the remainder at the next level (day high) or on a structural stop (2-minute bar, prior bar low, day low). Cases:
  - OKLO: half at VWAP (18.70), half "near day high and near 20 area ... 19.8x 19.9x";
  - EDU: half at 46.20 on a quick $1 bounce, half on the day-low stop; HIMS: 3/4 at 61.5, 1/4 at 62.8;
  - BULL: "eat 20ema and stop all out prior bar low break"; XYZ: reduce into the 45.7 day high, last third on the 2-minute bar low;
  - CLSK: 400 sold into strength, 200 at break-even; SNOW: half on the first pullback, half on the 2-minute bar; IREN: covers at 9.00, 8.80, 8.70 and 8.65; RZLV: covers near 7.08 and 6.74 (chart diamonds).

  Scaling out can also cost him: on OKLO "if follow lance 2min bar,,, then this should be all out 20.80 area.. / big difference".
- **Type:** practice
- **Classification:** OBSERVED · **Confidence:** HIGH — split exits on at least 11 dates (KR-0616) plus the OKLO and BULL ladders checked in the original messages. Only 14 of 287 taken trade records carry two or more recorded exits, so the ratio of portions is rarely known.
- **Applies when:** trades that have started working; **Does not apply / limits:** the remainder is often small and is often closed early (CON-044 in [Risk_Management.md](Risk_Management.md)); reducing into every favourable leg without a kept remainder is criticised (CON-163 in [Trade_Management.md](Trade_Management.md)).
- **Evidence:** EV-R-20241119-018-a, EV-R-20241119-020-a, EV-R-20241119-022-a, EV-R-20250122-013-a, EV-R-20250221-014-a, EV-R-20251009-009-a, EV-R-20250504-030-a, EV-R-20241112-011-a, EV-R-20240926-014-a, EV-R-20240830-007-a · **Charts:** IMG-e09d3889706d, IMG-5b8c6896ea74
- **Counterexamples / exceptions:** single full exits: WULF "out all 5.6 area" (EV-R-20241022-032-a); SMR closed 4,200 shares at once (TRD-20241022-SMR-01).
- **Support timing:** decision-time accounts 8, after the fact 2, posted live 0, on 8 dates · **Period:** 2024-08-29 to 2025-10-08

### KR-0408 · Trailing exits fire on the prior bar; the variants differ by timeframe and by break versus close
- **Statement:** When he trails, the exit is the break of the prior 1- or 2-minute bar against him:
  - "1 min bar break then end" (SES long, 2025-01-03); "eat when break 2min bar low break" (MBOT);
  - "hold and out some, until 2min bar break, then out all" (FUBO); CPRI covered on the 20.20 2-minute bar break; ANNX's last piece on a 2-minute bar breakdown;
  - "that break prior bar high so that i flat all" (PSKY first short); "stop all out prior bar low break" (BULL).

  NIO (2025-09-10) used the "2min bar low close" rather than the intrabar break. The structural alternative is the higher low of the base: "set stop higher low 4.9x ... or let the 2min bar move the stop" (GPUS, hypothetical). In hindsight he often measures what the trail would have given: PRQR ("look at the 2min bar low"), OKLO (20.80), NU (15.07), UNCY ("2min bar low holding very well, until 0.7100"), IONQ ("if i can hold the 1 min bar, can have 3k profit"). Mechanics and the unresolved 1- versus 2-minute choice: KR-0611 and CON-041 in [Risk_Management.md](Risk_Management.md).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — on at least ten dates, with several execution accounts.
- **Applies when:** a position that is working; **Does not apply / limits:** blow-offs, where he sells before the bar stop because it is far behind (KR-0405, KR-0611).
- **Evidence:** EV-R-20250107-024-a, EV-R-20250211-007-a, EV-R-20250109-022-a, EV-R-20241115-009-a, EV-R-20250711-015-a, EV-R-20250814-033-a, EV-R-20251009-009-a, EV-R-20250911-003-a, EV-R-20250506-035-a, EV-R-20241018-012-a, EV-R-20241119-022-a, EV-R-20241115-029-a, EV-R-20250611-008-a, EV-R-20241113-023-a
- **Counterexamples / exceptions:** NIO 2025-06-04 cut into the blow-off ‘because the bar low was too far away’ (TRD-20250604-NIO-01, EV-R-20250605-011-a).
- **Support timing:** decision-time accounts 7, after the fact 7, posted live 0, on 13 dates · **Period:** 2024-10-17 to 2025-10-08

### KR-0409 · For a winning trend position the bar, not the tape, should decide the exit
- **Statement:** On TAL and XPEV (2025-04-07) his platform lagged, so "i can't read the tape, i have no choice but to trust the bar low for stop so that i ride the whole trend !! may be this is hint tell me.. please, if holding winning position.. you don't need to watch tape for exit". He adds that if he had been able to watch the tape, "may be when i saw pnl reach 3k 5k, then i will spot tape to find a (reason) to close"; the bar stop kept him in for about 7k more. Tape exits at defined levels remain part of the method (KR-0610 in [Risk_Management.md](Risk_Management.md)): NIO "out when 5.70 big bid drop"; LICY cut when 1.06 kept re-offering; HUMA half out because the "1.65 seller holding"; NAKA sold most at the 1.45 stall for fear of the big bid dropping. See CON-161.
- **Type:** preference (stated lesson)
- **Classification:** EXPLICIT · **Confidence:** LOW — one explicit statement, retrospective, checked in R-20250408-012. **Extraction note:** the digest summary of EV-R-20250408-012-c says he could have made 7k more *if* he could watch the tape; the full message supports the opposite reading given here.
- **Applies when:** trend positions already in profit; **Does not apply / limits:** level trades where one bid or ask defines the level.
- **Evidence:** EV-R-20250408-012-a, EV-R-20250408-012-b, EV-R-20250408-012-c, EV-R-20250911-003-a, EV-R-20250116-045-a, EV-R-20251008-036-a, EV-R-20250917-033-a
- **Counterexamples / exceptions:** the tape exits listed in the statement; NAKA and HUMA are on his own list of early exits (KR-0628), which supports the lesson.
- **Support timing:** decision-time accounts 1, after the fact 6, posted live 0, on 5 dates · **Period:** 2025-01-15 to 2025-10-07

### D. Invalidation exits

### KR-0410 · Invalidation exits are price-, time- or evidence-based, and are taken at once
- **Statement:** Across setups the exits that end a wrong trade are of three kinds.
  1. **Price:** back through the trigger level, the bar or the day extreme. SNOW "long above 115 stop below 115"; RR shorts below 2.78 stopped at 2.80; ASTS shorts stopped on the reclaim of 33.00 (the circled green bar on IMG-edcb0c858133 is the first bar back above the line); CPRI "stop out at top"; QUBT's remainder stopped at the 6.00 breakdown level; NTLA "bounce back above 7 then cover".
  2. **Time and momentum:** setups that "should go right away" are cut when they do not (KR-0613 in [Risk_Management.md](Risk_Management.md)): ROKU, IREN ("it didn't drop, i breakeven"), RUN (cut 10k to 3.6k).
  3. **Evidence that the market disagrees:** "if something should go down, but not going down -> strong" (FUBO); repeated failed breaks with green prints (KSS); a held bid (RR); another volume x2 bar against him (GPUS); the index turning (RGTI, at the 9.2 daily support as SPY turned).

  In reviews posted after the session he spells out what would have proved him wrong: SNAP, "what situation and how to prove me wrong? / the price break down 7.50 and moment drop 7.45 7.40 7.35"; FUBO, "i will become long bias only when fubo breakout 6 and hold above 6"; BEKE, "if beke breakout 26.00, need whole market to run up again, which i think is low prob". Once wrong he leaves at once: FUTU "秒斬" (cut within a second of the fill); CAN "I cut when it first drop 0.01"; ACHR "at that moment i realize im fucking wrong, and give up and move on".
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — each kind stated on several dates; SNAP, ASTS and ACHR checked in the original messages, and the ASTS chart viewed.
- **Applies when:** all setups; setup-specific invalidation is in section 13 of each entry in [Setups/](Setups/); **Does not apply / limits:** wide-spread or fast stocks, where the realised loss can exceed the planned stop (KR-0619).
- **Evidence:** EV-R-20240926-013-a, EV-R-20250117-001-b, EV-R-20240820-011-a, EV-R-20241115-004-a, EV-R-20241212-021-a, EV-R-20250530-004-a, EV-R-20241101-021-a, EV-R-20240830-006-a, EV-R-20250301-030-a, EV-R-20250109-011-a, EV-R-20241127-016-a, EV-R-20251010-020-a, EV-R-20250507-007-a, EV-R-20250501-021-a, EV-R-20250111-012-a, EV-R-20241008-023-a, EV-R-20241210-013-a, EV-R-20241030-029-a, EV-R-20250301-020-a · **Charts:** IMG-edcb0c858133
- **Counterexamples / exceptions:** NAK (2025-07-17) was held after a failed long and lost "400幾" in one flash (EV-R-20250718-018-a, EV-R-20250718-024-a); ACHR was re-shorted several times before he gave up (KR-0615).
- **Support timing:** decision-time accounts 6, after the fact 13, posted live 0, on 18 dates · **Period:** 2024-08-19 to 2025-10-09

### KR-0411 · Leaving a trade to free attention for a better one
- **Statement:** On 2024-11-05 he was long CLF from a capitulation bar bottom, "and when I saw MQ seem to breaking out, I cut so fast clf to make me free to trade MQ"; the HIMS short that day was also closed quickly to focus on MQ (TRD-20241105-HIMS-01).
- **Type:** discretionary judgement
- **Classification:** EXPLICIT · **Confidence:** LOW — one session, two trades; checked in R-20241106-032 to R-20241106-035.
- **Applies when:** several live candidates at once; **Does not apply / limits:** the related lesson ‘be fast and actively switch to the stock that is moving’ (OTLK, 2025-08-28) concerns entries, not exits.
- **Evidence:** EV-R-20241106-034-a, EV-R-20250829-006-a
- **Counterexamples / exceptions:** none found; searched ‘free|focus|switch’ in Oliver's exit evidence.
- **Support timing:** decision-time accounts 1, after the fact 1, posted live 0, on 2 dates · **Period:** 2024-11-05 to 2025-08-28

### E. Time-based exits

### KR-0412 · Time is an exit signal before a trade works, not after
- **Statement:** Time-based exits appear in three forms with different verdicts.
  1. **Before the trade works**, time is an exit signal: setups that "should go right away" are cut or reduced if they sit (KR-0613); with full size, "the EV go down a lot" while the stock does nothing (IBRX lesson).
  2. **After the trade works**, a stall alone is not treated as a good reason to close. HUMA (2025-10-07): after "1.70 range, spend so long time" he closed everything, then called it a bad decision; he should have let the bar stop take him out or kept a last piece. NAKA's exit at the first stall sits in the same list of early exits (KR-0628). The capitulation momentum exit (KR-0405) is in tension with this: CON-162.
  3. **Clock time:** no rule to exit at a set time or before the close was found. His session usually ends around 10:30 ET (CON-040 in [Risk_Management.md](Risk_Management.md)), so most documented trades open and close in the first hour. A late APPS trade kept him up to 2:30 AM Hong Kong time and he judged that not worth it; afternoon trades do occur (OPEN chop scalps from about 12:05 to 15:05 gave "almost another 4k"; the NU range-at-top case at about 14:10 was missed).
- **Type:** context-dependent
- **Classification:** INFERRED · **Confidence:** MEDIUM — form 1 is HIGH in KR-0613; form 2 rests on one explicit lesson plus one listed early exit; form 3 is a search result.
- **Applies when:** form 1 for momentum entries; form 2 for positions already in profit; **Does not apply / limits:** quick capitulation scalps where the edge is the first bounce (KR-0405).
- **Evidence:** EV-R-20241101-021-a, EV-R-20241212-034-a, EV-R-20251008-040-a, EV-R-20250917-033-a, EV-R-20241108-016-a, EV-R-20241108-019-a, EV-R-20250714-008-a, EV-R-20241115-023-a
- **Counterexamples / exceptions:** ELBM 2025-10-15, where momentum-gone exits "reward me for the first 2 trade" (EV-R-20251016-067-a). Searched ‘end of day|until close|收市|time stop|lunch|afternoon|too long|long time’ in Oliver's exit, management and stop evidence; no clock-time exit rule found.
- **Support timing:** decision-time accounts 0, after the fact 8, posted live 0, on 7 dates · **Period:** 2024-10-31 to 2025-10-07

### F. Halts and news

### KR-0413 · Halts: leave a stock that is trying to halt, or plan the reopen in advance
- **Statement:** Three halt cases, all in May 2025:
  - RCKT (2025-05-27): out of all shares because the stock was "trying to halt" at 2.70 (posted as an execution account);
  - NFE (2025-05-15): "full size, and hold half into halt / halt open, my plan: if go up immediately, then hold, and stop at halt open price; if go down immediately, then cut it / that why i out all 2.72 / almost 80% pnl come from this bounce";
  - PTIX (2025-05-19): long at 8.9, halted at 10.00, reopened to 10.70 and fell back quickly; he sold everything at 10.20.

  Halt risk in sizing and swing holds is KR-0630 in [Risk_Management.md](Risk_Management.md).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — three cases on three dates, one plan in his own words (checked in R-20250516-023 to R-20250516-026); all within one month.
- **Applies when:** low-float momentum names near a halt band; **Does not apply / limits:** no halt case outside May 2025 was found.
- **Evidence:** EV-R-20250528-004-a, EV-R-20250516-021-a, EV-R-20250516-024-a, EV-R-20250520-014-a · **Charts:** IMG-07ffe57df5a0, IMG-83303e1ce117, IMG-8563fa46a4ee
- **Counterexamples / exceptions:** none found; searched ‘halt|停牌|luld|resume|reopen’ in Oliver's evidence (8 records).
- **Support timing:** decision-time accounts 2, after the fact 2, posted live 0, on 3 dates · **Period:** 2025-05-15 to 2025-05-27

### KR-0414 · News changes the exit: hold wider on strong news, beware good news after extreme gap-downs, give up when the market reads the news against you
- **Statement:** Apart from offering-price targets (KR-0404), news enters exits in three documented ways:
  - **Strong news widens the hold:** on FUTU ‘the hold should use the day low ... don't stop all using min bar low’ (KR-0609).
  - **Good-news risk caps shorts after extreme gap-downs:** "好多股票 一gap down 得太多50% 60%, 通常再short 既風險就係管理層出黎放good news" (‘when a stock gaps down 50-60%, the usual risk in shorting further is that management releases good news’, 2025-11-10). The same day on ZONE: "chart is ok short, but with the news, i think not good", and he could not exit until 0.5150-0.5200.
  - **Wrong-way news reading:** on ACHR (2025-02-28) the stock turned positive and he concluded the market had read the news differently; he gave up and moved on.
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** LOW — each element rests on one date; no general news-exit rule is stated.
- **Applies when:** news-driven stocks; **Does not apply / limits:** news as a selection or no-trade input is in [Stock_Selection.md](Stock_Selection.md) (KR-0211, KR-0215) and [No_Trade_Conditions.md](No_Trade_Conditions.md) (KR-0710).
- **Evidence:** EV-R-20241210-022-a, EV-R-20251111-010-a, EV-R-20251111-013-a, EV-R-20250301-016-a, EV-R-20250301-020-a
- **Counterexamples / exceptions:** none found; searched as in KR-0404.
- **Support timing:** decision-time accounts 0, after the fact 5, posted live 0, on 3 dates · **Period:** 2024-12-09 to 2025-11-10

### G. How exit logic differs by setup family

Families follow [Setup_Taxonomy.md](Setup_Taxonomy.md). Each cell summarises the setup entries' sections 13, 14, 16 and 17 and the principles above; the entries hold the evidence for each case. "UNKNOWN" means not documented.

| Family (setups) | First target | Where the rest goes | Invalidation exit | Time stop | Exits he regrets |
|---|---|---|---|---|---|
| Reversal: [CAPITULATION](Setups/SET-CAPITULATION.md), [CAPITULATION-SHORT](Setups/SET-CAPITULATION-SHORT.md), [CAPITULATION-LONG](Setups/SET-CAPITULATION-LONG.md), [DAILY-OVEREXTENDED-TURN](Setups/SET-DAILY-OVEREXTENDED-TURN.md), [ANTI](Setups/SET-ANTI.md), [BOUNCE-SHORT](Setups/SET-BOUNCE-SHORT.md), [REVERSAL-PATTERN](Setups/SET-REVERSAL-PATTERN.md) | 10 EMA, then 20 EMA and VWAP (KR-0401); support below or a daily level for bounce shorts and patterns | Day-low stop for longs, 2-minute bar high for shorts, prior bar low after the target; held longer only when the daily gives room (KDP) | New extreme beyond the low or high; another volume x2 bar; a bounce above the first spike high (ANTI, bounce short); a break of the pattern's resistance | Yes: ‘should bounce immediately’; slow bounce means wrong | Many: CAPR, RGTI, VFF, BULL, ELBM ([CON-205](Setups/SET-CAPITULATION.md)) |
| Continuation break: [BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md) (+SHORT, +LONG), [BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md), [DAY-LOW-BREAKDOWN](Setups/SET-DAY-LOW-BREAKDOWN.md), [BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md), [RANGE-AT-TOP-BREAKOUT](Setups/SET-RANGE-AT-TOP-BREAKOUT.md) | Into the flush or spike, or the next level: premarket high or low, day high, daily support, a big ask (KR-0402, KR-0405) | 2-minute bar high or low trail (APLD, RXRX, SNOW, XYZ last third) | No momentum after the break; price back through the level; a held bid or a big seller at the level; breaks that ‘cannot fall’ | Yes: "for every breakdown, if no momentum I just cut it so fast" | Many: CAN, LYFT, SMR, HIMS, PSKY ([CON-226](Setups/SET-BOUNCY-BALL.md), [CON-250](Setups/SET-BREAKOUT-LONG.md)) |
| Continuation pullback: [PULLBACK-LONG](Setups/SET-PULLBACK-LONG.md), [SUPPORT-LONG](Setups/SET-SUPPORT-LONG.md) | The day high (CAN), a quick bounce (OPEN), the reclaimed level (FUBO $5) | 2-minute bar after partials (FUBO); day low (LICY first attempt) | No immediate bounce; the level breaks with volume; the key bid breaks | Yes: "this setup should be bounce immediately" | LYFT "without any reason", BILL, OPAD |
| Opening: [OPENING-DRIVE](Setups/SET-OPENING-DRIVE.md), [OPENING-DRIVE-FAILED](Setups/SET-OPENING-DRIVE-FAILED.md), [OPENING-RANGE-BREAK](Setups/SET-OPENING-RANGE-BREAK.md) | Premarket range (TLRY 0.60-0.62), next level (BURU 0.40), EMA (BBAI) | 2-minute bar low (SMR rule, NIO bar-low close); daily-scale hold when the daily supports it (KDP) | The open goes the other way ("set alert near low, then switch other stock"); no follow-through | Yes: the IBRX lesson | UNCY, SNOW (about 30 seconds) |
| Multi-day: [MULTIDAY-BREAKOUT](Setups/SET-MULTIDAY-BREAKOUT.md), [SECOND-DAY-PLAY](Setups/SET-SECOND-DAY-PLAY.md) | The Day-1 high (CAN 0.99), the next whole number, a big ask (MLGO $2) | 2-minute bar (PRQR, RXRX); a swing remainder discussed but not documented ([CON-263](Setups/SET-MULTIDAY-BREAKOUT.md)) | No momentum; the Day-2 open does not follow the plan; a seller holds the whole number (PONY, flip) | Yes: "normally this pattern should go right away" | PRQR, CAN Day 1, U (no swing piece) |
| Range: [RANGE-SCALP](Setups/SET-RANGE-SCALP.md) | The opposite edge of the range (BBY, PDD) | None: repeated round trips | UNKNOWN | UNKNOWN | None: "not any meaningful" trades |

### KR-0415 · Exit style follows the setup family
- **Statement:** Read across the table, reversal trades have the most fixed targets (the averages) and the most regretted early exits; continuation breaks combine an exit into speed with a 2-minute trail; pullback and opening trades lean on an immediate-response time stop; multi-day trades are where a longer hold or swing is discussed; range scalps take the opposite edge and repeat. Every family uses the same three invalidation kinds (KR-0410).
- **Type:** discretionary judgement (researcher synthesis)
- **Classification:** INFERRED · **Confidence:** MEDIUM — built from the 22 setup entries and the principles above; Oliver does not compare families himself.
- **Applies when:** comparing setups; **Does not apply / limits:** family boundaries blur in practice (an opening drive can be a capitulation; a breakout inside a capitulation bounce targets the 10 EMA, as on ECX and INDO).
- **Evidence:** EV-R-20250402-014-a, EV-R-20250607-010-a, EV-R-20250117-030-a, EV-R-20241212-032-a, EV-R-20250507-039-a, EV-R-20250805-011-a, EV-R-20250305-024-a, EV-R-20250329-016-a, EV-R-20250617-009-a
- **Counterexamples / exceptions:** none searched beyond the setup entries; this is a summary, not a rule.
- **Support timing:** decision-time accounts 2, after the fact 7, posted live 0, on 9 dates · **Period:** 2024-12-11 to 2025-08-04

### H. Selling the first spike versus holding winners

### KR-0416 · Selling the first spike versus holding winners: what the record shows
- **Statement:** The record has three layers.
  1. **Stated rules for holding:** sit while volume sustains, trust the bar stop ("use min bar low for holding position ... this telling you: Hold it", 2025-06-06), "If win, don't sell early" (2025-08-21), "killer mode" on A+ setups (KR-0815 in [Psychology.md](Psychology.md)), and the split rule that keeps a part on the bar stop (KR-0616).
  2. **Behaviour:** the documented exits are mostly into the first spike or at the first target (KR-0405). He names the gap himself: "入場點令, 但坐唔到" (‘the entry is right, but I can't sit’); "i still have problem in trading management holding winning size longer" (KR-0806). Of the 86 taken trades with a recorded mistake, 45 mention an early exit, holding, cutting, management or size (keyword count on the trade records, so approximate; [Psychology.md](Psychology.md) counts 32 early-exit records by a narrower reading). Counterfactuals such as "if second short can hold, that would be 35k" (PSKY) and "can be easily 5k or 10k" (OPEN) are his own unverified estimates.
  3. **His own reconciliations:** (a) split the position (KR-0616); (b) bank a blow-off when the bar stop is far behind (KR-0611); (c) grade decides: low-grade trades are "fast in fast out" (BEKE "i don't think it is any meaningful trade ... but this give me 600usd"; AKBA "can only win 100 100 100"), while A+ trades should be held; (d) the daily decides how much room to give (VFF, KDP; CON-205); (e) counter-bias longs are taken quickly unless they range above the day high (KR-0406).

  Holding is not always right in his own record: ELBM's momentum exits "reward me for the first 2 trade"; PDD scalps were repeated "until it won't work anymore"; BYND's fall "from 2.7 ... down to 0.5 without any meaningful bounce" is filed as a warning against swing holds; QBTS "didn't expect drop like this" shows he cannot always know which trades will run.
- **Type:** discretionary judgement
- **Classification:** CONTRADICTED · **Confidence:** HIGH that the tension exists (stated rules and contrary behaviour on many dates, both sides checked in originals); MEDIUM for the reconciliations, which are partly researcher inference.
- **Applies when:** any working position; **Does not apply / limits:** grade-dependence (c) is inferred from his comments, not stated as a rule.
- **Evidence:** EV-R-20250607-016-a, EV-R-20250607-020-a, EV-S-20250821-001-a, EV-R-20250307-022-a, EV-S-20250925-006-a, EV-R-20250715-008-a, EV-R-20250728-020-a, EV-R-20250814-036-a, EV-R-20250722-029-a, EV-R-20250321-021-a, EV-R-20250321-025-a, EV-R-20250617-011-a, EV-R-20251016-067-a, EV-R-20240913-005-a, EV-R-20251021-006-a, EV-R-20250106-020-a, EV-R-20250128-014-a
- **Counterexamples / exceptions:** documented good holds: SNAP (EV-R-20250501-060-a), CAN 2025-07-15 (EV-R-20250716-020-a), TAL and XPEV (EV-R-20250408-012-a). See CON-160.
- **Support timing:** decision-time accounts 2, after the fact 15, posted live 1, on 15 dates · **Period:** 2024-09-12 to 2025-10-20

## Contradictions

### CON-160 · Hold winners on the bar stop versus sell the first spike (cross-setup)
- **Position A (stated):** hold with the bar low after a volume-backed break, "this telling you: Hold it" (2025-06-06, EV-R-20250607-020-a); "vol spike and sustain ... you have to sit" (2025-07-14, EV-R-20250715-011-a); "If win, don't sell early" (2025-08-21, EV-S-20250821-001-a); exit in parts with one part on the bar low (2025-09-24, EV-S-20250925-006-a).
- **Position B (behaviour):** LUMN, GPUS, HIVE, RXRX, PTIX, UNCY sold into the first burst (2024-10-21 to 2025-10-20; KR-0405); CAN "out all 0.81 and missed the whole trend" (EV-R-20250715-006-a); HUMA "close all ... bad decision" (EV-R-20251008-040-a); CYPH covered at the next open spike, "so stupid ... if hold, this is another 1k profit" (2025-11-24, EV-R-20251125-004-a).
- **Possible explanation:** mainly an execution gap that he names himself (KR-0806); partly a grade and context difference (scalps versus A+ setups, daily room); partly the blow-off rule (KR-0611). The setup-level versions are CON-044 ([Risk_Management.md](Risk_Management.md)), CON-205 ([SET-CAPITULATION](Setups/SET-CAPITULATION.md)), CON-226 ([SET-BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md)) and CON-250 ([SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md)). The gap persists to the end of the training period.
- **Status:** OPEN
- **Later evidence:** settled (Remaining reward decides: far, hold bar stop; near, take). In December student answers, near the target he handles the position aggressively; far from it he keeps the 1-minute bar low stop. January repeats partial profit on slowing near a target. His own execution lapses continue. EV-S-20251220-002-a, EV-S-20251220-009-a, EV-S-20251220-010-a, EV-S-20260131-028-c

### CON-161 · "You don't need to watch tape for exit" versus tape exits at levels
- **Position A:** for a winning position, "you don't need to watch tape for exit"; the tape would have given him a reason to close at 3-5k instead of riding the trend (2025-04-07, EV-R-20250408-012-b).
- **Position B:** tape exits: LICY cut when 1.06 kept re-offering (2025-01-15, EV-R-20250116-045-a); "30 bid drop cut" (2025-08-21, EV-S-20250821-007-a); NIO "out when 5.70 big bid drop" (2025-09-10, EV-R-20250911-003-a); NAKA sold most at the 1.45 stall (2025-09-16, EV-R-20250917-033-a); HUMA half out on the "1.65 seller holding" (2025-10-07, EV-R-20251008-036-a).
- **Possible explanation:** tape exits protect level trades where one bid or ask defines the trade, and the bar stop governs a trend ride. NIO used both (the bar-low close, then the bid). He never states the boundary, and two of the tape exits (NAKA, HUMA) are on his own list of early exits, which suggests Position A is the lesson he means to keep.
- **Status:** OPEN
- **Later evidence:** still open. He says not to cut everything on a 0.01 tape pullback and to weigh news, charts and volume. Yet he left RERE, a wide-spread name, when the 5.72 bid dropped. EV-S-20260211-008-a, EV-R-20260312-016-a, EV-R-20260312-011-a

### CON-162 · Momentum-loss exit versus ‘let the bar stop decide’ on capitulation longs (October 2025)
- **Position A:** "I try to catch the bottom and bounce with first momentum, if momentum gone, then i take profit"; ELBM exits at the prior bar high when momentum was absent (2025-10-15, EV-R-20251016-067-a, EV-R-20251016-060-a, EV-R-20251016-063-a).
- **Position B:** HUMA (2025-10-07): closing everything after a long stall in the 1.70 range was ‘a bad decision’, he should have let the bar stop take him out (EV-R-20251008-040-a); on ELBM the last momentum exit "hurt me" when the stock "really turn, and run up" (EV-R-20251016-065-a).
- **Possible explanation:** his split-exit rule of 2025-09-24 (KR-0616) reconciles the two: one part on momentum loss, one on the bar stop. In both October cases he closed the whole position, so the rule was not applied.
- **Status:** EXPLAINED (by his own split rule; behaviour did not follow it).

## Open questions and evidence gaps

- **Size of the remainder.** He states that part of a position should ride the bar stop but never how large that part is; ratios vary from a quarter to a half (KR-0407).
- **1-minute or 2-minute trail.** Still unresolved (CON-041, ESC-TB-R-2025-05-b-01).
- **Tape or bar for exits.** The boundary in CON-161 is not stated.
- **Clock-time exits.** No rule for exiting at a time of day, before lunch or before the close was found; behaviour after his usual 10:30 ET finish is thinly documented (KR-0412).
- **News exits.** Offering-price targets and good-news risk rest on late-2025 cases only (KR-0404, KR-0414).
- **Measured moves.** Two retrospective cases (KR-0403).
- **Range scalps.** Invalidation and stops are UNKNOWN ([SET-RANGE-SCALP](Setups/SET-RANGE-SCALP.md)).
- **Fill data.** Only 59 of 287 taken trades carry an exit price; most exits are Oliver's descriptions, and the RXRX, KULR, HOND and SMR fill tables are the exceptions.
- **Extraction correction.** EV-R-20250408-012-c's summary reverses the meaning of the TAL/XPEV message (KR-0409); the coordinator may want to correct the evidence record.
- **Escalations.** Verdicts on ESC-TB-R-2025-06-a-01 ("eat" for failed exits), ESC-TB-R-2025-05-a-01 (NFE "700"), ESC-TB-R-2024-08-a-01 (ASTS 33.00 stop) and ESC-TB-R-2025-01-a-04 (LICY, unresolved) are in `08_Intermediate/Synthesis/P5-EXIT/escalations.md`.

<!-- later-evidence:start topic -->
## Later evidence (December 2025 to June 2026)

The rules above were frozen on evidence up to 30 November 2025. They were compared with the later months through the 60 master rules ([Holdout_Rule_Check.md](../06_Validation/Holdout_Rule_Check.md)); a rule that is not listed here gained nothing new. New rules: [Later_Evidence.md](Later_Evidence.md), [Support_After_a_Fall.md](Support_After_a_Fall.md).

| Rules here | What the later months add | Source |
|---|---|---|
| KR-0411 | **Open conflict.** He also regrets leaving a good name. | CON-430 |
| KR-0404 | **Adds.** First ask whether a price is named. KR-0404 now has five dates instead of two. | KR-1322, KR-1323 |
| KR-0413 | **Adds.** Third halt down; at most a third held, with a far better average. | KR-1324 |
| KR-0400, KR-0401, KR-0402, KR-0403 | **Through KR-0038.** He calls the offering price the target every time on offering news. The expected reward set at entry then governs management: tighter near the target. | EV-S-20260211-003-a, EV-S-20251220-003-a, EV-R-20251224-005-a, EV-R-20260421-005-a |
| KR-0411 | **Through KR-0070.** Fix the potential reward before entry and manage against it. EV falls near the target when the trailing stop is far; far from target it justifies holding. | EV-S-20251220-008-a, EV-S-20251220-009-a, EV-S-20260319-062-a, EV-R-20260113-043-a |
| KR-0410, KR-0412 | **Through KR-0071.** In a capitulation, small starter lots carried no price stop until a 2x volume bar printed, sized to sit through further fall. A one or two tick pullback is not invalidation. | EV-S-20260131-028-a, EV-R-20260113-042-a, EV-S-20260211-003-a, EV-R-20260325-031-a |
| KR-0405, KR-0407, KR-0408 | **Through KR-0072.** Partials also go at 10 EMA, 20 EMA and VWAP, and size can be added back. Choose between momentum exit, 1-minute and 2-minute bar by the reward still left. | EV-R-20260130-011-a, EV-R-20260424-011-a, EV-S-20260131-028-c, EV-R-20260113-037-a |
| KR-0416, KR-0406, KR-0409 | **Through KR-0073.** A further reconciliation: set the potential reward before entry, then keep the bar stop while far from it and tighten near it. He calls a 1-minute stop too tight on big movers. | EV-R-20260227-012-a, EV-R-20260313-005-a, EV-R-20260410-006-a, EV-R-20260214-008-a |

Contradictions logged here, by June 2026: CON-160 settled, CON-161 still open. Each block above has the details.
<!-- later-evidence:end topic -->

## Related documents

- [Trade_Management.md](Trade_Management.md): adds, re-entries, flips, fills, overnight holds, management mistakes.
- [Risk_Management.md](Risk_Management.md): stops (KR-0607 to KR-0613), adds (KR-0614, KR-0615), split exits (KR-0616), slippage (KR-0619), early exits as a mistake (KR-0628), swing and halt risk (KR-0630).
- [Psychology.md](Psychology.md): not holding winners (KR-0806), fear and prior losses (KR-0807), giving back gains (KR-0809), killer mode (KR-0815).
- [Market_Context.md](Market_Context.md): reference lines as targets (KR-0124), room to the next daily level (KR-0115).
- [Setup_Encyclopedia.md](Setup_Encyclopedia.md) and the 22 entries in [Setups/](Setups/).
