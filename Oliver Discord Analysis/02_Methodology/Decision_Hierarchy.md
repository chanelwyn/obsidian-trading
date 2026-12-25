---
title: Decision Hierarchy
type: methodology
status: final
version: 1.0
phase: 5
task_id: P5-DH
generated_by: methodology-researcher
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, methodology, decision-framework]
---
# Decision Hierarchy

## Purpose and scope

This document tests the candidate 12-stage decision hierarchy (1 market environment, 2 stock selection, 3 higher-timeframe thesis, 4 intraday context, 5 key levels, 6 setup recognition, 7 confirmation, 8 risk assessment, 9 execution, 10 trade management, 11 exit, 12 review) against Oliver's documented decisions and replaces it with the sequence the evidence supports. It integrates the eleven Phase 5 methodology documents and their 236 principles, the 22 setup entries and the 28 comparative case pairs. It cites them instead of repeating their research, and adds principles (KR-0900 to KR-0909) only for findings about order, precedence and interaction between stages.

Training material only (US Eastern trading dates 2024-08-19 to 2025-11-24). The existing rulebook and monthly summaries were not read. What came later is added in the parts marked ‘Later evidence’. The companion document [Discretionary_Reasoning.md](Discretionary_Reasoning.md) covers which signals dominate in conflicts, worked reasoning chains, grading and conviction, and the limits of the reconstruction.

This is a reconstruction of a documented discretionary method for study. It is not trading advice and makes no performance claims.

**How to read it.** Stages are numbered S0 to S8. Each link is marked as **mandatory** (documented as removing the trade every time; only access to the stock qualifies), **strong default** (a condition he states as required, with documented exceptions or breaches), **preference** (documented as a ranking or a better case), **discretionary** (documented as judgement with no fixed rule) or **context-dependent**. ‘Support timing’ counts the cited evidence records by their temporal class: decision-time accounts are `PRE_DECISION` or `DURING_EXECUTION` as coded at extraction, and most were posted after the session; *posted live* counts the messages posted in the premarket or regular session of the trading day. Oliver never wrote the whole chain down; the order below is assembled from partial sequences he did write, and is marked as such.

## Summary

- **The candidate order is broadly right at the ends and wrong in the middle.** Market read, candidates, plan, setup, trigger, management and review do follow each other in Oliver's worked examples. But five candidate stages are not separate steps: the higher-timeframe thesis is part of selection, key levels are an output of the plan, confirmation is split three ways, risk is weighed at four points, and management and exit are one loop (KR-0900).
- **Nine stages replace twelve:** S0 trader state and the day's loss budget (added), S1 regime and playbook, S2 candidate (tradability, daily thesis, news, grade), S3 session plan, S4 live context, S5 setup formation, S6 trigger decision, S7 manage to exit, S8 review.
- **Two routes lead into a trade.** The planned route runs top-down from the premarket watchlist. The discovered route starts from a live alert (Trade Ideas, the 10:30 scan, the gap list) and checks the daily afterwards. He credits whole days to the second route (KR-0901).
- **A stage the candidate list lacks comes first:** his own state and the day's loss budget (‘max stop: A/B/C’, fatigue, losing streaks). It changes aggression and size, not direction (KR-0902).
- **Tradability is checked before the chart thesis is worth building,** and the daily chart outranks the premarket picture (KR-0706, KR-0219 cited; CON-020).
- **Risk is not one stage.** It is set as a daily budget (S0), capped by liquidity at selection (S2), tested as stop affordability at the trigger (S6) and re-asked as a running EV check in the trade (S7) (KR-0904).
- **The chain loops.** Exits and misses return to setup formation on the same stock when the thesis survives, and to selection when the stock fails its own best signal. Reviews feed the next session's playbook, scanners and loss budget (KR-0906, KR-0907).
- **Waiting is a documented output at every stage,** and each wait names what ends it: rest, an intraday alert, a named trigger with a price alert, the climax, the breakout, the next structure (KR-0908).
- **Five links act as gates, unevenly:** a tradable stock (the strictest), a side the daily permits, a defined level, the setup's own trigger, and the day's loss budget (from 2025-04-29). The last four are defaults with documented exceptions or breaches. Everything else is preference or judgement (KR-0909).

## The candidate hierarchy, tested

| Candidate stage | Verdict | Where it goes | Main evidence |
|---|---|---|---|
| 1 Market environment | **Split** | A slow regime and playbook read becomes S1. A fast index check moves to S4 and S6, where it times or vetoes an entry. | KR-0129 (b), KR-0106; "等到spy 真係出red bar ... 我先去做short" (waited until SPY really printed a red bar before shorting), EV-R-20250123-029-a |
| 2 Stock selection | **Merged with 3, reordered inside** | S2. Tradability first, then the daily thesis, news and the grade. | KR-0706 (‘Tradability comes before the chart’); "this big picture and choosing the right stock is the key", EV-R-20250130-013-a |
| 3 Higher-timeframe thesis | **Merged into 2** | S2. The daily is the main criterion of the "right stock". | "daily > pre market", EV-R-20250805-005-a; KR-0219, KR-0709; CON-020 |
| 4 Intraday context | **Split** | Premarket structure goes into the plan (S3). The open, relative strength and time of day become S4. | KR-0129 (c), KR-0122, KR-0311; CON-023 |
| 5 Key levels | **Merged, and produced at three stages** | Drawn at S2 (daily, 15-minute), S3 (premarket) and S5 (live structure); collected in the plan. | KR-0903 |
| 6 Setup recognition | **Kept, widened** | S5. It now includes the pre-trigger qualification (climax, base, lower high), without which the setup does not exist yet. | KR-0325 (a), KR-0713 |
| 7 Confirmation | **Split three ways** | Pre-trigger part to S5; the trigger to S6; post-entry validation to S7. | KR-0325 (a), KR-0613 |
| 8 Risk assessment | **Distributed** | S0 (day budget), S2 (size capacity), S6 (stop affordability and size), S7 (running EV). | KR-0904 |
| 9 Execution | **Merged with 7 and 8** | S6: trigger, stop, size and order are one decision. | KR-0325 (b), KR-0608, KR-0612 |
| 10 Trade management | **Merged with 11** | S7: one running EV check; the target is set at S3 and the stop at S6. | KR-0905, KR-0511 |
| 11 Exit | **Merged with 10** | S7. | KR-0905 |
| 12 Review | **Kept, with feedback made explicit** | S8, feeding S0, S1 and S2. | KR-0907, KR-0822 |
| (none) | **Added** | S0 trader state and day's loss budget; the discovered route; the loops; the waits. | KR-0902, KR-0901, KR-0906, KR-0908 |

## The revised hierarchy

### Flow

```mermaid
flowchart TD
  S0["S0 Trader state and the day's loss budget"] --> S1["S1 Regime and playbook"]
  S1 --> S2["S2 Candidate: tradability, daily thesis, news, grade"]
  S2 --> S3["S3 Session plan: levels, if-then scenario, alerts, targets"]
  S3 --> S4["S4 Live context: the open, relative strength, index, time of day"]
  S4 --> S5["S5 Setup formation at the level"]
  S5 --> S6["S6 Trigger decision: trigger, stop, size, execution"]
  S6 --> S7["S7 Manage to exit: running EV check"]
  S7 --> S8["S8 Review and adaptation"]
  S4 -. "discovered route: live alert, 10:30 scan, gap list" .-> S2
  S7 -. "re-entry or flip on the same stock" .-> S5
  S7 -. "stock failed its own best signal: drop it" .-> S2
  S8 -. "loss budget, habits" .-> S0
  S8 -. "which setup is easiest now" .-> S1
  S8 -. "scanner settings, watch scope" .-> S2
  S2 -- "untradable, wrong side, not in play" --> P(("pass or downgrade"))
  S3 -- "no defined level" --> P
  S5 -- "too early or too late" --> W(("wait: named trigger plus alert"))
  S6 -- "no trigger, or stop too far" --> W
  S4 -- "price against the plan" --> Y(("plan yields: pass, smaller, or flip at a level"))
  S0 -- "budget used, tired" --> R(("stop or rest"))
```

Solid arrows are the default order on the planned route. Dotted arrows are the documented loops and the discovered route. Round nodes are documented non-entry outcomes. A live override path (price and tape at the level against the plan, KR-0308) stays open from S4 to S7.

### One-page summary

| Stage | Replaces | Decision question | Key inputs | Output | Documented wait | Link type | Governing principles |
|---|---|---|---|---|---|---|---|
| S0 Trader state and loss budget | (added) | Am I fit to trade, and how much may I lose today? | recent losses, fatigue, the day's opportunity grade, platform state | max stop A/B/C; aggression ceiling | rest, stop for the day, "defence" size | strong default (self-imposed cap, from 2025-04-29), breached at times | KR-0617, KR-0625, KR-0817, KR-0820, KR-0902 |
| S1 Regime and playbook | 1 (slow part) | Which playbook and which side work in this market now? | how movers and gappers behave, which setups fail, earnings cycle, themes, index trend | playbook menu, long/short balance | dull periods: cut exposure for days or weeks | discretionary, context-dependent | KR-0100, KR-0101, KR-0102, KR-0109, KR-0703, KR-0701, KR-1117 |
| S2 Candidate | 2 + 3 | Right stock, which side, how much room, what grade? | broker and short access, liquidity and spread, daily chart (trend, extension, day count, room), news and RVOL, group leader | graded watchlist; side and room per name | empty premarket: wait for live alerts; wrong side: not looked for | access mandatory; wrong side disqualifies by default; daily > premarket preference; grade discretionary | KR-0200, KR-0201, KR-0202, KR-0219, KR-0706, KR-0709, KR-0110, KR-0115, KR-0211 |
| S3 Session plan | 4 (premarket) + 5 | Where exactly would I act, on what event, and how far could it go? | daily and 15-minute levels, premarket high/low and structure, if-then scenario, target room | levels, alerts, named triggers, targets | named trigger plus alert | level a strong default; plan practice; room preference | KR-0120, KR-0127, KR-0221, KR-0311, KR-0400, KR-0708, KR-0714, KR-0903 |
| S4 Live context | 4 (open, intraday) + 1 (fast index) | Does live price confirm, refine or veto the plan? Has a new candidate appeared? | the open against expectation, relative strength, index, time of day, scanner alerts | plan kept, revised, flipped or dropped; new candidates | let the open resolve; against the bias: alert near the low and switch | context-dependent; index optional or veto | KR-0122, KR-0123, KR-0106, KR-0126, KR-0226, KR-0229, KR-0308 |
| S5 Setup formation | 6 + pre-trigger part of 7 | Has the setup's own structure formed at the level? | climax (price and volume x2), base, lower high, range at top | setup exists, not yet, or gone | too early: wait for the structure; too late: wait for the next one | strong default for the named setups, with exceptions | KR-0323, KR-0713, KR-0712, KR-0717, KR-0720 |
| S6 Trigger decision | 7 (trigger) + 8 + 9 | Has the trigger printed, where is the stop, is it affordable, how big? | the trigger event, trigger structure, stop distance, grade, volume and tape, liquidity, fills | entry (starter or full), smaller, or pass | "after the breakout": wait for the trigger | trigger a strong default; stop practice; size discretionary inside a liquidity cap | KR-0301, KR-0315, KR-0316, KR-0608, KR-0612, KR-0600, KR-0602, KR-0624, KR-0325, KR-0904 |
| S7 Manage to exit | post-entry 7 + 10 + 11 | Is the trade still worth holding at this price and this time? | immediate momentum, bar stop, target, speed of the move, tape at levels, news | hold, add, reduce, exit; re-enter or flip | hold while the bar stop holds; after an exit, wait for a fresh trigger | invalidation exits practice; hold versus sell discretionary and contradicted | KR-0400, KR-0405, KR-0410, KR-0416, KR-0511, KR-0613, KR-0504, KR-0506, KR-0905, KR-0906 |
| S8 Review and adaptation | 12 | Was the decision good apart from the result, and what changes next? | written review, idea and management grades, misses, skill or luck | playbook, scanner, loss-budget and habit changes | (none) | practice | KR-0822, KR-0812, KR-0512, KR-0719, KR-0238, KR-0825, KR-0907 |

## Stage by stage

Chart links open the original archive images. Comparative cases (CC-) keep the decision-time picture apart from what happened afterwards; see [Comparative Cases](../03_Visual_Library/Comparative_Cases/README.md).

### S0 · Trader state and the day's loss budget (added)

- **Required information:** recent results (losing streaks), fatigue and mental state, the expected quality of the day (which sets the cap), platform and broker condition.
- **Positive evidence (trade, or trade bigger):** many strong names on the list: "i will say max stop =A" (EV-R-20250501-003-a); an A+ opportunity calls for "killer mode" (KR-0815 in [Psychology.md](Psychology.md)).
- **Negative evidence:** "if boring day, nothing interest me, then risk adjust max stop C that mean this day max loss may be changed to 200 -400" (EV-R-20250501-006-a); tired days ("如果佢可以避免到好攰既日子去交易, 那麼佢將會節省好多好多錢", if one can avoid trading on very tired days, one saves a great deal of money; EV-R-20250521-008-a); after losses he sized down to 500 shares (EV-R-20241022-002-a).
- **Disqualifiers:** the day's cap is reached (KR-0617); a drawdown from the day's peak: "control my drawdown 1.5k->500 then i trun off my computer early" (EV-R-20251113-002-d); laggy platform for large size (KR-0623).
- **Competing signals:** an A+ setup on a day after losses: keep A+ size or size down (CON-043 and CON-062, both OPEN, in [Risk_Management.md](Risk_Management.md) and [Psychology.md](Psychology.md)).
- **Uncertainty:** the cap is stated, but documented losses exceed it (CON-042); the "max stop" row exists only from 2025-04-29.
- **Next observations:** the opportunity set at S1 and S2, which can move the cap up or down.
- **When waiting is the decision:** rest or stop for the day (KR-0625, KR-0817); on a ‘defence day’, trade only small and easy (KR-0820, KR-0622).
- **Historical examples:** the max-stop post in the watchlist channel ([IMG-b07c81557104](../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-dcd22d9b2b6916e7.png): "i add this column for adjusting my risk tolerance / C mean today may be if lose 300 then give up / A may be lose 700-800"); 2025-06-11 to 2025-06-13, three losing days, the third ended at 10:30 with "輸300 走人" (lost 300, left) (EV-R-20250614-004-a); 2025-11-12, the early stop after the drawdown (EV-R-20251113-002-d).
- **Governing principles:** KR-0617, KR-0620, KR-0622, KR-0625 ([Risk_Management.md](Risk_Management.md)); KR-0802, KR-0812, KR-0817, KR-0820 ([Psychology.md](Psychology.md)); KR-0902.
- **Link type:** strong default: a self-imposed cap (from 2025-04-29) with documented breaches; the state read is discretionary.

### S1 · Regime and playbook (the slow market read)

- **Required information:** how the day's gappers and movers actually behave, which setups have been failing, the balance of gap-ups and gap-downs, the earnings cycle, hot themes, the index trend, short-access limits (KR-0101, KR-0103, KR-0231, KR-1107).
- **Positive evidence:** "this is the long, capi opp market ... later will change to breakdown, bounce short market i believe but not now" (KR-0703); after an index panic, the strongest no-news names fall with the market and "佢地會彈得最勁" (they bounce the hardest) (KR-0108).
- **Negative evidence:** "Adapt the Market is Fucking important ... recent days the market so strong ... bouncy ball not work ... long is easier than short" (EV-R-20250208-024-a); dull periods (KR-0701).
- **Disqualifiers:** a strong regime removes one direction, not the day (KR-0703).
- **Competing signals:** his own bias against the market's behaviour; stubbornness is a named error (KR-0816). A regime change he expects but cannot see yet.
- **Uncertainty:** the regime read is behavioural judgement with no fixed indicator (KR-0101). The four-stage market model of 2025-10-23 names playbooks for a strong stage 2 and for the over-extended phase only (KR-1117, KR-1121; read in the original screenshot, IMG-5d1f064ec92f).
- **Next observations:** the candidate lists (S2); the last sessions' reviews (S8).
- **When waiting is the decision:** in dull periods he cuts day-trading exposure for days or weeks (KR-0701, KR-0821); late in 2025 he moves part of his activity to overnight holds as another playbook (KR-1123, CON-082).
- **Historical examples:** 2025-02-07 (bouncy-ball shorts failing in a strong market, EV-R-20250208-024-a); 2025-11-24: "different environment , different playbook provide better EV" (EV-R-20251125-010-a).
- **Governing principles:** KR-0100 to KR-0109 ([Market_Context.md](Market_Context.md)); KR-0701, KR-0703 ([No_Trade_Conditions.md](No_Trade_Conditions.md)); KR-1102, KR-1106, KR-1117, KR-1123, KR-1125 ([Strategy_Evolution.md](Strategy_Evolution.md)); KR-0129 (b).
- **Link type:** discretionary judgement; context-dependent.

### S2 · Candidate: tradability, daily thesis, news, grade (candidate stages 2 and 3 merged)

- **Required information, in the documented order:** (1) can he trade it: broker access, short availability, SSR, spread and liquidity, which set the size the name can carry (KR-0706, KR-0209, KR-0602, KR-0205); (2) the daily chart: trend, extension, day count, the prior bar, where the gap opens against daily support or resistance, room to the next daily level (KR-0110 to KR-0119); (3) today's news and relative volume, the test of "in play" (KR-0211, KR-0202); (4) the group leader and peers (KR-0228, KR-0229); (5) a grade (KR-0201).
- **Positive evidence:** a gap below daily support with nothing underneath (OGN, CC-001); a daily over-extended name that has turned, where he will "short every possible setup" (KR-0112); a real catalyst with a strong daily for breakout longs (KR-0213).
- **Negative evidence:** a gap onto daily support (ARVN, CC-001); "Daily chart no any support... the EV of capitulation is so low" (EV-R-20250212-011-a); "not very inplay, just grade C scalp" (EV-R-20250429-018-a); news that caps the move (CC-002, KR-0710).
- **Disqualifiers:** untradable: "i give up because Charles schwab ban" (EV-R-20250722-034-a); the wrong side of the daily: "如果唔係gap down, 或daily over extended up trend, 我唔會去搵bouncy ball breakdown" (if it is not a gap down or a daily over-extended uptrend, I won't look for a bouncy-ball breakdown) (EV-S-20251001-006-a); "no man land" (KR-0708).
- **Competing signals:** a strong daily against news or gap size (CC-002; KR-0215); capitulation with news (CON-120); strongest versus laggard (CON-126); a stock's own daily against an index shock (CON-104).
- **Uncertainty:** "in play" and the grade are judgement (KR-0202). Day 1 or Day 2 as the attack day is unresolved (CON-284, CON-081, CON-102).
- **Next observations:** premarket structure (S3) and the open (S4).
- **When waiting is the decision:** an empty premarket means waiting for live alerts: "if you watch my pre market watchlist, this day nothing interest me ... I keep waiting trade idea to alert me" (EV-R-20250402-005-a; KR-0224). A name on the wrong side is not even looked at (KR-0709).
- **Historical examples:** CC-001 OGN versus ARVN, 2025-05-01 ([OGN daily, IMG-6e229ce3d803](../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-f4542177ffc62a59.png): a gap below the April low on the heaviest volume on the chart; [ARVN daily, IMG-dff12fbb843b](../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-3358e23aeb4b633d.png): the gap stopped above the drawn 6.01 line). "OGN gap down below daily support and no support anymore" (EV-R-20250502-009-a); ARVN was the stated loss. CC-003 ENVX versus TDOC and VTRS (room); CC-024 KULR versus WRD (liquidity capped the size whatever the chart showed). In [Similar_Setups_Different_Outcomes.md](../03_Visual_Library/Comparative_Cases/Similar_Setups_Different_Outcomes.md) and [High_vs_Low_Conviction.md](../03_Visual_Library/Comparative_Cases/High_vs_Low_Conviction.md).
- **Governing principles:** KR-0200 to KR-0238 ([Stock_Selection.md](Stock_Selection.md)), especially KR-0200, KR-0201, KR-0202, KR-0204, KR-0209, KR-0211, KR-0219, KR-0706; KR-0110 to KR-0119 ([Market_Context.md](Market_Context.md)); KR-0709, KR-0710, KR-0711 ([No_Trade_Conditions.md](No_Trade_Conditions.md)); KR-1100, KR-1101; KR-0129 (a).
- **Link type:** access mandatory (KR-0706, HIGH); wrong side a disqualifier by default, with exceptions (KR-0709, HIGH); "daily > pre market" a preference (KR-0219); the news check a standing practice from 2025-06 (KR-0211); the grade discretionary.

### S3 · Session plan: levels, scenarios, alerts, targets (premarket part of 4, and 5)

- **Required information:** the daily and 15-minute levels from S2 (KR-0127), the premarket high and low and how price sits there (tight range, hold bid or ask, weakness near the low) (KR-0120, KR-0222, KR-0310), the scenario (‘if X, then Y’, KR-0813), the alert price and the named trigger (KR-0714, KR-0323), the target and the room to it (KR-0400, KR-0115).
- **Positive evidence:** the opening-drive checklist: "1 gap up/ down , break the daily Support and resistance 2 follow daily trend ... 3 pre market show weakness, can't make any bounce , and consolidation near day low 4 Short the pre market support breakdown" (APLS, EV-R-20240922-001-b); premarket names that move sideways are first choice because they have a premarket high to break (KR-0311).
- **Negative evidence:** premarket over-extension and a missing gap lower a candidate (KR-0223).
- **Disqualifiers:** no defined level (KR-0708); "no chart no trade" (EV-S-20250925-016-a; KR-0300, KR-0801).
- **Competing signals:** the premarket picture against the daily: the daily outranks it (KR-0219). In CC-001 the premarket confirmed the daily on both names.
- **Uncertainty:** charts show which levels he draws far more often than he explains the choice.
- **Next observations:** the open (S4).
- **When waiting is the decision:** the plan is a named trigger plus a price alert: "so I alert 2.50 for Second day Breakdown , Trend continuation" (EV-R-20240826-007-a; KR-0714).
- **Historical examples:** HIVE 2025-10-20: "pre market before open, give me 6.12 support" (EV-R-20251021-031-a; [HIVE 2-minute premarket, IMG-aeacb7811e53](../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-721bc1197118950f.png): a red line at about 6.12 under a small range; the status line reads 09:56 and 5.80, later than the last bar, so the image carries outcome information); QBTS: "8.7 area you can draw line in pre market ... so if open bounce to that area ... i would be interested in short" (EV-R-20250106-014-a).
- **Governing principles:** KR-0120, KR-0127 ([Market_Context.md](Market_Context.md)); KR-0221, KR-0222, KR-0223 ([Stock_Selection.md](Stock_Selection.md)); KR-0300, KR-0310, KR-0311, KR-0323 ([Entry_Logic.md](Entry_Logic.md)); KR-0400 to KR-0402 ([Exit_Logic.md](Exit_Logic.md)); KR-0708, KR-0714; KR-0813; KR-0903.
- **Link type:** a level is a strong default (KR-0708, MEDIUM); the written plan is practice; room to target is a preference.

### S4 · Live context: the open, relative strength, the index, time of day (intraday part of 4, and the fast index check from 1)

- **Required information:** how the open behaves against the plan (KR-0122), relative strength or weakness against peers and the index (KR-0229, KR-0107), the index itself when it moves hard (KR-0106), the time of day (the opening window, the 10:30 scan; KR-0123), live scanner alerts (KR-0226).
- **Positive evidence:** the open does what the daily thesis predicts, as in the RZLV case: "the pecfect picture daily capi + opening drive failed short" (EV-R-20250912-020-a).
- **Negative evidence:** "actually this opening range tell me fubo so strong!!! ... all dropping, and fubo just breakdown prior daily bar low, and it can't drop anymore?" (EV-R-20250109-011-a); SPY breaking its opening-range high argued against a short (KR-0106).
- **Disqualifiers:** price at the level not doing what the plan expects: the plan yields (KR-0308).
- **Competing signals:** the daily bias against the opening picture: the daily sets direction and room, the intraday grants permission and timing (KR-0126); index momentum against the stock's own structure (CON-021, CON-104).
- **Uncertainty:** no sit-out rule for the first minutes (KR-0715); how long to keep trading is unresolved (CON-040, CON-083).
- **Next observations:** structure forming at the level (S5).
- **When waiting is the decision:** let the open resolve the two-plan scenario (KR-0122); when a stock runs against his bias he sets an alert near the low and switches stocks (KR-0126).
- **Historical examples:** CC-017 FUBO, 2025-01-08 versus 2025-01-10 ([FUBO 2-minute, IMG-51ce659ecd45](../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-939bb3379b7939dd.png)), in [Reversals_Successful_vs_Failed.md](../03_Visual_Library/Comparative_Cases/Reversals_Successful_vs_Failed.md); AIIO found live from the gap list (EV-S-20250926-009-a); 2025-01-22, shorts timed on a SPY red bar because the stocks had "無乜盤睇" (little tape to read) (EV-R-20250123-029-a).
- **Governing principles:** KR-0106, KR-0107, KR-0108, KR-0122, KR-0123, KR-0126 ([Market_Context.md](Market_Context.md)); KR-0226, KR-0227, KR-0229 ([Stock_Selection.md](Stock_Selection.md)); KR-0308, KR-0312, KR-0314 ([Entry_Logic.md](Entry_Logic.md)); KR-0715; KR-0129 (b) and (c).
- **Link type:** context-dependent; the index is an optional timing filter or veto; relative strength is discretionary.

### S5 · Setup formation at the level (6, plus the pre-trigger part of 7)

- **Required information:** the setup family's own qualification (KR-0323, KR-0713): for a capitulation, price and volume about x2 and then the turn (KR-1110; CON-285); for a bouncy ball, a base of a few bars; for range-at-top, consolidation near the high; for a bounce short, a lower high after a turn; for a breakout, a level with stops above it.
- **Positive evidence:** climax x2 with a daily level under it (CC-019 BULL, CC-018); a shallow pullback after a failed break (CC-013); a retest that holds (CC-014).
- **Negative evidence:** no climax: "price 沒有super big green and green ... so I didn't short any capitulation" (PSKY, EV-R-20250814-016-a, EV-R-20250814-018-a); an over-extended leg into a round number (CC-015); "如果only intraday over extended , 我唔係太想lower high short" (if only intraday over-extended, I don't really want the lower-high short) (EV-R-20251008-053-a).
- **Disqualifiers:** too early (KR-0713), too late (KR-0712), chop at the level (KR-0705).
- **Competing signals:** anticipation against waiting (KR-0316; CON-141); ‘short every setup’ against Day-3 restraint (CON-286).
- **Uncertainty:** volume x2 is necessary but not sufficient (CON-285); labels overlap (CON-002 in [Setup_Taxonomy.md](Setup_Taxonomy.md)).
- **Next observations:** the trigger (S6).
- **When waiting is the decision:** "如果只打最best capitulation, 可以等到vol x2 之後先嘗試出手" (if I only play the best capitulations, I can wait for volume x2 before trying) (EV-R-20250718-028-a); too late: "no point for me to chase short in over extended trend" (EV-R-20250130-036-a); after a miss, the next structure on the same stock (KR-0720).
- **Historical examples:** CC-020 PSKY, the rejected capitulation short versus the taken turn short, 2025-08-13 ("ok , this time is short the breakdown", EV-R-20250814-029-a); CC-019 BULL versus UAMY; CC-006 CAN versus NAK; CC-021 OPEN. In [Taken_vs_Rejected.md](../03_Visual_Library/Comparative_Cases/Taken_vs_Rejected.md) and [Valid_vs_Invalid_Entries.md](../03_Visual_Library/Comparative_Cases/Valid_vs_Invalid_Entries.md). Setup-level conditions: [Setup_Encyclopedia.md](Setup_Encyclopedia.md).
- **Governing principles:** KR-0323, KR-0325 ([Entry_Logic.md](Entry_Logic.md)); KR-0705, KR-0712, KR-0713, KR-0717, KR-0720 ([No_Trade_Conditions.md](No_Trade_Conditions.md)); KR-1103, KR-1110, KR-1111, KR-1112 ([Strategy_Evolution.md](Strategy_Evolution.md)).
- **Link type:** strong default for the named setups (KR-0713, HIGH), with the anticipation exceptions of KR-0316.

### S6 · Trigger decision: trigger, stop, size and execution (7, 8 and 9 merged)

- **Required information:** the trigger event (level break, bar break, tape event or fill at the level; KR-0301); the trigger structure, which fixes the stop (KR-0608); the stop distance, which decides affordability (KR-0612, KR-0320); the grade, volume and tape, which set the size (KR-0600, KR-0624, KR-0304); liquidity, which caps it (KR-0602); fills and short restrictions (KR-0319).
- **Positive evidence:** "those opp you can play huge size with tape confimation" (EV-R-20250917-038-a); volume x2 for full-size capitulations (KR-0624).
- **Negative evidence:** "actually no tape here, i just short the break pre market 6.12 hoping the momentum come in ... also that's why I only short 5k" (HIVE, EV-R-20251021-031-a); "quite bad fill so i take profit very fast ... because if i risk the proper stop at high 118 , that risk me more than $1" (UPS, EV-R-20250131-015-a).
- **Disqualifiers:** the trigger has not printed (KR-0315); price away from the level: "the chart show $6 is the spot to short, not 6.2x 6.3x !" (ARVN, EV-R-20250502-021-a); a stretched move (KR-0317).
- **Competing signals:** tape against the bar break (KR-0302, CON-140); 1-minute against 2-minute trigger bars (KR-0303, CON-142); entering before the break (CON-141).
- **Uncertainty:** order types are rarely stated (KR-0318); size units ("5k", "7k") are never defined.
- **Next observations:** immediate follow-through (S7).
- **When waiting is the decision:** asked which of AIIO's many 1.95 hold-ask touches was the entry, he answered in the room: "after the breakout" (EV-S-20250924-015-a; KR-0315); with a wide spread he waits longer or trades smaller (KR-0707).
- **Historical examples:** CC-009 CPRI and CC-010 IONQ (the later entry on the turn was the better one), CC-007 RZLV versus CRML (trigger and location decided, not the daily thesis), in [Early_vs_Late_Entries.md](../03_Visual_Library/Comparative_Cases/Early_vs_Late_Entries.md); AIIO: "I long 9600 share 2.51 and risk 2.49" (EV-S-20250927-003-a).
- **Governing principles:** KR-0301 to KR-0322 and KR-0325 ([Entry_Logic.md](Entry_Logic.md)); KR-0600, KR-0602, KR-0603, KR-0604, KR-0607, KR-0608, KR-0612, KR-0624 ([Risk_Management.md](Risk_Management.md)); KR-0904.
- **Link type:** the trigger is a strong default (KR-0315, HIGH) with documented exceptions (KR-0316); the stop at the trigger structure is practice; size is discretionary inside a liquidity cap that he states as a condition for large size (KR-0602).

### S7 · Manage to exit: one running EV check (post-entry part of 7, 10 and 11 merged)

- **Required information:** immediate momentum (KR-0613); the bar stop or trail (KR-0611, KR-0408); the target named at S3 (KR-0400); the speed of the move (KR-0405); tape at levels (KR-0610); news and halts (KR-0413, KR-0414); a better opportunity elsewhere (KR-0411).
- **Positive evidence:** "Check vol spike or not, if yes -> EV of breakout increased -> use min bar low for holding position" (EV-R-20250607-016-a); a fresh trigger in the trade's favour is an add (KR-0614).
- **Negative evidence:** no momentum: cut (KR-0613); "when time go , and the stock still sitting there ... the EV go down a lot !" (EV-R-20241212-034-a); the target reached: "when price still 0.7 0.65 , -> the reward and prob still very high EV ... but when the price already in 0.55.." (CODX, EV-R-20251029-035-a).
- **Disqualifiers:** price, time or evidence invalidation, taken at once (KR-0410).
- **Competing signals:** hold winners on the bar stop against selling the first spike (KR-0416; CON-160); tape against bar for exits (CON-161).
- **Uncertainty:** no close-of-day rule (KR-0509); overnight holds are new and thin (KR-0510, KR-1123).
- **Next observations:** a re-entry or flip on the same stock (back to S5), or the review (S8).
- **When waiting is the decision:** inside a trade, the bar stop is the reason to keep holding ("this telling you : Hold it", KR-0416); after an exit, a re-entry waits for a fresh trigger (KR-0504, KR-0322).
- **Historical examples:** FUBO 2025-01-08: "the pullback only above 4.90 ... weak pullback ... then i try to long near the pullback low, and break $5 add more ... then hold and out some, until 2min bar break, then out all" (EV-R-20250109-022-a); QBTS 2024-12-12, the flip at the 4.20 hold ask (EV-R-20241213-021-a); HIVE: "too fast too dip, eat all near 5.8" (EV-R-20251021-031-a); CC-005 SMR, exit discipline, in [Similar_Setups_Different_Outcomes.md](../03_Visual_Library/Comparative_Cases/Similar_Setups_Different_Outcomes.md).
- **Governing principles:** KR-0400 to KR-0416 ([Exit_Logic.md](Exit_Logic.md)); KR-0500 to KR-0514 ([Trade_Management.md](Trade_Management.md)); KR-0610, KR-0611, KR-0613, KR-0614, KR-0616; KR-0905, KR-0906.
- **Link type:** invalidation exits are practice (KR-0410, HIGH); holding versus selling is discretionary and contradicted (KR-0416).

### S8 · Review and adaptation (12)

- **Required information:** a written review of the session, including misses (KR-0822, KR-0719); separate grades for the idea and the management (KR-0512); a skill-or-luck judgement (KR-0825); which setup is currently easiest (KR-1117).
- **What it produces:** changes to the playbook (S1), the scanners and watch scope (S2; KR-0238), the loss budget (S0; KR-0617) and habits (KR-0823).
- **Competing signals:** judging by process against choosing setups by what currently makes money (CON-022).
- **Uncertainty:** the reviews are also the main evidence base of this reconstruction, so their emphasis shapes it ([Discretionary_Reasoning.md](Discretionary_Reasoning.md), limits).
- **Historical examples:** "but anyway , idea A+. trade management C" (HIMS, 2025-02-25, EV-R-20250226-029-a); "just B- trade but result randomly good" (IONQ, 2024-11-18, EV-R-20241119-033-a); the PONY miss, "why this always i will miss ... because normally i only focus day 1 or day 2" (EV-R-20250507-024-a), which widened his watch scope (KR-0238).
- **Governing principles:** KR-0822, KR-0812, KR-0823, KR-0824, KR-0825 ([Psychology.md](Psychology.md)); KR-0512, KR-0513, KR-0514 ([Trade_Management.md](Trade_Management.md)); KR-0717, KR-0719 ([No_Trade_Conditions.md](No_Trade_Conditions.md)); KR-0238; KR-1117; KR-0907.
- **Link type:** practice.

### Where waiting is the documented decision

| Stage | What he waits for | Release condition | Evidence |
|---|---|---|---|
| S0 | rest; the next day | a fresh session within the loss budget | EV-R-20250521-008-a, EV-R-20251113-002-d |
| S1 | a market that suits the playbook | the setups stop failing; a new playbook | EV-R-20250208-024-a; KR-0701, KR-1123 |
| S2 | an intraday candidate | a Trade Ideas alert, the 10:30 scan | EV-R-20250402-005-a, EV-R-20250214-012-a |
| S2 | (none: the name is dropped) | the daily turns to the permitted side | EV-S-20251001-006-a |
| S3 | price at the planned level | the alert fires | EV-R-20240826-007-a |
| S4 | the open to resolve the scenario | the opening range breaks or holds | EV-R-20250109-011-a; KR-0122 |
| S5 | the structure | climax x2, base, lower high | EV-R-20250718-028-a |
| S5 | the next structure after a miss | a new base or range on the same stock | EV-R-20241024-021-a |
| S6 | the trigger | the break prints | EV-S-20250924-015-a |
| S7 | the bar stop | the stop breaks or the target fills | EV-R-20250607-016-a |

## Principles

These principles cover order, precedence and interaction between stages. Principles that govern a single stage are cited above, not repeated.

### KR-0900 · The evidence supports nine stages in four layers, with loops
- **Statement:** Oliver's documented decisions run through nine stages: a session layer (S0 trader state and loss budget, S1 regime and playbook), a candidate layer (S2 candidate, S3 session plan), a trade layer (S4 live context, S5 setup formation, S6 trigger decision, S7 manage to exit) and a review layer (S8). The partial sequences he wrote on separate dates follow this order: "1 Find Easy and In play stock to trade" as his first rule; "daily > pre market"; the APLS checklist from a gap through daily support to premarket weakness to the premarket-support break; the breakout chain "meet resistacne, set alert -> wait consolidation near top -> breakout long -> Check vol spike or not ... -> use min bar low for holding position"; AIIO's "gap up stock in trade idea ... flat line ... then i check the tape ... then become my main watch"; and the "max stop" row set before the open.
- **Type:** discretionary judgement (framework finding)
- **Classification:** INFERRED · **Confidence:** MEDIUM — each partial sequence is explicit and they agree with each other; the full chain is the researcher's assembly, and the support is retrospective.
- **Applies when:** reading any documented trade or pass; **Does not apply / limits:** anticipation entries (KR-0316) and index-led entries (CON-021) skip S5; the discovered route enters at S4 (KR-0901).
- **Evidence:** EV-R-20241010-001-a, EV-R-20240922-001-b, EV-R-20250607-016-a, EV-S-20250926-009-a, EV-R-20250805-005-a, EV-R-20250130-013-a, EV-R-20250501-006-a, EV-R-20250305-006-a · **Charts:** IMG-a987131049d2, IMG-b07c81557104
- **Counterexamples / exceptions:** EV-R-20250507-008-a (a short "far before the breakdown" on SPY momentum, skipping S5); EV-R-20250603-003-a (the day's trades came from Trade Ideas alerts, not the plan).
- **Support timing:** decision-time accounts 0, after the fact 8, posted live 1, on 8 dates · **Period:** 2024-09-20 to 2025-09-26

### KR-0901 · Two routes into a trade: planned top-down, or discovered live and checked against the daily afterwards
- **Statement:** On the planned route a name passes S2 and S3 before the open. On the discovered route it first appears at S4, from a live scanner alert, the 10:30 scan or the gap list, and the tradability, daily and grade checks of S2 come after the alert. He credits whole days to the second route: "today my winning not from pre market ... from 即市trade idea capitulation call out" (2025-09-23); a C-grade premarket on 2025-06-02 was rescued because "trade idea feed me good opp ... one is buru breakout, one is smmt capitulation". The daily check still applies on this route: two A+ capitulations were ranked "BULL EV >>>> DVLT consider the daily", and on HIMS he traced misjudging a well-priced short, covered early, to skipping it: "可能因為我無留意daily chart ... 下個support 係20 ... make me think wrong EV" (maybe because I did not watch the daily chart ... the next support is 20).
- **Type:** practice (structural finding)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — the discovered route is stated on four dates; that the daily check follows the alert rests on two cases.
- **Applies when:** a thin premarket list, strong intraday runners, capitulation alerts; **Does not apply / limits:** whether the full S2 check is done on every alert is UNKNOWN; the speed of the route leaves little time for S3.
- **Evidence:** EV-R-20240916-002-a, EV-R-20250402-005-a, EV-R-20250603-002-a, EV-R-20250603-003-a, EV-R-20250603-004-a, EV-S-20250923-009-a, EV-R-20250214-012-a, EV-R-20251009-002-a, EV-R-20241106-025-a · **Charts:** IMG-67d2bd6e7b9e
- **Counterexamples / exceptions:** none found; searched Oliver's messages for reviews that credit intraday alerts and for alert trades taken without any daily reference.
- **Support timing:** decision-time accounts 1, after the fact 8, posted live 1, on 7 dates · **Period:** 2024-09-13 to 2025-10-08

### KR-0902 · Before the market read: the trader's state and the day's loss budget
- **Statement:** A stage that the candidate list lacks comes first and stays active all day. Before the open he sets a loss budget from the expected quality of the day ("if boring day, nothing interest me, then risk adjust max stop C ... 200 -400"; "i will say max stop =A" when many strong names are listed), and his own state changes size and aggression: tired days, losing streaks ("size down 到得返500股", sized down to only 500 shares), premarket self-talk that following the plan is a successful day. During the session the budget ends trading: "control my drawdown 1.5k->500 then i trun off my computer early". It changes how much and how often he trades, not which side.
- **Type:** practice (added stage)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — each element is stated in his words; placing it above S1 is the researcher's, and documented losses exceed the cap (CON-042).
- **Applies when:** sessions from 2025-04-29 (the max-stop row, visible on five dates); the state responses from 2024-10; **Does not apply / limits:** caps are breached (CON-042); size after losses is disputed (CON-062).
- **Evidence:** EV-R-20250501-003-a, EV-R-20250501-006-a, EV-R-20250521-008-a, EV-R-20241022-002-a, EV-R-20250307-004-a, EV-R-20251113-002-d · **Charts:** IMG-b07c81557104
- **Counterexamples / exceptions:** EV-R-20250614-004-a (the first of three losing days ran on to 11:30 after he was already down at 10:30); CON-042.
- **Support timing:** decision-time accounts 1, after the fact 5, posted live 0, on 5 dates · **Period:** 2024-10-21 to 2025-11-12

### KR-0903 · Key levels are produced at three stages, not found at one
- **Statement:** Levels come from the daily and 15-minute charts at S2 (a gap that breaks daily support; a drawn daily line), from the premarket at S3 ("8.7 area you can draw line in pre market"; "pre market before open, give me 6.12 support") and from live structure at S5 ("meet resistacne, set alert -> wait consolidation near top"). The plan collects them, and a stock between levels is ignored ("if they stay in no man land , than just ignore them"). When the level and the live selling disagree, the level decides where to act: "the chart show $6 is the spot to short, not 6.2x 6.3x !".
- **Type:** practice (structural finding)
- **Classification:** INFERRED · **Confidence:** MEDIUM — each source of levels is explicit; the three-stage structure is the researcher's.
- **Applies when:** any level-based entry; **Does not apply / limits:** how he chooses among several nearby levels is rarely explained.
- **Evidence:** EV-R-20240922-001-b, EV-R-20250106-014-a, EV-R-20251021-031-a, EV-R-20250502-021-a, EV-R-20250607-016-a, EV-R-20241010-001-c · **Charts:** IMG-aeacb7811e53, IMG-dff12fbb843b
- **Counterexamples / exceptions:** none found; searched entries without a named level. Tape reading at a daily support without a minute chart (KR-0300) still uses a level.
- **Support timing:** decision-time accounts 2, after the fact 4, posted live 0, on 6 dates · **Period:** 2024-09-20 to 2025-10-20

### KR-0904 · Risk is weighed at four points in the chain
- **Statement:** The candidate list has one risk stage; the evidence shows four. (1) S0, the day's loss budget. (2) S2, liquidity caps the size a name can carry: "開始打大左後, 一定要先留意liq" (once trading big, first watch liquidity), written after a 1.2k first-minute loss; a size limit can change the grade itself: "this is A+ long trade, because the sizing will not limited by SSR mode". (3) S6, the stop distance at the trigger decides whether the entry is affordable: "if i risk the proper stop at high 118 , that risk me more than $1", so he took a fast profit. (4) S7, the EV question is asked again as the trade runs: "ask every trade, how far it can go by how much prob"; "when time go , and the stock still sitting there ... the EV go down a lot !".
- **Type:** practice (structural finding)
- **Classification:** INFERRED · **Confidence:** MEDIUM — each point is explicit on its own date; the four-point structure is the researcher's.
- **Applies when:** any trade; **Does not apply / limits:** no fixed risk per trade is documented (KR-0604); realised losses can exceed the planned stop in fast or laggy conditions (KR-0619).
- **Evidence:** EV-R-20250501-006-a, EV-R-20250305-002-a, EV-R-20251030-015-a, EV-R-20250131-015-a, EV-R-20241122-022-a, EV-R-20241212-034-a · **Charts:** IMG-c6eda1960a33
- **Counterexamples / exceptions:** none found that place risk in a single stage; searched the risk and entry principles for a stated pre-trade risk step separate from the trigger.
- **Support timing:** decision-time accounts 1, after the fact 5, posted live 0, on 6 dates · **Period:** 2024-11-21 to 2025-10-29

### KR-0905 · Management and exit are one loop; the target is set before entry and the stop at the trigger
- **Statement:** Exit information is decided at three points. The target and the room to it are named before entry ("when i watch it, the ema 10 $4 dollar away which is good for me to define good capi target"); the stop comes from the trigger structure at S6; and in S7 one running check decides hold, add, reduce or exit together: "use min bar low for holding position"; "then hold and out some, until 2min bar break, then out all"; "too fast too dip, eat all near 5.8"; at CODX the trade was "still very high EV" at 0.70-0.65 and not at 0.55. Candidate stages 10 and 11 are one stage in execution.
- **Type:** practice (structural finding)
- **Classification:** INFERRED · **Confidence:** MEDIUM — each element is explicit; which exit rule governs a given winner is unresolved (KR-0416, CON-160).
- **Applies when:** any open position; **Does not apply / limits:** in review he grades entry and management separately (KR-0512), so the two are apart in evaluation though joined in execution.
- **Evidence:** EV-R-20250402-011-a, EV-R-20250607-016-a, EV-R-20250109-022-a, EV-R-20251021-031-a, EV-R-20241212-034-a, EV-R-20251029-035-a · **Charts:** IMG-1af37e0fbabd
- **Counterexamples / exceptions:** none found of an exit plan made only after entry; the early swing cover on CYPH (KR-1123) is an overnight case outside this loop.
- **Support timing:** decision-time accounts 3, after the fact 3, posted live 0, on 6 dates · **Period:** 2024-12-11 to 2025-10-28

### KR-0906 · The chain loops: after an exit or a miss, the next decision returns to setup formation on the same stock
- **Statement:** An exit does not end the chain while the thesis survives. FUBO: "first try to break $5 long ... fail then stop ... then it is important to observe how it pullback", followed by the re-entry on the weak pullback. QBTS: a short under the 4.20 hold ask became "when attacking 4.20, I help to attack also". UPS: "breakdown pre market low short, 去到上一日support 反手" (at the previous day's support, flip). After a miss: "即使missed $2 ... 可以上去range 底or breakout range 時long" (even if you missed $2, go long at the range bottom or the range breakout). The loop goes back to S2 instead (drop the stock, or trade it smaller) when the stock fails its own strongest signal: "SFIX ... tape 超弱, seller 超強, 都都係fail, 會令到我直接放棄睇呢隻股票, 或之後打會打細D" (the tape was super weak and the sellers super strong and it still failed; that makes me give up on the stock or trade it smaller). It should end when breaks keep failing (KR-0505).
- **Type:** practice (structural finding)
- **Classification:** INFERRED · **Confidence:** MEDIUM — re-entries and flips are explicit on many dates (KR-0504, KR-0506); where the loop returns is the researcher's reading.
- **Applies when:** the thesis survives an exit or a miss; **Does not apply / limits:** short-side constraints limit adds and re-entries on shorts (KR-0507).
- **Evidence:** EV-R-20250109-019-a, EV-R-20250109-022-a, EV-R-20241213-021-a, EV-R-20250201-003-a, EV-R-20241024-021-a, EV-R-20240926-007-a, EV-R-20250329-022-a · **Charts:** IMG-1af37e0fbabd, IMG-cfbd261f81b7, IMG-431e60655446
- **Counterexamples / exceptions:** EV-R-20250329-022-a (WOLF: "i did short every breakdown, but almost every breakdown with some kind of failness..", a loop that ran on without the stop condition of KR-0505).
- **Support timing:** decision-time accounts 4, after the fact 3, posted live 0, on 6 dates · **Period:** 2024-09-25 to 2025-03-28

### KR-0907 · Review feeds the next session: playbook, scanners and loss budget
- **Statement:** S8 is the input to S0 to S2, not a closing step. "比起review 咩trade 賺錢, 我覺得更有效的是留意現在什麼setup 最易賺錢" (rather than reviewing which trades made money, it is more effective to watch which setup currently makes money most easily) sets the S1 menu; "Adapt the Market is Fucking important" changed his side after bouncy-ball shorts failed; misses changed his S2 tools (the 10:30 strong-stock scan; PONY: "why this always i will miss ... because normally i only focus day 1 or day 2"); and the split grade "idea A+. trade management C" names what to practise.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — feedback is stated on five dates from 2025-02 to 2025-05; which stage each change feeds is the researcher's mapping.
- **Applies when:** after each session; **Does not apply / limits:** some remedies did not take hold (KR-0514), which limits the loop rather than contradicting it.
- **Evidence:** EV-R-20250305-006-a, EV-R-20250214-012-a, EV-R-20250507-024-a, EV-R-20250208-024-a, EV-R-20250226-029-a · **Charts:** IMG-5bf9d65341b3
- **Counterexamples / exceptions:** none found; searched reviews for lessons that changed nothing in the following sessions beyond those in KR-0514.
- **Support timing:** decision-time accounts 0, after the fact 5, posted live 0, on 5 dates · **Period:** 2025-02-07 to 2025-05-06

### KR-0908 · Waiting is a documented output at every stage, and each wait names what ends it
- **Statement:** Waiting is not one rule at the entry. It appears at each stage with a release condition: rest after a tired or losing day (S0); a strong market removing one side (S1); "I keep waiting trade idea to alert me" on an empty premarket, and not looking at names on the wrong side of the daily (S2); "no man land" names ignored and "I alert 2.50 for Second day Breakdown" (S3); the open deciding between two plans (S4); "可以等到vol x2 之後先嘗試出手" (one can wait for volume x2 before trying, if playing only the best capitulations) and "no point for me to chase short in over extended trend" (S5); "after the breakout" (S6); and, after a miss, the next range or breakout on the same stock.
- **Type:** practice (structural finding)
- **Classification:** EXPLICIT · **Confidence:** HIGH — each wait is in his words, four of them in records coded as before or during the decision; the mapping of waits to stages is the researcher's.
- **Applies when:** any stage; **Does not apply / limits:** anticipation entries (KR-0316) shorten the wait at S5 and S6.
- **Evidence:** EV-R-20250521-008-a, EV-R-20250402-005-a, EV-S-20251001-006-a, EV-R-20241010-001-c, EV-R-20240826-007-a, EV-R-20250109-011-a, EV-R-20250718-028-a, EV-R-20250130-036-a, EV-S-20250924-015-a, EV-R-20241024-021-a · **Charts:** IMG-17ce22a7e756
- **Counterexamples / exceptions:** the "big picture" chases on CRML and BITF, which he calls FOMO mistakes (EV-R-20251016-014-a, EV-R-20251016-020-a).
- **Support timing:** decision-time accounts 4, after the fact 6, posted live 2, on 10 dates · **Period:** 2024-08-23 to 2025-09-30

### KR-0909 · Few links act as gates: access to the stock, a permitted side, a level, the setup's own trigger and the day's loss budget
- **Statement:** Five links act as gates, with unequal force. Only lost access (a broker ban, no borrow) is shown removing the trade every time; the other four are defaults with documented exceptions: tradability ("i give up because Charles schwab ban"); the side the daily permits ("我唔會去搵bouncy ball breakdown" unless there is a gap down or a daily over-extended uptrend); a chart level ("no chart no trade"; "no man land ... just ignore them"); the setup's own qualification and trigger ("可以等到vol x2", said of playing only the "最best capitulation"; "after the breakout"); and the day's loss budget ("max stop C ... 200 -400"). The rest (the daily over the premarket, room to target, the kind of news, the index, tape, volume, the grade, the exit style) works as a preference or a size dial, or is discretionary.
- **Type:** mandatory condition for access; default conditions for the other four links (chain summary)
- **Classification:** INFERRED · **Confidence:** MEDIUM — each link is explicit; that no other link is mandatory rests on the absence of contrary statements in the principles reviewed.
- **Applies when:** checking whether a documented pass was forced or chosen; **Does not apply / limits:** every gate except access has a documented exception or breach (below).
- **Evidence:** EV-R-20250722-034-a, EV-S-20251001-006-a, EV-S-20250925-016-a, EV-R-20241010-001-c, EV-R-20250718-028-a, EV-S-20250924-015-a, EV-R-20250501-006-a
- **Counterexamples / exceptions:** EV-R-20250507-008-a (an entry before the trigger on index momentum); KR-0316 (anticipation variants); CON-042 (losses above the cap); an untradable chart is still graded on its own terms (KR-0706).
- **Support timing:** decision-time accounts 0, after the fact 7, posted live 2, on 7 dates · **Period:** 2024-10-09 to 2025-09-30

## Contradictions

Setup-level and stage-level contradictions already recorded elsewhere are cited in the stage sections (for example CON-104, CON-141, CON-160, CON-285, CON-286). The four below concern the hierarchy itself.

### CON-020 · ‘Pick the right stock first’ versus ‘the daily first’
- **Position A:** selection is rule 1: "1 Find Easy and In play stock to trade" (2024-10-09, EV-R-20241010-001-a); KR-0200.
- **Position B:** the daily decides first: "daily > pre market" (2025-08-04, EV-R-20250805-005-a); a student told to "study more daily chart" because Oliver would not look for a bouncy-ball breakdown without a gap down or a daily over-extended uptrend (2025-09-30, EV-S-20251001-006-a).
- **Possible explanation:** they are one stage. He names both in one sentence, posted before the open on 2025-01-30: "this big picture and choosing the right stock is the key" (EV-R-20250130-013-a). The daily set-up is the main criterion of the "right stock", with tradability (checked first, KR-0706) and "in play" as the others. The disagreement is with the candidate hierarchy, which separates them, not inside his method.
- **Status:** EXPLAINED.

### CON-021 · ‘Context is not the trigger’ versus index-timed entries
- **Position A:** on the panic day of 2025-04-07, with the index as "the key factor", "i just wait the 2 min bar high break and long and risk 2 min bar low" (EV-R-20250408-009-a); KR-0128.
- **Position B:** on 2025-01-21 he shorted only once "spy 真係出red bar 似要跌" (SPY really printed a red bar that looked like falling), because the stocks had little tape to read (EV-R-20250123-029-a); on 2025-05-06: "i keep watching the spy dropping huge ... i short very very earily and expect to breakdown ... so i got huge size ... this is the moment, far before the breakdown" (EV-R-20250507-008-a).
- **Possible explanation:** the index can stand in for the stock's own tape as confirmation (KR-0306); on 2025-05-06 it replaced the stock's trigger, which is an anticipation variant (KR-0316). He graded the 2025-05-06 entries neither as a mistake nor as a rule, so whether index momentum alone is an accepted trigger is unknown.
- **Status:** OPEN.
- **Later evidence:** leans to one side (A: index picks focus, the stock's own break triggers). SPY breaking down on intraday and daily charts tells him to look for stock breakdowns to chase. The marked entries still sit on each stock's own line breaks. One session, written afterwards. EV-R-20260213-009-a, EV-R-20260213-002-a

### CON-022 · Judge the process, not the money, versus choose the setup that currently makes money
- **Position A:** "this pre market I just told myself : I don't need to make money ... follow plan= successful day" (2025-03-06, EV-R-20250307-004-a); KR-0812.
- **Position B:** "比起review 咩trade 賺錢, 我覺得更有效的是留意現在什麼setup 最易賺錢" (rather than reviewing which trades made money, watch which setup currently makes money most easily) (2025-03-04, EV-R-20250305-006-a).
- **Possible explanation:** two levels of review. A single decision is judged by process and keeps its grade whatever the result (KR-1004 in [Discretionary_Reasoning.md](Discretionary_Reasoning.md)); the S1 playbook menu is chosen by which setups currently work, which is outcome information about the regime. Position B itself rejects reviewing trades by their P&L.
- **Status:** EXPLAINED.

### CON-023 · A premarket plan versus ‘the premarket cannot tell which stock will run’
- **Position A:** a pre-open watchlist with levels, alerts, grades and scenarios (KR-0221, KR-0311): "8.7 area you can draw line in pre market ... so if open bounce to that area ... i would be interested in short" (EV-R-20250106-014-a).
- **Position B:** "其實有時pre market 無, 但即市都會有好多" (sometimes there is nothing premarket, but plenty appears intraday) (2024-09-13, EV-R-20240916-002-a); strong runners cannot be picked from the premarket (KR-0121); "today my winning not from pre market" (2025-09-23, EV-S-20250923-009-a).
- **Possible explanation:** the two routes of KR-0901. The plan serves gappers and daily set-ups; strong intraday runners and capitulations are found live and checked afterwards.
- **Status:** EXPLAINED.

## Open questions and evidence gaps

- **Stability of the order over time.** Most partial sequences date from 2025; the 2024 material has fewer worked chains. Whether the order held before 2025 rests mainly on the APLS checklist (2024-09-20) and the 2024-10-09 rule list.
- **The S2 check on the discovered route.** How much of the tradability, daily and news check happens before a fast alert entry is UNKNOWN (KR-0901).
- **The index as a trigger** (CON-021).
- **S0 against A+ setups after losses** (CON-062 in [Psychology.md](Psychology.md)); losses above the stated cap (CON-042).
- **Calendar conditions.** No documented decisions for holidays, half days or macro-release days (KR-0704).
- **The four-stage market model** of 2025-10-23 was read in the original screenshot after the freeze (IMG-5d1f064ec92f; KR-1117, KR-1121). It names playbooks for two phases only, and the later months do not mention it, so it does not restructure S1. Escalation ESC-TB-R-2025-10-b-03 concerns the dating of that post.
- **Overnight holds** (2025-11) add a branch to S7 that is too thin to model (KR-1123, CON-082).
- **Validation.** The hierarchy has not been tested on unseen sessions; that is the holdout step in `06_Validation/Holdout_Evaluation.md`.

<!-- later-evidence:start topic -->
## Later evidence (December 2025 to June 2026)

The rules above were frozen on evidence up to 30 November 2025. They were compared with the later months through the 60 master rules ([Holdout_Rule_Check.md](../06_Validation/Holdout_Rule_Check.md)); a rule that is not listed here gained nothing new. New rules: [Later_Evidence.md](Later_Evidence.md), [Support_After_a_Fall.md](Support_After_a_Fall.md).

| Rules here | What the later months add | Source |
|---|---|---|
| KR-0909 | **Through KR-0002.** Being able to watch a name acts as a further near-gate: he does not enter what he cannot watch unless the odds are high, and then smaller (late January). | EV-R-20260424-012-a, EV-R-20260110-008-a, EV-R-20251218-017-a, EV-R-20260317-021-a |
| KR-0902 | **Through KR-0010.** The row now reads 'Risk today: B' rather than 'max stop'. No amount, stopping use or link to losses is shown. | EV-S-20260205-003-a |
| KR-0903 | **Through KR-0036.** A measured-move area, or sheer extension in a range-bound name, can also locate an entry without a chart level. | EV-R-20260107-011-a, EV-R-20260130-008-a, EV-R-20260306-010-a, EV-R-20260113-032-a |
| KR-0905 | **Through KR-0070.** Fix the potential reward before entry and manage against it. EV falls near the target when the trailing stop is far; far from target it justifies holding. | EV-S-20251220-008-a, EV-S-20251220-009-a, EV-S-20260319-062-a, EV-R-20260113-043-a |

Contradictions logged here, by June 2026: CON-021 leans to one side. Each block above has the details.
<!-- later-evidence:end topic -->

## Related documents

- [Discretionary_Reasoning.md](Discretionary_Reasoning.md): precedence in conflicts, reasoning chains, grading, limits.
- [Market_Context.md](Market_Context.md), [Stock_Selection.md](Stock_Selection.md), [Entry_Logic.md](Entry_Logic.md), [Exit_Logic.md](Exit_Logic.md), [Trade_Management.md](Trade_Management.md), [Risk_Management.md](Risk_Management.md), [No_Trade_Conditions.md](No_Trade_Conditions.md), [Psychology.md](Psychology.md), [Strategy_Evolution.md](Strategy_Evolution.md)
- [Setup_Encyclopedia.md](Setup_Encyclopedia.md), [Setup_Taxonomy.md](Setup_Taxonomy.md)
- [Comparative Cases](../03_Visual_Library/Comparative_Cases/README.md)
- [RESEARCH_SCHEMA.md](../00_Control/RESEARCH_SCHEMA.md)
