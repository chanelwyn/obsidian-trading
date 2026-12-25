---
title: Assistant decision framework
type: assistant
status: draft
version: 1.1
phase: 8
generated_by: knowledge-architect
holdout_status: includes_holdout
tags: [oliver-research, assistant]
---
# Decision framework (machine form)

A short form of [Decision_Hierarchy.md](../02_Methodology/Decision_Hierarchy.md) and the [Master Rulebook](../02_Methodology/Master_Rulebook.md). It records a documented method. It is not advice.

## How to run it

- Run S0 to S8 in order. A live alert may enter at S4; then go back and check S2 (KR-0001, KR-0031).
- Give each stage one status: `pass`, `fail`, `unknown` or `not_applicable`. `unknown` is never `pass`.
- A **gate** removes a trade. A **dial** changes size or grade (KR-0002). Only lost access is shown removing a trade every time. The other gates are defaults with documented exceptions.
- After an exit or a miss, go back to S5 while the thesis holds. Go back to S2 if the stock fails its own best signal (KR-0001).
- ‘Later’ means evidence from December 2025 to June 2026. See [Holdout_Rule_Check.md](../06_Validation/Holdout_Rule_Check.md).
- Trade IDs open in [Historical_Examples.jsonl](Historical_Examples.jsonl). A case shows what was done. It does not show how often it works.

## Precedence in conflicts (KR-0003)

| Conflict | What wins | Rule or record |
|---|---|---|
| Good chart, stock cannot be traded or filled | Tradability | KR-0022 |
| Good intraday picture against daily place or room | The daily: pass, smaller or lower grade | KR-0024, KR-0025 |
| Strong daily view, no intraday trigger | The trigger. Daily alone is a documented failure | KR-0055; TRD-20251015-CRML-01 |
| Plan against live price at the level | Live price. The plan yields, sometimes flips at a level | KR-0040, KR-0075 |
| News or gap size against a valid intraday setup | The news | KR-0028; TRD-20251110-ZONE-01 |
| Index shock against the stock's own daily | Its relation to the index | KR-0041, CON-104 |
| Very strong open drive against a bigger-picture bias | Later: the open drive may win. Open | CON-402 |
| Tape, volume or index against a valid trigger | Size changes, not side | KR-0061 |
| Regime against a one-sided daily state | Not documented | Master Rulebook, open question 12 |

## S0 · Own state and the day's loss budget

- **Required:** recent results, tiredness, the day's opportunity grade, loss budget and how much is used, platform state.
- **Positive:** many strong names and a fresh trader: a larger budget (‘max stop A’) (KR-0010, KR-0018).
- **Negative:** boring day, tiredness, losing streak: smaller size, easy trades only (KR-0011).
- **Disqualifiers (gate):** budget used (KR-0010, from 29 April 2025); sharp drawdown from the day's peak, or nothing worth trading by about 10:30 ET (KR-0012, a practice with exceptions).
- **Competing signals:** an A+ setup after losses. Keep size or cut it: not resolved (CON-043, CON-062).
- **Uncertain:** losses above the stated cap are documented (CON-042). Later evidence barely shows the budget (one sheet with a risk grade).
- **Next observation:** how many candidates are worth it (S1, S2).
- **Examples:** TRD-20241021-LUMN-01 (thin day, sized down); TRD-20251112-PSNY-01 (same review: stopped early to hold the drawdown).
- **Counterexample:** TRD-20250612-GME-02 (losing days where he traded on past his own marks).

## S1 · Regime and playbook

- **Required:** how today's gappers and movers behave, which setups have been failing, earnings cycle, hot themes, index trend, short-sale limits.
- **Positive:** the setups on the menu are working now (KR-0015, KR-0017).
- **Negative:** a strong market where short bounces fail; dull weeks (KR-0019).
- **Disqualifiers:** a strong one-way regime removes a direction, not the day (KR-0019).
- **Competing signals:** own bias against the market's behaviour. The behaviour wins (KR-0015).
- **Uncertain:** no indicator defines a regime. The side mix moves over time (KR-0016).
- **Next observation:** the candidate list; which setups worked in the last sessions.
- **Examples:** TRD-20250207-ELF-01 (long in a strong market); TRD-20250220-HIMS-01 (bounce long after an index drop).
- **Counterexample:** TRD-20250207-SMR-01 (a lower-high short noted as possibly good in that same strong market, needing more study).

## S2 · Candidate: tradability, daily, news, grade

- **Required, in this order:** borrow, broker, short-sale restriction, spread, liquidity; daily chart (trend, extension, day count, prior bar, gap against daily levels, room); news and relative volume; group leader; grade.
- **Positive:** gap through a daily level with room beyond (KR-0025); over-extended name that has turned (KR-0026); fresh news with a strong daily for breakout longs (KR-0028).
- **Negative:** gap onto a daily level that holds; not in play (KR-0021); news that caps the move.
- **Disqualifiers (gate):** cannot borrow or fill (KR-0022); wrong side of the daily for the setups he names (KR-0024); liquidity too thin for the size (KR-0023).
- **Competing signals:** daily over premarket (KR-0024); news over a valid intraday picture (KR-0028).
- **Uncertain:** ‘in play’ and the grade are judgement. Day 1 or Day 2 as the attack day (CON-005, still open later).
- **Next observation:** premarket structure.
- **Examples:** TRD-20250501-OGN-01 (gap below all support, win); TRD-20250501-ARVN-01 (gap stopped above support, loss).
- **Counterexample:** TRD-20250108-FUBO-03 (long on the day the prior daily low had broken).

## S3 · Session plan: levels, scenario, alert, target

- **Required:** daily and 15-minute levels, premarket high, low and shape, ‘if X then Y’, alert price, named trigger, target and room (KR-0035, KR-0038).
- **Positive:** premarket weak and tight at its low under a lost daily level, or tight under its high (KR-0037).
- **Negative:** premarket already stretched; no gap for an opening drive.
- **Disqualifiers (gate):** no defined level; price between levels (KR-0036).
- **Competing signals:** premarket against daily: the daily wins. Later: plan both sides when unclear (KR-0035; CON-402).
- **Uncertain:** how he picks among nearby levels.
- **Next observation:** the open.
- **Examples:** TRD-20251020-HIVE-01 (premarket support as trigger); TRD-20250102-QBTS-01 (level drawn before the open).
- **Counterexample:** TRD-20250602-SMMT-01 (weak premarket list; the trade came from a live alert).

## S4 · Live context: open, relative strength, index, time

- **Required:** the open against the plan, strength against peers and index, hard index moves, time of day, scanner alerts.
- **Positive:** the open does what the daily thesis predicts (KR-0040).
- **Negative:** strength where weakness was expected, or the reverse.
- **Disqualifiers:** price at the level refuses the plan: the plan yields (KR-0040).
- **Competing signals:** index against the stock's own structure. Later lean: the index picks the focus, the stock's own break triggers (CON-021, thin).
- **Uncertain:** no sit-out rule for the first minutes; when to stop (CON-040, CON-083; later leans to no fixed end).
- **Next observation:** whether the setup's structure forms at the level.
- **Examples:** TRD-20250108-FUBO-01 (short dropped as the open showed strength); TRD-20250506-RGTI-01 (early short on a falling index).
- **Counterexample:** TRD-20251015-CRML-01 (daily view overrode the open; he called it his worst trade).

## S5 · Setup formation at the level

- **Required:** the family's own qualification (KR-0046). Capitulation: acceleration and about double volume, then a turn (KR-0047). Bouncy ball and range at top: a tight base. Bounce short: run-up, crash, resistance. ANTI: climax, big pullback, low-volume lower high.
- **Positive:** climax into a daily level; shallow base; retest that holds.
- **Negative:** no climax; stretched leg into a level; only intraday over-extension.
- **Disqualifiers:** too early; too late (KR-0048); chop at the level.
- **Competing signals:** anticipate or wait: waiting is the default (CON-141, still open). Short every setup or stop on Day 3 (CON-286). At a held daily support: buy the turn or wait and short the base (CON-420); small bars at the low can break either way (CON-422). Both open.
- **Uncertain:** double volume is needed for full size but not enough (CON-285). Later he also bought without it (CON-401, CON-421).
- **Next observation:** the trigger.
- **Examples:** TRD-20250813-PSKY-02 (capitulation short rejected); TRD-20250813-PSKY-03 (short after the turn).
- **Counterexample:** TRD-20250122-RXRX-01 (shorted with too little capitulation, as a lesser setup).

## S6 · Trigger, stop, size, execution

- **Required:** trigger event, structure that sets the stop, stop distance, grade, volume and tape, liquidity, fills (KR-0055 to KR-0063).
- **Positive:** level break with tape or volume behind it (KR-0061).
- **Negative:** no tape; late or bad fill (KR-0062); stop too far for the size (KR-0059).
- **Disqualifiers:** trigger not printed (default, KR-0055); stretched move (KR-0048).
- **Competing signals:** wait or enter early (KR-0056, CON-141); 1-minute or 2-minute bar (CON-041, CON-142, open).
- **Uncertain:** size units are never defined. The assistant gives no order size.
- **Next observation:** follow-through at once.
- **Examples:** TRD-20250924-AIIO-02 (long after the break of a held ask); TRD-20251020-HIVE-01 (no tape, small size).
- **Counterexample:** TRD-20250103-SES-03 (short built inside the base before the break).

## S7 · Manage and exit

- **Required:** momentum, bar stop, target from S3, speed, tape at levels, news and halts.
- **Positive:** follow-through; a fresh trigger in favour allows an add (KR-0063).
- **Negative:** no momentum; stall; target reached (KR-0070).
- **Disqualifiers:** invalidation is acted on at once (KR-0071).
- **Competing signals:** hold on the bar stop or bank the spike (KR-0073, CON-160). Later: the remaining reward decides; far from target hold, near it take (CON-160, CON-250; KR-1328).
- **Uncertain:** overnight holds (KR-0077). Later starter lots with no hard stop exist (CON-400); do not present this as the rule.
- **Next observation:** a new base or trigger (back to S5), or the review.
- **Examples:** TRD-20250108-FUBO-03 (trailed, out on a 2-minute bar break); TRD-20241211-QUBT-01 (remainder stopped at the broken level).
- **Counterexample:** TRD-20250714-CAN-01 (out early, the trend ran on).

## S8 · Review

- **Required:** what was known before; each decision; misses and passes; idea grade and management grade; skill or luck (KR-0085 to KR-0089).
- **Positive:** followed the plan.
- **Negative:** named errors: not holding, overtrading, chasing, size over liquidity, stubborn bias, under-sizing the best (KR-0089).
- **Disqualifiers:** none. The result never changes the grade of a decision (KR-0005, KR-0086).
- **Competing signals:** judge by process, yet choose the playbook by what works now (CON-022, explained: two levels of review).
- **Uncertain:** most reviews are the only source for the decision itself.
- **Next observation:** which change the next session needs (KR-0088).
- **Examples:** TRD-20250225-HIMS-01 (idea A+, management C); TRD-20241118-IONQ-01 (grade B-, result lucky; it is not stated that he took it).
- **Counterexample:** no trade shows a grade changed by its result. The tension is a statement, not a trade (CON-022).
