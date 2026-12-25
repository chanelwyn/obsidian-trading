---
title: Exceptions and Contradictions
type: methodology
status: final
version: 1.0
phase: 5
task_id: P5-EXC
generated_by: methodology-researcher
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, methodology]
---
# Exceptions and Contradictions

## Purpose and scope

This document audits the contradictions logged during Phase 5 and the exceptions attached to the principles. It covers:

1. a register of all 103 logged contradiction blocks (CON-001 to CON-287, in 30 documents) plus three found in this review (CON-300 to CON-302), each linked to the block in its source document;
2. a cross-cutting analysis: duplicates, what explains the contradictions, which open ones matter most for decisions, and whether each EXPLAINED status holds;
3. a catalogue of documented exceptions to principles, by theme;
4. verdicts on the 12 interpretive escalations still OPEN for the methodology researcher;
5. the open questions that remain, ranked by decision impact, for Phase 6.

Training material only (US Eastern trading date before 2025-12-01). The contradiction blocks stay where they are; this document links to them and records verdicts without editing other documents. Every escalation verdict and every new contradiction was checked in the original messages (`show.py`); one screenshot was viewed directly (IMG-5d1f064ec92f), and the other images named below are cited through their chart records. This is research into a documented method, not advice.

## Summary

**Which state this page shows.** Statuses and counts here are those of the Phase 5 review, before the audit, the unseen months and the later corrections. The present state of every contradiction, with the open questions that remain, is in the [contradiction report](../06_Validation/Contradiction_Report.md).

- The register holds 106 entries: the 103 logged blocks and three new ones. 59 are EXPLAINED and 47 OPEN. The new ones are CON-300 (premarket selection, EXPLAINED), CON-301 (size on dull days, OPEN) and CON-302 (fatigue, OPEN).
- 40 entries restate 15 tensions logged in more than one document. The Day 1 versus Day 2 question appears five times, holding versus selling the first spike four times, and the 1- versus 2-minute bar three times. The register therefore holds about 81 distinct tensions.
- Primary explanation types: setup or context difference 33, unexplained 24, different meaning of the same word 14, Oliver's own stated exception 12, evolution 10, execution gap 7, market regime 3, data error 3. ‘Execution gap’ was added to the brief's list. It covers cases where the rule stands and Oliver himself calls his behaviour the deviation.
- All 12 reconciliations that Oliver states himself hold up. Three verdicts were reopened on audit: CON-043, CON-103 and CON-122. Four of the 59 EXPLAINED verdicts rest on thin evidence: CON-140, CON-217, CON-230 and CON-261. Later setup tests have answered two OPEN taxonomy entries, CON-002 (by CON-200) and CON-004 (by CON-206).
- 20 OPEN entries have high decision impact. They reduce to five questions: when to bank a winner and when to hold it; when to enter before the trigger; Day 1 or Day 2 after a daily turn; the 1- or 2-minute bar; and which x2 volume bar marks the capitulation.
- The exceptions catalogue lists 58 documented exceptions touching 68 principles. Oliver states 49 of them himself (fully or in part); behaviour or researcher reading carries the other 9. Breaches he calls mistakes are listed separately: they are not exceptions.
- Of the 12 OPEN escalations, 9 are RESOLVED and 3 UNRESOLVED: the origin of the student template, the unit and optimum of the float-to-price ratio, and the NNOX session date.
- KR-1200 records how the documented contradictions get reconciled: the setup family, the daily state and day count, the regime, size or grade, the date, and whether Oliver calls the behaviour a mistake. KR-1201 defines his letter grades: they measure how big and how long a trade can be played, not its P&L.

## 1. Contradiction register

Legend:

- **Explanation type.** The primary type comes first, and "+" adds a secondary one.
  - *regime*: market regime.
  - *setup/context*: a setup or context difference.
  - *evolution*: change over time.
  - *word meaning*: the same word used in different senses.
  - *Oliver's exception*: Oliver states the separating condition himself.
  - *execution gap*: the rule stands, and Oliver's behaviour (or a later hindsight review) is the deviation, usually labelled a mistake by him.
  - *data error*: an extraction or labelling error, or a claim the data cannot test.
  - *unexplained*: no reconciliation fits the evidence.
- **Impact.** *High*: the answer changes a common decision (entry timing, stop, exit, which day to attack, whether to take a capitulation). *Medium*: it changes a narrower decision or the size. *Low*: naming, taxonomy or a single case.
- **Group.** The duplicate or cluster code (section 2.1); "-" means no group.
- **Status check.** My verdict on the logged status. "ok" means justified; reasons for the others are in section 2.4.

| ID | Tension (short) | Source | Status | Explanation type | Impact | Group | Status check |
|---|---|---|---|---|---|---|---|
| CON-001 | "Back side" direction: turn down or turn up | [Setup_Taxonomy](Setup_Taxonomy.md#con-001--backside-direction) | EXPLAINED | word meaning | low | D6 | ok |
| CON-002 | Daily over-extended vs daily capitulation (naming) | [Setup_Taxonomy](Setup_Taxonomy.md#con-002--daily-over-extended-vs-daily-capitulation) | OPEN | word meaning | low | D7 | superseded by CON-200 |
| CON-003 | "Dip buy": with-trend pullback or capitulation variant | [Setup_Taxonomy](Setup_Taxonomy.md#con-003--dip-buy) | EXPLAINED | setup/context | medium | D12 | ok (in part) |
| CON-004 | Capitulation short: short the top or wait for the turn | [Setup_Taxonomy](Setup_Taxonomy.md#con-004--capitulation-short-timing) | OPEN | setup/context | high | D8 | answered by CON-206 |
| CON-005 | Daily turn: Day 1 or Day 2 as the attack day | [Setup_Taxonomy](Setup_Taxonomy.md#con-005--daily-turn-timing) | OPEN | unexplained | high | D5 | ok |
| CON-006 | ANTI label on the RR Day-3 short vs the ANTI precondition | [Setup_Taxonomy](Setup_Taxonomy.md#con-006--anti-label-on-rr-2025-09-25-day-3-short-in-an-over-extended-down-move-ev-r-20250925-023-a-ev-r-20250925-057-a-ev-r-20250926-019-a-trd-20250925-rr-01-loss-vs-anti-precondition-ev-r-20250122-027-a-ev-r-20251008-046-a-explained-olivers-own-lesson) | EXPLAINED | Oliver's exception | medium | D11 | ok; live post supports the setup-name reading |
| CON-040 | Session length: stop around 10:30 or keep trading | [Risk_Management](Risk_Management.md#con-040--how-long-to-trade-stop-around-1030-or-keep-trading) | OPEN | setup/context + evolution | medium | D1 | ok |
| CON-041 | Trailing stop: 1-minute or 2-minute bar | [Risk_Management](Risk_Management.md#con-041--trailing-stop-timeframe-1-minute-or-2-minute-bar) | OPEN | unexplained | high | D2 | ok |
| CON-042 | Stated daily loss caps vs larger documented losses | [Risk_Management](Risk_Management.md#con-042--stated-daily-loss-caps-versus-documented-losses-above-them) | OPEN | unexplained | high | - | ok (compliance untestable) |
| CON-043 | After losses: size down, or keep A+ size | [Risk_Management](Risk_Management.md#con-043--reduce-size-after-losses-or-keep-a-size-regardless-of-recent-losses) | OPEN | setup/context | medium | D3 | reopened on audit; same tension as CON-062 |
| CON-044 | ‘Hold part on the bar stop’ vs full early exits | [Risk_Management](Risk_Management.md#con-044--hold-part-on-the-bar-stop-versus-full-early-exits) | EXPLAINED | execution gap | high | D4 | ok for exits he calls mistakes |
| CON-060 | Trading hours: ‘trade longer’ vs ‘stop at 10:30’ | [Psychology](Psychology.md#con-060--trading-hours-trade-longer-vs-stop-at-1030) | EXPLAINED | Oliver's exception + evolution | medium | D1 | ok for the opportunity rule; clock default open |
| CON-061 | "Don't chase" vs planned "chase short fast" | [Psychology](Psychology.md#con-061--dont-chase-vs-chase-short-fast-as-a-planned-high-ev-play) | EXPLAINED | word meaning | high | D15 | ok |
| CON-062 | Sizing down after losses: endorsed vs criticised | [Psychology](Psychology.md#con-062--sizing-down-after-losses-endorsed-vs-criticised) | OPEN | unexplained | medium | D3 | ok |
| CON-063 | "Money is not important" vs P&L shortfall criticism | [Psychology](Psychology.md#con-063--money-is-not-important-vs-criticism-of-pl-shortfall) | EXPLAINED | word meaning | low | - | ok |
| CON-080 | Daily over-extended: outside, central, then "don't know how" | [Strategy_Evolution](Strategy_Evolution.md#con-080--daily-over-extended-outside-my-playbook-then-central-then-dont-know-how-to-handle) | EXPLAINED | evolution + setup/context | medium | D7 | ok |
| CON-081 | Day 1 or Day 2 attack (2024-12 vs 2025-09) | [Strategy_Evolution](Strategy_Evolution.md#con-081--day-1-or-day-2-as-the-attack-day-across-2024-12-and-2025-09) | OPEN | unexplained | high | D5 | duplicate of CON-005 |
| CON-082 | Swing: "I don't know how" vs overnight holds | [Strategy_Evolution](Strategy_Evolution.md#con-082--swing-trading-i-dont-know-how-2025-08-versus-overnight-holds-as-a-playbook-2025-11) | OPEN | evolution | medium | D14 | ok |
| CON-083 | Trading window: end at 10:30 or trade to 1:30 | [Strategy_Evolution](Strategy_Evolution.md#con-083--trading-window-end-at-1030-or-trade-to-130) | OPEN | setup/context | medium | D1 | duplicate of CON-040 |
| CON-084 | Bar-low stop: 1-minute or 2-minute | [Strategy_Evolution](Strategy_Evolution.md#con-084--bar-low-stop-1-minute-or-2-minute) | OPEN | unexplained | high | D2 | duplicate of CON-041 |
| CON-085 | Capitulation-short checklist vs ‘I cannot short the top’ | [Strategy_Evolution](Strategy_Evolution.md#con-085--capitulation-short-a-checklist-in-2025-01-and-2025-07-i-cannot-short-the-top-in-2025-10) | OPEN | evolution + regime | medium | D8 | sub-question answered: checklist is short side |
| CON-086 | "Back side": four different markers over time | [Strategy_Evolution](Strategy_Evolution.md#con-086--back-side-intraday-lower-highs-a-2-minute-breakout-a-daily-prior-bar-low-break-or-the-first-big-red-bar) | OPEN | word meaning | medium | D6 | same term EXPLAINED as CON-103 |
| CON-087 | "Short every breakdown" vs restraint | [Strategy_Evolution](Strategy_Evolution.md#con-087--short-every-breakdown-versus-restraint-on-stretched-or-random-stocks) | EXPLAINED | setup/context | high | D11 | ok |
| CON-100 | Bouncy-ball shorts, Feb 2025: failing vs perfect example | [Market_Context](Market_Context.md#con-100--bouncy-ball-shorts-in-february-2025-failing-versus-perfect-example) | EXPLAINED | regime | medium | - | ok |
| CON-101 | Gap-down breakdowns: "don't trade" vs "short every" | [Market_Context](Market_Context.md#con-101--breakdown-shorts-on-gap-down-names-dont-trade-the-breakdown-versus-short-every-possible-breakdown) | EXPLAINED | setup/context | high | D11 | ok |
| CON-102 | Day 1 or Day 2 after a daily turn | [Market_Context](Market_Context.md#con-102--day-1-or-day-2-which-is-the-attack-day-after-a-daily-turn) | OPEN | unexplained | high | D5 | duplicate of CON-005 |
| CON-103 | "Back side": prior-bar-low break or intraday lower highs | [Market_Context](Market_Context.md#con-103--back-side-a-prior-bar-low-break-or-intraday-lower-highs) | OPEN | setup/context | medium | D6 | reopened on audit; same term as CON-086 |
| CON-104 | After an index drop: buy the bounce or short early | [Market_Context](Market_Context.md#con-104--after-an-index-drop-buy-the-bounce-or-short-early) | EXPLAINED | setup/context | medium | - | ok |
| CON-120 | Capitulation with news: avoid or trade | [Stock_Selection](Stock_Selection.md#con-120--capitulation-with-news-avoid-or-trade) | OPEN | setup/context + unexplained | high | D10 | ok |
| CON-121 | "Real news catalyst" vs no-news candidates | [Stock_Selection](Stock_Selection.md#con-121--a-real-news-catalyst-versus-no-news-candidates) | EXPLAINED | setup/context | medium | D10 | ok |
| CON-122 | Holding up while peers fall: short or long | [Stock_Selection](Stock_Selection.md#con-122--holding-up-while-peers-fall-short-or-long) | OPEN | setup/context + evolution | medium | - | reopened on audit; Position A predates his front-side lesson |
| CON-123 | Short bias vs long preference | [Stock_Selection](Stock_Selection.md#con-123--short-bias-versus-long-preference) | EXPLAINED | evolution | medium | D13 | ok |
| CON-124 | Low-float names: rare, main earner, refocus | [Stock_Selection](Stock_Selection.md#con-124--low-float-names-rarely-then-the-main-earner-then-a-refocus) | EXPLAINED | evolution | medium | D13 | ok |
| CON-125 | ‘Can avoid’ high-priced stocks vs trades in them | [Stock_Selection](Stock_Selection.md#con-125--can-avoid-high-priced-stocks-versus-trades-in-them) | EXPLAINED | word meaning | low | - | ok |
| CON-126 | Strongest in the group vs the laggard | [Stock_Selection](Stock_Selection.md#con-126--strongest-in-the-group-versus-the-laggard) | OPEN | unexplained | low | - | ok |
| CON-127 | Offering gap-downs: bounce or continuation | [Stock_Selection](Stock_Selection.md#con-127--offering-gap-downs-bounce-or-continuation) | OPEN | unexplained | medium | D10 | ok |
| CON-140 | Tape as prerequisite vs bar break as substitute | [Entry_Logic](Entry_Logic.md#con-140--tape-as-a-prerequisite-versus-the-bar-break-as-a-substitute) | EXPLAINED | setup/context | medium | - | weak: no statement draws the line |
| CON-141 | Wait for the break vs enter before it | [Entry_Logic](Entry_Logic.md#con-141--wait-for-the-break-versus-enter-before-it) | OPEN | unexplained | high | D16 | ok |
| CON-142 | 1-minute or 2-minute trigger bar | [Entry_Logic](Entry_Logic.md#con-142--a-1-minute-or-a-2-minute-trigger-bar) | OPEN | unexplained | high | D2 | duplicate of CON-041 |
| CON-160 | Hold on the bar stop vs sell the first spike | [Exit_Logic](Exit_Logic.md#con-160--hold-winners-on-the-bar-stop-versus-sell-the-first-spike-cross-setup) | OPEN | execution gap + unexplained | high | D4 | ok |
| CON-161 | ‘No tape for exit’ vs tape exits at levels | [Exit_Logic](Exit_Logic.md#con-161--you-dont-need-to-watch-tape-for-exit-versus-tape-exits-at-levels) | OPEN | setup/context | medium | D4 | ok |
| CON-162 | Momentum-loss exit vs bar stop on capitulation longs | [Exit_Logic](Exit_Logic.md#con-162--momentum-loss-exit-versus-let-the-bar-stop-decide-on-capitulation-longs-october-2025) | EXPLAINED | execution gap | medium | D4 | ok |
| CON-163 | Scaling out vs "every run down i cut size" | [Trade_Management](Trade_Management.md#con-163--scaling-out-endorsed-versus-every-run-down-i-cut-size) | EXPLAINED | setup/context | medium | D4 | ok |
| CON-164 | "Short every breakdown" vs ‘should not short again’ | [Trade_Management](Trade_Management.md#con-164--short-every-breakdown-while-the-bias-holds-versus-really-should-not-short-again) | EXPLAINED | setup/context | high | D11 | ok |
| CON-180 | Thin days: protect vs look around and trade | [No_Trade_Conditions](No_Trade_Conditions.md#con-180--thin-days-be-patient-protect-versus-look-around-and-trade-something) | EXPLAINED | evolution | medium | D3 | ok (residue: switching on dull days) |
| CON-181 | No chase vs regret over one-way moves | [No_Trade_Conditions](No_Trade_Conditions.md#con-181--no-chase-versus-regret-over-one-way-moves-that-never-bounce) | OPEN | unexplained | medium | D15 | ok |
| CON-182 | ‘Set an alert and move on’ vs ‘don't give up on it’ | [No_Trade_Conditions](No_Trade_Conditions.md#con-182--set-an-alert-and-move-on-versus-dont-give-up-on-it) | EXPLAINED | Oliver's exception | medium | - | ok |
| CON-200 | Over-extended vs capitulation (tests CON-002) | [SET-CAPITULATION](Setups/SET-CAPITULATION.md#con-200--over-extended-versus-capitulation-tests-taxonomy-con-002) | EXPLAINED | word meaning | medium | D7 | ok |
| CON-201 | How often capitulations occur | [SET-CAPITULATION](Setups/SET-CAPITULATION.md#con-201--how-often-capitulations-occur) | EXPLAINED | regime | low | - | ok |
| CON-202 | Volume x2: strict or relative | [SET-CAPITULATION](Setups/SET-CAPITULATION.md#con-202--volume-x2-strict-requirement-or-relative-judgement) | EXPLAINED | Oliver's exception | high | D9 | ok |
| CON-203 | First x2 bar vs ‘real capitulation volume comes later’ | [SET-CAPITULATION](Setups/SET-CAPITULATION.md#con-203--volume-x2-as-the-entry-signal-versus-the-real-capitulation-volume-comes-later) | OPEN | unexplained | high | D9 | duplicate of CON-285 |
| CON-204 | "No news" must-have vs the HUMA news-gap win | [SET-CAPITULATION](Setups/SET-CAPITULATION.md#con-204--no-news-as-a-must-versus-a-winning-capitulation-long-on-a-news-gap) | OPEN | unexplained | high | D10 | duplicate of CON-120 |
| CON-205 | Quick EMA/VWAP targets vs holding for more | [SET-CAPITULATION](Setups/SET-CAPITULATION.md#con-205--quick-emavwap-targets-versus-holding-for-more) | OPEN | setup/context + execution gap | high | D4 | ok |
| CON-206 | Short the top vs wait for the turn (tests CON-004) | [SET-CAPITULATION-SHORT](Setups/SET-CAPITULATION-SHORT.md#con-206--short-the-top-versus-wait-for-the-turn-tests-taxonomy-con-004) | EXPLAINED | setup/context | high | D8 | ok |
| CON-207 | Capitulation-short label on a bounce into resistance | [SET-CAPITULATION-SHORT](Setups/SET-CAPITULATION-SHORT.md#con-207--capitulation-short-label-on-a-fast-bounce-into-resistance) | OPEN | word meaning | low | D8 | ok |
| CON-208 | Buy the exact bottom vs wait for the right side of the V | [SET-CAPITULATION-LONG](Setups/SET-CAPITULATION-LONG.md#con-208--buy-the-exact-bottom-versus-wait-for-the-right-side-of-the-v) | OPEN | setup/context + unexplained | high | D16 | ok |
| CON-212 | CRML Day-1 attack vs stated Day-2 preference | [SET-DAILY-OVEREXTENDED-TURN](Setups/SET-DAILY-OVEREXTENDED-TURN.md#con-212--day-1-attack-on-crml-versus-the-stated-day-2-preference-three-weeks-earlier) | OPEN | unexplained | high | D5 | duplicate of CON-005 |
| CON-213 | First prior-bar-low break "so bearish" vs days that held | [SET-DAILY-OVEREXTENDED-TURN](Setups/SET-DAILY-OVEREXTENDED-TURN.md#con-213--the-first-break-of-the-prior-bar-low-is-the-day-so-bearish-versus-first-break-days-that-did-not-fall) | EXPLAINED | Oliver's exception | high | - | ok |
| CON-214 | ‘Easiest setup now’ vs ‘don't know how to handle them’ | [SET-DAILY-OVEREXTENDED-TURN](Setups/SET-DAILY-OVEREXTENDED-TURN.md#con-214--easiest-setup-now-versus-i-dont-really-know-how-to-handle-them) | EXPLAINED | regime + setup/context | medium | D7 | ok |
| CON-215 | "Anti" as setup name vs title on losing trades | [SET-ANTI](Setups/SET-ANTI.md#con-215--anti-as-a-setup-name-versus-anti-as-a-title-on-losing-trades) | OPEN | word meaning | low | D11 | ok (UAA title untestable) |
| CON-216 | ‘Spot 1 is ideal’ vs entries at spots 2-3 | [SET-ANTI](Setups/SET-ANTI.md#con-216--spot-1-is-ideal-versus-his-own-entries-at-spots-2-3-and-on-the-breakdown) | EXPLAINED | execution gap | low | - | ok |
| CON-217 | ‘I rarely play lower-high shorts’ vs documented ones | [SET-BOUNCE-SHORT](Setups/SET-BOUNCE-SHORT.md#con-217--i-rarely-play-lower-high-shorts-versus-a-run-of-documented-ones) | EXPLAINED | word meaning | low | - | weak denominator |
| CON-218 | Two keys (run-up, crash) vs earlier resistance shorts | [SET-BOUNCE-SHORT](Setups/SET-BOUNCE-SHORT.md#con-218--the-two-keys-big-up-move-then-a-crash-versus-earlier-resistance-shorts-without-them) | EXPLAINED | evolution | medium | - | ok |
| CON-219 | Bounce shorts after the turn vs ‘don't short Day 3’ | [SET-BOUNCE-SHORT](Setups/SET-BOUNCE-SHORT.md#con-219--bounce-short-in-the-days-after-the-turn-versus-dont-short-day-3-same-session) | EXPLAINED | Oliver's exception | medium | D11 | ok |
| CON-220 | UAMY: no capitulation vs a 123 low long | [SET-REVERSAL-PATTERN](Setups/SET-REVERSAL-PATTERN.md#con-220--uamy-2025-10-21-dont-rush-in-without-capitulation-versus-a-123-low-long-on-the-same-stock) | EXPLAINED | setup/context | low | - | ok |
| CON-221 | ROKU: double top best vs short every breakdown | [SET-REVERSAL-PATTERN](Setups/SET-REVERSAL-PATTERN.md#con-221--roku-2024-10-31-double-top-called-best-versus-short-every-breakdown-in-practice) | EXPLAINED | execution gap | low | D11 | ok |
| CON-224 | Failed bouncy ball: ‘not necessarily long’ vs MBOT long | [SET-BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md#con-224--a-failed-bouncy-ball-not-necessarily-a-long-versus-a-long-taken-because-bouncy-balls-were-failing) | EXPLAINED | setup/context | medium | - | ok (one case) |
| CON-225 | "Bouncy ball" long at a low vs "price rejection" | [SET-BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md#con-225--bouncy-ball-at-a-low-on-a-long-versus-not-bouncy-ball-price-rejection) | OPEN | word meaning + data error | low | - | ok |
| CON-226 | Hold rules vs repeated quick exits (bouncy ball) | [SET-BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md#con-226--hold-rules-versus-repeated-quick-exits) | EXPLAINED | execution gap | high | D4 | ok |
| CON-227 | "Fresh day" play vs day-2 bouncy balls | [SET-BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md#con-227--a-fresh-day-play-versus-day-2-bouncy-balls) | EXPLAINED | word meaning | low | - | ok |
| CON-228 | Extracted trade directions conflict with the source | [SET-BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md#con-228--extracted-trade-directions-that-conflict-with-the-original-text-or-chart) | OPEN | data error | low | - | corrected after the freeze |
| CON-229 | Gap down qualifies the short vs ‘can't blindly short’ | [SET-BOUNCY-BALL-SHORT](Setups/SET-BOUNCY-BALL-SHORT.md#con-229--a-gap-down-qualifies-the-short-versus-cant-blindly-short-gap-down-bouncy-ball-stock) | EXPLAINED | Oliver's exception | medium | D11 | ok |
| CON-230 | Wait for the base vs chase the break | [SET-BOUNCY-BALL-SHORT](Setups/SET-BOUNCY-BALL-SHORT.md#con-230--wait-for-the-base-versus-chase-the-break) | EXPLAINED | setup/context | medium | D15 | weak: one case each way |
| CON-231 | Entry on the break vs inside the base | [SET-BOUNCY-BALL-SHORT](Setups/SET-BOUNCY-BALL-SHORT.md#con-231--entry-on-the-break-versus-inside-the-base) | EXPLAINED | setup/context | medium | D16 | ok |
| CON-236 | "Short every possible break" vs a base after a stretched drop | [SET-BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md#con-236--short-every-possible-break-versus-waiting-for-a-base-after-a-stretched-drop) | EXPLAINED | setup/context | high | D11 | ok |
| CON-237 | ‘Breakdown higher win rate’ vs failed breakdowns | [SET-BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md#con-237--short-breakdown-higher-win-rate-versus-a-record-of-failed-breakdowns) | OPEN | data error | medium | D11 | ok (claim untestable) |
| CON-238 | Bar-high stop vs hold until the level is reclaimed | [SET-BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md#con-238--stop-on-the-bar-high-versus-holding-until-the-level-is-reclaimed) | EXPLAINED | Oliver's exception | medium | - | ok |
| CON-239 | Short the confirmed break vs before the break | [SET-BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md#con-239--short-the-confirmed-break-versus-short-before-the-break) | EXPLAINED | setup/context | medium | D16 | ok (one date) |
| CON-240 | Volume at the break: confirmation or warning | [SET-BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md#con-240--volume-at-the-break-confirmation-or-warning) | EXPLAINED | Oliver's exception | medium | - | ok |
| CON-241 | Repeated day-low breaks: continuation or bottom | [SET-DAY-LOW-BREAKDOWN](Setups/SET-DAY-LOW-BREAKDOWN.md#con-241--repeated-day-low-breaks-continuation-or-bottom) | EXPLAINED | Oliver's exception | medium | D11 | ok |
| CON-248 | SMB consolidation breakout: ‘not my playbook’ vs adopted | [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md#con-248--smb-consolidation-breakout-not-in-my-playbook-vs-adopted-the-same-day) | EXPLAINED | evolution | low | - | ok |
| CON-249 | No breakout long on gap-up runners vs QBTS 2024-12-10 | [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md#con-249--no-breakout-long-on-gap-up-daily-runners-vs-qbts-2024-12-10) | OPEN | unexplained | medium | D15 | ok |
| CON-250 | "Hold it" with the bar low vs selling the first spike | [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md#con-250--hold-it-with-the-bar-low-vs-selling-into-the-first-spike) | OPEN | execution gap + unexplained | high | D4 | duplicate of CON-160 |
| CON-251 | Chase long accepted vs rejected | [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md#con-251--chase-long-accepted-vs-rejected) | EXPLAINED | setup/context | medium | D15 | ok |
| CON-252 | Volume on the break: required vs EV booster | [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md#con-252--volume-on-the-break-required-vs-a-booster-of-expected-value) | EXPLAINED | Oliver's exception | medium | - | ok |
| CON-253 | Low float: breakout only vs breakout or dip | [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md#con-253--low-float-plays-lances-breakout-not-pullback-vs-olivers-breakout-or-dip-rarely-play-vs-main-earner) | EXPLAINED | evolution | low | D13 | ok |
| CON-254 | Preferred late form vs his early finish | [SET-RANGE-AT-TOP-BREAKOUT](Setups/SET-RANGE-AT-TOP-BREAKOUT.md#con-254--the-preferred-late-form-vs-his-early-finish) | OPEN | unexplained | medium | D1 | ok |
| CON-255 | How shallow the base must be | [SET-RANGE-AT-TOP-BREAKOUT](Setups/SET-RANGE-AT-TOP-BREAKOUT.md#con-255--how-shallow-the-base-must-be) | EXPLAINED | setup/context | low | - | ok |
| CON-256 | Low float sideways at the top vs DRUG $5 break | [SET-RANGE-AT-TOP-BREAKOUT](Setups/SET-RANGE-AT-TOP-BREAKOUT.md#con-256--a-low-float-sideways-at-the-top-勝算好高-vs-drugs-5-break-not-easy) | EXPLAINED | setup/context | low | - | ok |
| CON-260 | "Dip buy" re-test of CON-003 | [SET-PULLBACK-LONG](Setups/SET-PULLBACK-LONG.md#con-260--dip-buy-pullback-in-an-uptrend-or-a-capitulation-variation-re-test-of-taxonomy-con-003) | EXPLAINED | setup/context | medium | D12 | ok |
| CON-261 | Up-trend requirement vs the LAES dip long | [SET-PULLBACK-LONG](Setups/SET-PULLBACK-LONG.md#con-261--up-trend-requirement-versus-the-laes-dip-long-under-a-faded-daily) | EXPLAINED | setup/context | medium | D12 | weak: one case, chart not re-measured |
| CON-262 | "Fast pullback" vs "weak pullback" | [SET-PULLBACK-LONG](Setups/SET-PULLBACK-LONG.md#con-262--fast-pullback-versus-weak-pullback) | EXPLAINED | word meaning | medium | D12 | ok |
| CON-263 | Day-trade exits vs holding a multi-day breakout | [SET-MULTIDAY-BREAKOUT](Setups/SET-MULTIDAY-BREAKOUT.md#con-263--day-trade-exits-versus-holding-the-multi-day-breakout-as-a-swing) | OPEN | evolution | medium | D14 | ok |
| CON-272 | Opening drive: taught classic vs ‘normally I miss it’ | [SET-OPENING-DRIVE](Setups/SET-OPENING-DRIVE.md#con-272--opening-drive-leg-a-taught-classic-vs-normally-i-will-miss-this-opening-drive-leg) | EXPLAINED | setup/context | low | - | ok |
| CON-273 | Crash gap-downs: drive hard to guess vs Tier 1 likely | [SET-OPENING-DRIVE](Setups/SET-OPENING-DRIVE.md#con-273--crash-gap-downs-the-drive-is-hard-to-guess-vs-the-tier-1-gap-makes-it-more-likely) | OPEN | unexplained | medium | D10 | ok |
| CON-274 | Drive into premarket resistance: short (HIMS) vs long (ZONE) | [SET-OPENING-DRIVE-FAILED](Setups/SET-OPENING-DRIVE-FAILED.md#con-274--the-drive-into-premarket-resistance-easy-play-short-hims-vs-should-long-zone) | EXPLAINED | Oliver's exception | medium | D10 | ok |
| CON-275 | Which plan is ‘the best case lance really like’ | [SET-OPENING-DRIVE-FAILED](Setups/SET-OPENING-DRIVE-FAILED.md#con-275--which-daily-capitulation-plan-is-the-best-case-lance-really-like) | OPEN | data error | low | - | ok |
| CON-276 | Opening-range breakdown: named setup vs any support break | [SET-OPENING-RANGE-BREAK](Setups/SET-OPENING-RANGE-BREAK.md#con-276--opening-range-breakdown-a-named-a-setup-vs-actually-just-short-every-intraday-support-breakdown) | EXPLAINED | word meaning | low | - | ok |
| CON-277 | Range scalps: low-grade fallback vs income | [SET-RANGE-SCALP](Setups/SET-RANGE-SCALP.md#con-277--range-scalps-a-low-grade-fallback-vs-a-deliberate-source-of-income) | OPEN | unexplained | medium | D1 | ok |
| CON-284 | ‘I earn on Day 2’ vs a strong Day-1 bias | [Comparative_Cases](../03_Visual_Library/Comparative_Cases/README.md#con-284--i-earn-on-day-2-versus-a-very-strong-first-day-turn-bias) | OPEN | unexplained | high | D5 | duplicate of CON-005 |
| CON-285 | ‘Wait for vol x2’ vs a loss on vol x2 | [Comparative_Cases](../03_Visual_Library/Comparative_Cases/README.md#con-285--wait-for-volume-x2-versus-a-loss-taken-on-volume-x2) | OPEN | unexplained | high | D9 | ok |
| CON-286 | ‘Short every setup’ vs ‘don't chase Day 3’ | [Comparative_Cases](../03_Visual_Library/Comparative_Cases/README.md#con-286--short-every-setup-versus-dont-chase-shorting-in-day-3) | OPEN | unexplained | high | D11 | boundary of the CON-087 cluster |
| CON-287 | Capitulation short praised vs called idiotic | [Comparative_Cases](../03_Visual_Library/Comparative_Cases/README.md#con-287--a-capitulation-short-praised-versus-a-capitulation-short-called-idiotic) | EXPLAINED | setup/context | medium | D8 | ok |
| CON-300 | Premarket price action as a selector vs ‘premarket cannot tell’ | [this document](#con-300--premarket-price-action-selects-the-names-versus-premarket-cannot-tell-which-will-run) | EXPLAINED | setup/context + regime | medium | - | new |
| CON-301 | ‘Go smaller when there is no opportunity’ vs sizing up scalps | [this document](#con-301--go-smaller-when-there-is-no-opportunity-versus-the-beauty-of-sizing-up-three-days-later) | OPEN | unexplained | medium | D3 | new |
| CON-302 | Fatigue: stop trading vs "be professional" | [this document](#con-302--tired-or-unwilling-stop-trading-or-be-professional) | OPEN | unexplained + evolution | medium | D1 | new |

## 2. Cross-cutting analysis

### 2.1 Duplicates and clusters

"Strict" entries record the same tension with overlapping evidence. "Related" entries share the question but differ in setup or evidence.

| Group | Tension | Strict entries | Related entries | Consolidated reading |
|---|---|---|---|---|
| D1 | Session length and when to stop | CON-040 (OPEN), CON-060 (EXPLAINED), CON-083 (OPEN) | CON-254, CON-277, CON-302 | Oliver's own rule (2024-11-15): session length follows the opportunity set. He criticises his habit of trading on when it is not worth it ("唔好炒就炒到US time 11:30 -12:00", trading until 11:30-12:00 US time when he should not trade) while finishing early on the rarer good days (EV-R-20241116-004-a). The clock default after the July 2025 experiment to trade until 1:30 (EV-R-20250714-012-a) is not stated. CON-060 holds the explained rule; CON-040 and CON-083 hold the open default. |
| D2 | 1-minute or 2-minute bar | CON-041, CON-084, CON-142 (all OPEN) | - | One question with two faces (stop and trigger). Both bars appear in every period (EV-R-20241017-019-a, EV-R-20250522-042-a, EV-R-20250911-003-a); ESC-TB-R-2025-05-b-01 is UNRESOLVED. |
| D3 | Size after losses and on dull days | CON-043 (OPEN), CON-062 (OPEN) | CON-180, CON-301 | Same evidence (EV-R-20250724-040-a, EV-R-20241113-005-a, EV-R-20251010-040-a). Reading: size down for poor conditions, not because of a past loss on an A setup. Oliver never states the split, so OPEN is the accurate status. |
| D4 | Hold winners or sell the first spike | CON-044 (EXPLAINED), CON-160 (OPEN), CON-226 (EXPLAINED), CON-250 (OPEN) | CON-161, CON-162, CON-163, CON-205 | Two questions in one. *Why* his exits differ from his rule is EXPLAINED by his own diagnosis: "入場點令, 但坐唔到" (the entry is good, but I can't sit; EV-R-20250715-008-a). *When* banking a spike is right is OPEN: the blow-off exception (EV-R-20250605-011-a) against "this telling you: Hold it" (EV-R-20250607-020-a). |
| D5 | Day 1 or Day 2 after a daily turn | CON-005, CON-081, CON-102, CON-212, CON-284 (all OPEN) | - | Five entries, one tension: "第一日break prior bar low 係最好既attack day" (the first day breaking the prior bar low is the best attack day; EV-R-20250101-002-a) against "好多時, 我賺既係佢地既day 2" (many times I earn on their Day 2; EV-R-20250925-031-a). |
| D6 | "Back side" | CON-001 (EXPLAINED), CON-086 (OPEN), CON-103 (OPEN) | - | One word with several markers: intraday lower highs, a 2-minute break, a daily prior-bar-low break, the first big red bar. The vocabulary is explained; which marker governs on a given day is not stated. On PONY he took a turn read from the intraday chart back at the next session (EV-R-20250426-007-a, EV-R-20250429-004-a). |
| D7 | Over-extension and capitulation | CON-002 (OPEN), CON-200 (EXPLAINED) | CON-080, CON-214 | CON-200 answers CON-002 for the intraday definition: capitulation is over-extension plus acceleration and a volume climax ("over extended 唔等於Capitulation", EV-R-20251022-005-a). On the daily chart the two names cover one playbook. |
| D8 | Short the top or wait for the turn | CON-004 (OPEN), CON-206 (EXPLAINED) | CON-085, CON-207, CON-287 | CON-206 answers CON-004: a "top" is an exhaustion extreme confirmed on the tape, not an anticipated top. The residue is a skill gap he names himself: "唔識short 個頂" (I can't short the top; EV-R-20251021-016-a). |
| D9 | Volume x2 | CON-203, CON-285 (both OPEN) | CON-202 | Same GPUS loss ("vol 再x2", EV-R-20251010-020-a) and NAK lesson (EV-R-20250718-026-a). No rule tells the final x2 bar from an earlier one. |
| D10 | News on gap days | CON-120, CON-204 (both OPEN) | CON-121, CON-127, CON-273, CON-274 | Same HUMA "Tier 1 gap" win (EV-R-20251008-019-a, EV-R-20251008-024-a) against the 2025-07-24 checklist that lists "no news" (EV-R-20250725-005-a). |
| D11 | Repeat shorting and its limits | CON-087, CON-164, CON-236 (EXPLAINED), CON-286 (OPEN) | CON-006, CON-101, CON-215, CON-219, CON-221, CON-229, CON-237, CON-241 | "Short every breakdown" carries a precondition each time: the daily has turned, the down leg is early, and the last leg is not stretched. Day 3 of an extended fall ends it, by his own lesson: "don't chase shorting in day 3 over extended down move" (EV-R-20250926-019-a). No general stopping rule is stated. |
| D12 | Dip buy | CON-003, CON-260 (EXPLAINED) | CON-261, CON-262 | Consistent: shared entry mechanics, different context. |
| D13 | Universe and direction | CON-124, CON-253 (EXPLAINED) | CON-123 | Evolution, ordered cleanly by date. |
| D14 | Swing | CON-082, CON-263 (both OPEN) | - | Overnight holds rest on about two weeks of evidence at the end of the training window (EV-R-20251122-002-a, EV-R-20251125-009-a). |
| D15 | Chasing | CON-061, CON-251 (EXPLAINED) | CON-181, CON-230, CON-249 | "Chase" names two things. A fresh break of a prepared level is a planned play (EV-R-20250131-008-a). A move already extended into a level is disqualified (EV-R-20251016-030-a). The one-way-trend blind spot (CON-181) and the gap-up breakout long (CON-249) stay open. |
| D16 | Entering before the trigger | - | CON-141 (umbrella), CON-206, CON-208, CON-231, CON-239 | The deciding variable looks like how close and clear the invalidation is (SES at 2.34, EV-R-20250107-027-a), plus index momentum (OGN and RGTI, EV-R-20250507-008-a). Oliver never states it. |

Counting strict entries only, 40 entries restate 15 tensions, so the 106 register entries contain about 81 distinct tensions. The duplicates are not errors: each document tests the tension against its own slice of evidence. But a reader who counts entries overstates how contested the method is. Statuses also disagree within groups D3, D6, D7 and D8 (section 2.4).

### 2.2 What explains the contradictions

| Primary explanation type | EXPLAINED | OPEN | Total |
|---|---|---|---|
| setup or context difference | 23 | 10 | 33 |
| unexplained | 0 | 24 | 24 |
| different meaning of the same word | 9 | 5 | 14 |
| Oliver's own exception | 12 | 0 | 12 |
| evolution over time | 7 | 3 | 10 |
| execution gap (added type) | 5 | 2 | 7 |
| market regime | 3 | 0 | 3 |
| extraction or data error | 0 | 3 | 3 |
| **Total** | **59** | **47** | **106** |

Patterns:

- **The same few variables separate the two positions again and again.** They are:
  - the daily state and the day count (D5, D11, CON-213, CON-219);
  - how stretched the last leg is (CON-061, CON-236, CON-251);
  - how close and clear the invalidation is (D16, CON-238);
  - crowding and liquidity (CON-202, CON-251);
  - the news type and gap size (CON-274, CON-273);
  - grade and size (CON-043, CON-252, CON-277).

  KR-1200 turns this into a reading rule.
- **Oliver's own exceptions are the safest reconciliations.** All 12 are EXPLAINED, and in each Oliver names the condition himself. Examples: "if you wait vol x2, then you will miss" in crowded names (EV-R-20251015-042-a); "can't blindly think short gap down bouncy ball stock" (EV-R-20250228-002-a); "if something look very good daily + intraday, then i will hold until it come back above breakdown price" (EV-S-20250724-002-a). Most of the 26 setup or context explanations are researcher inference supported by several cases; Oliver states the dividing line in only a few.
- **14 tensions are vocabulary.** Words that carry more than one meaning across setups: "back side", "chase", "capitulation" versus "over extended", "dip buy", "Anti", "bouncy ball", "fresh day", "fast" versus "weak" pullback, "rarely", ‘can avoid’, "opening range breakdown". A glossary entry that defines each word per setup family would remove most of them.
- **Evolution is the cleanest explanation when dates order the positions.** Examples are the direction mix, low floats, the daily over-extended playbook, the SMB consolidation breakout and the bounce-short keys. Seven of ten are EXPLAINED. The open three (CON-082, CON-085, CON-263) rest on late-2025 statements.
- **Execution gaps cluster in holding and exits** (CON-044, CON-162, CON-226, CON-160, CON-250), plus two hindsight reviews (CON-216, CON-221). In each, Oliver labels the deviation himself. These explain behaviour but leave the decision rule open (D4).
- **The unexplained 24 cluster in timing and in late-2025 material.** Timing covers D2, D5 and D16. Capitulation volume and news cover D9 and D10. The remainder are single cases (CON-126, CON-249) or observations in progress (CON-127, CON-273). Several hinge on statements from 2025-09 and 2025-10 (Day 2, the right side of the V, crash gaps, offerings, swing), where the training evidence is thin and the holdout is the natural test.
- **Regime explains few contradictions outright** (3 primary, 5 in total). It is usually a secondary factor behind a setup difference (CON-214, CON-300).

### 2.3 Open contradictions that matter most for decisions

Ranked by how often the decision arises and how far the two positions lead apart:

1. **Bank the spike or hold on the bar stop** (D4: CON-160, CON-250, CON-205). This is decided on every winning trade. The stated rule says hold ("If win , don’t sell early", EV-S-20250821-001-a), the documented default is to sell into speed, and the one stated exception (blow-off, bar low far behind) does not cover most of the exits he regrets.
2. **Enter before the trigger or wait** (D16: CON-141, CON-208). This is decided on every entry. Waiting is the default (KR-0315). The early-entry cases are reviews of trades that worked, so selection bias is possible.
3. **Which bar, 1-minute or 2-minute** (D2). It governs stop placement and the trigger on most trades. Both bars persist to the end of the training period.
4. **Day 1 or Day 2 after a daily turn** (D5). This decides the attack day for his core daily setup family. The CRML Day-1 attack became his worst trade through a chase (EV-R-20251016-014-a), so the day choice and the execution are confounded.
5. **Which x2 volume bar is the capitulation** (D9). This is the trigger of the capitulation long that dominated his late-2025 trading ("now is the capi era", EV-R-20251015-018-a). His own fix, the right side of the V (EV-R-20251010-025-a), postpones the entry rather than identifying the bar.
6. **News-driven gaps** (D10: CON-120, CON-204, CON-273, CON-127). The question is whether a fresh-news capitulation or crash gap is tradable. The no-news rule and the HUMA win point opposite ways, and the gap-type distinction is inferred.
7. **Where ‘short every setup’ ends** (CON-286). Day 3 is his stated limit for one case (RR); no general boundary exists.
8. **The daily loss cap** (CON-042). Compliance cannot be tested, because the cap grade is documented for only one loss day.
9. **Size on poor days** (CON-062, CON-301). The rule is to size down for poor conditions, yet he sized up scalps on a "nothing big opp" day three days after saying so.
10. **Session length and fatigue** (CON-040, CON-083, CON-302). The decision is when to stop. Oliver gives no rule for a tired day with good opportunities.

### 2.4 Are the EXPLAINED statuses justified?

The 12 explanations that rest on Oliver's own stated condition, and the 7 evolution explanations, hold. The weak ones:

| ID | Logged status | Verdict | Reason |
|---|---|---|---|
| CON-043 | EXPLAINED (its author: researcher inference, LOW) | changed to OPEN on audit | Same tension and evidence as CON-062, which is OPEN. Oliver never separates ‘size down because conditions are poor’ from ‘size down because of yesterday’. |
| CON-103 | EXPLAINED (LOW: one example) | changed to OPEN on audit | The gap-up exception rested on PONY (EV-R-20250426-007-a), and he took that reading back at the next session (EV-R-20250429-004-a). CON-086 keeps the same term OPEN with four markers across 2024-09 to 2025-10. |
| CON-122 | EXPLAINED (researcher inference, MEDIUM) | changed to OPEN on audit | Position A's TAL and TME shorts of 2024-09-26 (TRD-20240926-TAL-01, TRD-20240926-TME-01) have no documented result. Four days later he lost shorting TAL on the front side (TRD-20240930-TAL-01) and wrote "I keep shorting front side lost a lot ... I should wait for the trend turn" (EV-R-20241001-014-a). Position A belongs to a practice he dropped, so evolution explains it at least as well as the daily-position reading. |
| CON-140 | EXPLAINED (LOW) | acceptable at LOW | Tape as a prerequisite for catching a knife is Oliver's own ("你要知道盤點打", EV-R-20250716-025-a). Only the boundary with bar-break entries is inferred, and no statement draws it. |
| CON-217 | EXPLAINED (in part) | weak denominator | "Rarely" is judged against all 656 extracted trades, which include every setup. His short trades would be the fair denominator. Low impact. |
| CON-230 | EXPLAINED (LOW) | weak alone, acceptable in its cluster | One case each way on the chase side. CON-061 and CON-251 support the same fresh-break versus extended-move distinction with more cases. |
| CON-261 | EXPLAINED (INFERRED, MEDIUM) | weak | One case (LAES), and the daily chart reading comes from the chart record and was not re-measured. |

Other status findings:

- **OPEN entries answered elsewhere.** CON-002 is answered by CON-200 (intraday definition), and CON-004 by CON-206 (tested against every documented short-side loss). Both can be read as EXPLAINED; their residues sit in CON-085 (skill) and in the naming question.
- **CON-085, sub-question answered.** The 2025-07-24 four-point checklist reads ‘daily capitulate into daily resistance area, no news, Price really capi, far away from ema vwap, Vol x2 x3’ (R-20250725-006; EV-R-20250725-005-a). It names resistance, so it describes the upside capitulation, the short side. R-20250725-007 adds big float, adequate average volume and tape. The chart posted with it (IMG-98602e8cf340, ESPR) was not re-read here. The skill tension (‘I cannot short the top’) remains.
- **CON-006 against CON-215.** The two blocks read the title "25-Sept-2025 Anti Trade RR" differently. The original was posted during the session (R-20250925-023, 11:52 ET) and followed by "yes, RR daily over extended, i wait RR for so long time to play turn". That fits the setup-name reading, which supports CON-006's premise. CON-215 stays OPEN only for the UAA title, whose content is on Patreon, outside the archive.
- **Mixed statuses inside D1 and D4 are consistent once split.** CON-060 and CON-044 explain the rule and the behaviour; CON-040, CON-083, CON-160 and CON-250 keep the open decision question.

## 3. Contradictions found in this review

Searched for tensions in three places: the counterexamples and limits of all 236 principles that had no CON block, the escalation material, and Oliver's statements on premarket, size and fatigue. The three below were not logged before. Other tensions turned out to be restatements of existing blocks and are not repeated here: sub-$1 names (CON-124), win rate (CON-237), and the "no good trade" wording (resolved as ESC-TB-R-2025-10-b-03).

### CON-300 · Premarket price action selects the names versus ‘premarket cannot tell which will run’

- **Position A (premarket price action is read, and needed for an opening drive):**
  - "actually same price action apply to pre market" (S-20241210-002, 2024-12-09; EV-S-20241210-001-a).
  - "pre market is very classic weak price action", applied to stocks that have just broken daily support (January 2025; EV-R-20250124-013-a, EV-R-20250124-014-a).
  - OGN "hold range, and tight near the day low" and ARVN "2 min bar low hold so well" before the open (May 2025; EV-R-20250502-012-a, EV-R-20250502-016-a).
  - "the important point is pre market you need to find something good in price action ... so that may have chance for opening drive" (2025-05-29; EV-R-20250530-006-a).
  - BURU "so nice pre market price action" (2025-10-14; EV-R-20251015-006-a).
- **Position B (premarket cannot tell):** "去到呢D moment, 個市已經無乜gap down, and run lower stock ... 好死唔死佢地好多時都係suddenly run up in opening hour ... 即係pre market 基本上唔會估到邊隻真係會升得好勁 ... 所以我既做法純粹留意what up most in the day". In English: at this point the market has hardly any stocks that gap down and run lower; annoyingly, they often suddenly run up in the opening hour; that is, premarket basically cannot tell which one will really rise hard; so my approach is simply to watch what is up most in the day (2025-07-09; EV-R-20250710-010-a, EV-R-20250710-012-a).
- **Possible explanation:** a setup and regime difference.
  - Position A concerns gap names and opening-drive plans. There the premarket structure around a prepared level is part of the setup (KR-0120 in [Market_Context.md](Market_Context.md)).
  - Position B concerns long momentum runners in the July 2025 market, and he ties it to the moment ("去到呢D moment", at this point in time). For those names the premarket list misses what runs in the opening hour, and selection moves to the intraday gainers (KR-0226 and KR-0234 in [Stock_Selection.md](Stock_Selection.md)).
  - Position A continues after July (BURU, 2025-10-14), so Position B did not replace it.
- **Status:** EXPLAINED (setup and regime difference; INFERRED, MEDIUM, because Oliver does not compare the two himself).

### CON-301 · ‘Go smaller when there is no opportunity’ versus "the beauty of sizing up" three days later

- **Position A (2025-06-13):** "無機會時咪收細D" (when there is no opportunity, just go smaller). The aim is to keep losses in a bad period to 200-300 (EV-R-20250614-008-a). In the next message he suggests stepping away from a dull market until news or earnings return (EV-R-20250614-009-a).
- **Position B (2025-06-16):** "actually nothing big opp for me, but i play 50k 80k in sub 1 stock and 5k in indo / just easy fast in fast out ... so that the pnl look like not bad, but actually not many good opp / but this is the beauty of sizing up / past normal scalp =$300 then normal scalp =$600 day now become $1600 day" (EV-R-20250617-010-a, EV-R-20250617-013-a, EV-R-20250617-014-a). Units are not stated; shares are assumed.
- **Possible explanations (none stated by Oliver):**
  - (a) "Smaller" may refer to risk, not share count: fast in-and-out scalps in sub-$1 names can carry large share counts at small risk per trade.
  - (b) His base size was rising in June 2025, so a scalp that is small against his A+ size is large against earlier months.
  - (c) The 2025-06-13 advice is written for a losing streak (KR-0820 in [Psychology.md](Psychology.md)), and 2025-06-16 was not a losing day.
- **Status:** OPEN. Related: CON-062 in [Psychology.md](Psychology.md), CON-043 and KR-0620 in [Risk_Management.md](Risk_Management.md), CON-277 in [SET-RANGE-SCALP](Setups/SET-RANGE-SCALP.md).
- **Later evidence:** still open. With a dull gap list he tells the room to defend and not give back money from the easy period. He does not say whether this means fewer shares or less risk. EV-R-20260326-001-a

### CON-302 · Tired or unwilling: stop trading, or "be professional"

- **Position A (not trading is a professional failure):**
  - On 2024-10-07, in a poor state for personal reasons, he did not want to trade. He wrote "be professional 真係唔要得.." (as a professional, that is really not acceptable) and "so that today I missed a lot !" (EV-R-20241008-001-a, EV-R-20241008-002-a).
  - On 2024-11-15 he stopped at 1.1k on a day that offered 3-5k because he did not feel like trading, and called that really unacceptable (EV-R-20241116-001-a).
- **Position B (fatigue is a reason to stop):**
  - On 2025-05-20, echoing Lance: "如果佢可以避免到好攰既日子去交易, 那麼佢將會節省好多好多錢" (if he can avoid trading on very tired days, he will save a great deal of money). And: "太攰個腦 ... 自我控制既力係要靠精神力" (with a too-tired brain ... self-control depends on mental energy) (EV-R-20250521-008-a, EV-R-20250521-010-a).
  - On 2025-10-22 he was tired, took one or two winners and finished early, with no self-criticism (EV-R-20251023-002-a).
  - On 2025-11-12 he wrote that body and mind energy matter, and that he needs extra days to recover after illness, fatigue or travel (EV-R-20251113-004-a).
- **The hard case:** on 2025-05-21, the day after Position B, he was tired after his second long, shut down, and then missed the best opportunity of the day. He records it as a miss (EV-R-20250522-027-a).
- **Possible explanation:**
  - Two parts may fit together. Arriving fit to trade is a professional duty (the 2024-10-07 state was of his own making), and once he is unfit, stopping is correct.
  - Stopping out of satisfaction or reluctance on a rich day is a different fault (KR-0810 and KR-0818 in [Psychology.md](Psychology.md)).
  - Evolution also plays a part, since the Lance remark dates from May 2025.
  - Nothing tells him what to do when he is tired on a day with good opportunities, which is exactly the 2025-05-21 case.
- **Status:** OPEN. Related: KR-0716 in [No_Trade_Conditions.md](No_Trade_Conditions.md); CON-060 in [Psychology.md](Psychology.md) and CON-040 in [Risk_Management.md](Risk_Management.md) (session length).
- **Later evidence:** no new evidence. Later posts mention stopping early and a tiring session, but none says whether tiredness should end trading.

## 4. Principles

### KR-1200 · Read an apparent contradiction through six conditions before treating it as one

- **Statement:** When two of Oliver's statements or actions conflict, every reconciliation accepted in the register is labelled with one of six conditions (the labels are the researcher's, so the match is by construction):
  1. the setup family, or the meaning of the key word in that family;
  2. the daily state and day count;
  3. the market regime;
  4. the size or grade;
  5. the date (the method evolved);
  6. whether Oliver himself calls the behaviour a mistake.

  All 59 EXPLAINED entries use one of them. The breakdown is setup or context 23, Oliver's own stated exception 12, word meaning 9, evolution 7, execution gap 5 and regime 3.
- **Type:** discretionary judgement (framework finding for reading the method)
- **Classification:** INFERRED · **Confidence:** MEDIUM — the counts rest on the register classification in this document, which is researcher judgement. Oliver supplies the reconciling condition himself in 12 entries, and 24 entries remain unexplained.
- **Applies when:** comparing statements on one topic made on different dates, about different setups or about different stocks. **Does not apply / limits:**
  - it does not settle the 47 OPEN entries;
  - a reconciliation that fits is not proof;
  - four EXPLAINED verdicts rest on thin evidence (section 2.4);
  - an absolute word in his text ("every", "must", "never", "always") still needs its condition found before it is used as a rule.
- **Evidence (representative pairs):**
  - "short every possible break" against a base after a stretched drop: daily bias versus a stretched last leg (EV-R-20250108-008-a, EV-R-20250218-006-a);
  - "don't chase" against "chase short fast": an extended move versus a fresh break (EV-R-20251016-030-a, EV-R-20250131-008-a);
  - "Capitulation must look at Vol" against relative volume in crowded names: Oliver's own exception (EV-R-20250903-004-a, EV-R-20251015-042-a);
  - "short every breakdown" against "don't chase shorting in day 3": day count (EV-R-20250814-042-a, EV-R-20250926-019-a);
  - "no news" against the HUMA Tier 1 gap, which is still OPEN (EV-R-20250725-005-a, EV-R-20251008-024-a).
- **Counterexamples / exceptions:** the unexplained entries, where none of the six conditions separates the cases in the evidence. Examples: Day 1 versus Day 2 (EV-R-20250101-002-a, EV-R-20250925-031-a); the 1-minute versus 2-minute bar (EV-R-20241017-019-a, EV-R-20250522-042-a).
- **Support timing:** the cited items are retrospective reviews, except one PRE_DECISION plan (EV-R-20250131-008-a) and one POST_OUTCOME lesson (EV-R-20250926-019-a) · **Period:** 2024-10-16 to 2025-10-15

### KR-1201 · Letter grades measure how big and how long a trade can be played, not its P&L

- **Statement:** Oliver's letter grades rate how aggressively he can size a setup, stock or day and how long he can hold it. They run from "A++++" down to "C". "C" is the lowest grade he still trades, usually small, as tests or scalps (one "C trade" was 3.4k shares, RR, EV-R-20250123-011-a). He states the standard once: "what I mean A+ , and what i mean nothing special is by can I Size very aggressively and hold longer 做標準" (做標準 = as the standard).
- **Type:** practice (definition of his grading vocabulary)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — the definition is stated on one date (2025-03-06), and the usage agrees with it on eight other dates from 2024-11-18 to 2025-06-02. All items are retrospective.
- **Applies when:** reading his grades of setups ("A+", "C setup"), stocks ("tier A mean A+++ stock in play"), premarket sessions and days ("today pre market is C grade"). **Does not apply / limits:**
  - no criteria separate A from B; B is used but never defined (a "B- trade" on an already over-extended IONQ, EV-R-20241119-027-a; NU "may be only B-", EV-R-20241115-013-a; stock grades on the watchlists of 2025-05-21, 2025-08-04 and 2025-09-30, EV-R-20250522-004-a, EV-R-20250805-001-a, EV-S-20250930-013-a);
  - grades of his own behaviour ("I give myself A grade") use the letters for process quality;
  - the ‘max stop A/B/C’ tiers are daily loss caps (KR-0617 in [Risk_Management.md](Risk_Management.md)), linked to the grade but not identical;
  - the student A+/B/C++/D/F checklist is not documented as his (ESC-DB-S-01-01).
- **Evidence:** EV-R-20250307-015-a, EV-R-20250401-013-a, EV-R-20250321-031-a, EV-R-20250429-018-a, EV-R-20250522-007-a, EV-R-20250524-004-a, EV-R-20250603-002-a, EV-R-20241119-027-a, EV-R-20250222-021-a
- **Counterexamples / exceptions:**
  - "this is A+ because I earn small just because I played small" (EV-R-20250401-013-a): the grade describes the opportunity, not the size he actually used (KR-0628, under-sizing A+ trades).
  - C setups traded super small still added up to a profit on 2025-03-20, which he put down to luck (EV-R-20250321-031-a).
  - Searched Oliver's text for "[A-D] setup", "A++", "grade" and "評級"; no use contradicts the definition.
- **Support timing:** decision-time accounts 0, after the fact 9, posted live 0, on 9 dates · **Period:** 2024-11-18 to 2025-06-02

## 5. Exceptions catalogue

The exceptions below come from the counterexamples and limits of the principles, checked against the cited evidence. Each row gives the principle, the exception, its evidence, and whether Oliver stated the exception himself. The KR number range identifies the principle's document:

- 01xx [Market_Context.md](Market_Context.md)
- 02xx [Stock_Selection.md](Stock_Selection.md)
- 03xx [Entry_Logic.md](Entry_Logic.md)
- 04xx [Exit_Logic.md](Exit_Logic.md)
- 05xx [Trade_Management.md](Trade_Management.md)
- 06xx [Risk_Management.md](Risk_Management.md)
- 07xx [No_Trade_Conditions.md](No_Trade_Conditions.md)
- 08xx [Psychology.md](Psychology.md)
- 11xx [Strategy_Evolution.md](Strategy_Evolution.md)

The "Stated by Oliver?" column uses three values:

- **Yes**: he names the condition.
- **Partly**: he describes the cases, but the condition is inferred.
- **No**: only his behaviour, or a researcher reading, shows it.

Breaches of a rule that he calls mistakes are not exceptions; they are listed separately in 5.8.

In total there are 58 exceptions touching 68 principles. Oliver states 49 of them himself, fully or in part.

### 5.1 Stock selection and news ([Stock_Selection.md](Stock_Selection.md), [No_Trade_Conditions.md](No_Trade_Conditions.md))

| KR | Principle | Documented exception | Evidence | Stated by Oliver? |
|---|---|---|---|---|
| KR-0200 | The right stock comes before any setup | On a broad panic or rally day stock choice mattered little (2025-04-07) | EV-R-20250408-013-a | Yes |
| KR-0202 | "In play" means fresh attention | With no alternative he traded SNOW although it was not in play: "nothing special" | EV-R-20240926-011-a | No (behaviour, graded by him) |
| KR-0204 | Liquidity, spread and slippage are first-order | Wide-spread names traded small when the setup is strong: PGY was the day's biggest earner despite tough tape and slippage; WRD was shorted small despite low volume and a big spread | EV-R-20241113-017-a, EV-R-20250410-010-a | No (behaviour) |
| KR-0205 | Liquidity sets the size a candidate can carry | Liquidity is necessary, not sufficient: TSLA could carry very large size but is ‘not his sweet playbook’ | EV-R-20250312-025-a | Yes |
| KR-0206 | The float-to-price ratio gauges character, "golden" around 10 | Ratios of 75 and 3 are still played: "I'm open for all choice actually" | EV-S-20250105-010-b | Yes |
| KR-0212 | Capitulation candidates: no news preferred | A fresh-news "Tier 1 gap" capitulation long (HUMA) was liked and won; after skipping MCRB for its news he said he would take such trades next time | EV-R-20251008-019-a, EV-R-20251008-024-a, EV-R-20240909-015-a | Partly (MCRB yes; HUMA by behaviour) |
| KR-0213 | Breakout longs want a real catalyst | No-news runners watched or traded: U's run from 17 to 24; PSKY, which he explained as a short squeeze | EV-R-20241205-004-a, EV-R-20250814-004-a | Partly |
| KR-0217 | Extreme gap-downs become long candidates | Not when a long-term downtrend with bad fundamentals meets fresh bad news: FMC, "Don't Fight the Trend Until it Really Really Capitulatory" | EV-R-20251031-004-a | Yes |
| KR-0710 | News can remove or cap a trade | Bankruptcy news alone did not remove WOLF, graded "A!! bankruptcy" on a watchlist | EV-R-20250522-004-a | No (the grade only) |
| KR-0711 | Disliked or not-in-play names are downgraded | He traded APPS and NIO though "唔係好鐘意" (did not really like them) because nothing else was moving | EV-R-20241108-022-a | Yes |
| KR-0219, KR-0120 | The daily outranks the premarket; an opening-drive plan needs both to agree | A striking premarket can reverse the read: OPAD bounced all premarket after an after-hours flush, "not that weak", so the strong daily pointed long, not short | EV-R-20250830-005-a | Yes |
| KR-0223 | A missing gap lowers a candidate | SMMT was left unmonitored because it did not gap, broke down at about 11:33, and he called it a miss | EV-R-20250426-020-a, EV-R-20250426-026-a | Yes (as a miss) |
| KR-0229 | Relative strength picks the name | Holding up while peers fall was read as an exhaustion short (TME, 2024-09-26) and as strength (FUBO, 2025-01-08) | EV-R-20240927-011-a, EV-R-20250109-011-a | No (researcher reading; see CON-122) |
| KR-0230 | Pick the strongest (or weakest) of the group | WULF bought as the laggard after he missed the leader CORZ | EV-R-20250708-013-a | No (behaviour; CON-126) |

### 5.2 Daily context and regime ([Market_Context.md](Market_Context.md))

| KR | Principle | Documented exception | Evidence | Stated by Oliver? |
|---|---|---|---|---|
| KR-0111 | The first break of the prior daily bar low starts the back side | Strong stocks break it and reclaim it: FUBO "so strong", a false breakdown taken long; QSI's expected breakdown "haven't happened" | EV-R-20250109-014-a, EV-R-20250107-030-a | Yes |
| KR-0111 | (same) | On a gap-up day he acted on a failed opening drive before the prior bar low broke (RZLV). A turn read from intraday lower highs on PONY, Day 3 after a 21% news gap, was taken back at the next session | EV-R-20250912-020-a, EV-R-20250426-007-a, EV-R-20250429-004-a | Partly |
| KR-0112 | "Short every possible setup" belongs to one-sided daily states | Even then the breaks can keep failing (WOLF, at small cost), and Day 3 of an extended fall ends it (RR) | EV-R-20250329-021-a, EV-R-20250926-019-a | Yes |
| KR-0113 | An over-extended stock gapping further reads as exhaustion | A weak stock gapping through daily support into empty space is a continuation short (NFE: "short every possible short setup") | EV-R-20250909-009-a | Yes |
| KR-0114 | Where the gap opens against daily levels sets the direction | Gap-downs of 70-80% "can go up crazily" even below support | EV-R-20250916-005-a | Yes |
| KR-0709 | On the wrong side of the daily the setup is not looked for | "unless, they form really really bouncy ball at low" | EV-R-20250312-012-a | Yes |
| KR-0109, KR-0703 | A strong regime vetoes one direction | Two weeks after "so many failed bouncy ball", a bearish day made the ABR bouncy-ball short a "perfect example" | EV-R-20250222-009-a, EV-R-20250222-012-a | Yes |
| KR-0105 | The opportunity set grades the day | A C-grade premarket became a good day through intraday scanners | EV-R-20250603-002-a | Yes |

### 5.3 Entry and triggers ([Entry_Logic.md](Entry_Logic.md))

| KR | Principle | Documented exception | Evidence | Stated by Oliver? |
|---|---|---|---|---|
| KR-0315 | Waiting for the trigger is the default | Early entries when the invalidation is a tick or a bar away, or the index is already moving: SES at 2.34 inside the base; OGN and RGTI "very very earily"; PONY at 14.98-14.99; PDD "risk prior bar low before breakout" | EV-R-20250107-027-a, EV-R-20250507-008-a, EV-R-20250508-011-a, EV-R-20250528-010-a | Partly (cases described; condition inferred, CON-141) |
| KR-0302 | Tape and the bar break are alternative triggers | Buying a flush at support before any turn bar exists needs tape: "接飛刀前 ... 你要知道盤點打" (before catching a falling knife ... you must know how to read and play the order book) | EV-R-20250716-025-a | Yes |
| KR-0803, KR-0712 | Do not chase; too late is out | A fresh break of a premarket or daily level is a planned chase ("chase short fast", "chase long"; GPUS "0.55 chase short") | EV-R-20250131-008-a, EV-R-20250805-010-a, EV-R-20251010-012-a | Yes |
| KR-0304, KR-1110 | Volume x2 before a full-size capitulation entry | In crowded or large names judge volume relatively and cut size: "if you wait vol x2, then you will miss" | EV-R-20251015-042-a, EV-R-20251015-037-a | Yes |
| KR-0713 | Too early: the trigger has not printed | The first x2 bar can itself be early (NAK; GPUS "vol 再x2") | EV-R-20250718-026-a, EV-R-20251010-020-a | Yes (after the fact) |
| KR-0321 | A starter first, adds on the next trigger | Full size on the first trigger: ATYR "I long huge size at bottom" | EV-R-20250916-008-a | No (behaviour) |
| KR-0322 | Re-entry needs a fresh trigger | UNCY: "consider chase long again given the weak pullback", the weak pullback being the fresh trigger | EV-R-20250611-012-a | Yes |

### 5.4 Stops, exits and management ([Risk_Management.md](Risk_Management.md), [Exit_Logic.md](Exit_Logic.md), [Trade_Management.md](Trade_Management.md))

| KR | Principle | Documented exception | Evidence | Stated by Oliver? |
|---|---|---|---|---|
| KR-0607, KR-0609 | Tight stops by default | A level-reclaim stop "if something look very good daily + intraday"; day-low stops for strong-news, capitulation and daily setups, with smaller size | EV-S-20250724-002-a | Yes |
| KR-0608 | The initial stop sits one cent past the trigger structure | A structure stop at the lower high (PONY 8.66); a day-high stop when that risk is only cents (QUBT) | EV-R-20250426-009-a, EV-R-20241119-042-a | Yes |
| KR-0611, KR-0408 | Trail on the prior bar | Sell into a blow-off when the bar low is too far behind (NIO) | EV-R-20250605-011-a | Yes |
| KR-0613 | Time stop: cut if it does not work at once | Slow, tight, liquid names can be sat on the bar stop: RXRX "又慢 ... 又無spread 又無slippage" (slow ... no spread, no slippage) | EV-R-20250607-014-a | Yes |
| KR-0401 | Mean-reversion trades target the 10 and 20 EMA and VWAP | With room on the daily, VWAP is too close: "I should consider the dailly and give it more room" (VFF) | EV-R-20250905-044-a | Yes |
| KR-0409 | For a trend position the bar, not the tape, decides the exit | Level trades defined by one bid or ask use tape exits: LICY's re-offered 1.06; NIO "big bid drop" | EV-R-20250116-045-a, EV-R-20250911-003-a | No (behaviour; boundary unstated, CON-161) |
| KR-0405 | The default exit sells into speed | Winners held on the bar low: SNAP at full size; CAN on 2025-07-15; TAL and XPEV | EV-R-20250501-060-a, EV-R-20250716-020-a, EV-R-20250408-012-a | No (behaviour, praised by him) |
| KR-0505 | Stop repeating an entry when breaks keep failing | Not in a one-sided daily: NFE "short every possible short setup" | EV-R-20250909-009-a | Yes |
| KR-0504 | Re-enter when the thesis survives | Blocked by the broker (TVGN, "TD not allow to short again"); not after a fall with no bounce (NFE, would not chase again at 2.5) | EV-R-20241022-033-a, EV-R-20250516-018-a | Yes |
| KR-0509 | Intraday by default | November 2025 overnight holds: "at least I over night them" | EV-R-20251122-002-a, EV-R-20251125-009-a | Yes |

### 5.5 Size and risk ([Risk_Management.md](Risk_Management.md))

| KR | Principle | Documented exception | Evidence | Stated by Oliver? |
|---|---|---|---|---|
| KR-0600 | Size follows the setup grade | C setups are traded, super small; an A+ was played small ("this is A+ because I earn small just because I played small") | EV-R-20250321-031-a, EV-R-20250401-013-a | Yes |
| KR-0602, KR-0626 | Liquidity caps size; oversizing causes first-minute losses | Deep-liquidity names carry large size: NU "可以輕鬆出入2萬股" (could easily get in and out of 20k shares); ATYR huge size | EV-R-20241115-031-a, EV-R-20250916-011-a | Yes |
| KR-0603 | Test size for unfamiliar trades | Size lags confidence even when the trade works: the TSLA test made 1.5k, and he ‘could size up hugely’ but needs time | EV-R-20250312-025-a | Yes |
| KR-0606 | Longs are preferred for size; short size is limited | ABSI: short 30k at the top, long 20k at the bottom (2025-07-25) | EV-R-20250728-013-a | No (behaviour) |
| KR-0617, KR-0618 | A graded daily loss cap; losses kept small | Single gap or flush losses exceed the stop and the C cap: GPUS about 1k in one second; ENPH about 1k | EV-R-20251010-020-a, EV-R-20250523-007-a | Yes (as events; CON-042) |
| KR-0620 | Size down on low-opportunity days | Sized-up sub-$1 scalps on a "nothing big opp" day: "the beauty of sizing up" | EV-R-20250617-010-a, EV-R-20250617-013-a | Yes (CON-301) |
| KR-0621 | Size down later in the session | Afternoon range scalps made "almost another 4k" (2025-07-11); named A+ breakouts form after 10:30 | EV-R-20250714-008-a, EV-R-20250520-016-a | Yes |
| KR-0622 | After a big early loss, small scalps toward break-even | Carrying yesterday's loss into an A setup is criticised: IXHL "can be 20k day" | EV-R-20250724-040-a | Yes |

### 5.6 No-trade, waiting and the session ([No_Trade_Conditions.md](No_Trade_Conditions.md), [Psychology.md](Psychology.md))

| KR | Principle | Documented exception | Evidence | Stated by Oliver? |
|---|---|---|---|---|
| KR-0700, KR-0701 | On thin days trade less; step away in dull periods | On the 2025-07-11 "classic boring day" he stayed past his usual hours and scalped "almost another 4k" | EV-R-20250714-008-a, EV-R-20250714-012-a | Yes |
| KR-0705 | Choppy price disqualifies a level | Chop is scalped on purpose at small size (BBY) | EV-R-20250305-025-a | Yes |
| KR-0714 | Wait with a named trigger and an alert | The alert fails when he is away from the screen (SMMT) | EV-R-20250426-026-a | Yes (as a miss) |
| KR-0717 | A pass names the missing condition and survives the outcome | MVST: a pass he later judged wrong on his own criteria, "I mis think the EV" | EV-R-20241205-022-a | Yes |
| KR-0818, KR-0625 | Leave early on poor days | Names still showing high volume near their lows should not be given up: "if something still high vol and stay near low, don't give up" | EV-R-20250613-002-a | Yes |
| KR-0817 | Fatigue: rest or stop | Not trading in a poor state was ‘not acceptable’ for a professional (2024-10-07); a tired shutdown missed the day's best trade (2025-05-21) | EV-R-20241008-002-a, EV-R-20250522-027-a | Yes (CON-302) |

### 5.7 Process and psychology ([Psychology.md](Psychology.md))

| KR | Principle | Documented exception | Evidence | Stated by Oliver? |
|---|---|---|---|---|
| KR-0800, KR-0627 | Overtrading is a named error | Many small scalps while chatting until about 3 pm made money and were not called overtrading | EV-R-20250714-009-a | Yes |
| KR-0812 | Judge the day by process, not P&L | His own limits: the loss "唔可以超出某個身家既%" (cannot exceed a certain percentage of net worth), and the stance assumes a real edge | EV-R-20251113-014-a | Yes |
| KR-0816 | Adapt the bias to the market | Not a full change of method: he aims for about 60/40 rather than 80/20 short/long | EV-R-20241024-025-a | Yes |
| KR-0819 | Absence and distraction cause the misses he regrets | Chatting kept him at the screen and caught a trade | EV-R-20250522-023-a | Yes |
| KR-0814 | Play your own easy-money setups | He deliberately widens the playbook (a "home run trader" as well as an "easy money trader") | EV-R-20241226-009-a | Yes |

### 5.8 Breaches he calls mistakes (not exceptions)

These break a principle without a stated condition, and Oliver labels each one an error. They test the rule's discipline, not its scope.

| KR | Breach | Evidence | His label |
|---|---|---|---|
| KR-0300, KR-0813 | SMR double bottom entered without a plan | EV-R-20250128-012-a | "雙底我無諗, 沖左入去" (I didn't think about the double bottom, I just rushed in) |
| KR-0312, KR-0612, KR-0629 | CRML and BITF chased at the open under a daily short bias | EV-R-20251016-020-a, EV-R-20251016-014-a | "on9 trade" (a daft trade); "做左個好差既fomo" (made a very bad FOMO trade) |
| KR-0613, KR-0410, KR-0501 | NAK held after a failed long, hoping for a rebound | EV-R-20250718-024-a | self-declared breach |
| KR-0211, KR-1101 | ZONE short taken without a news check | EV-R-20251111-007-a, EV-R-20251111-011-a | graded a mistake |
| KR-1101 | Right-stock rule broken for two days | EV-R-20241010-001-a | rule restated |
| KR-0616, KR-0806 | HUMA closed in full after a stall | EV-R-20251008-040-a | "bad decision" |
| KR-0625, KR-0802 | Down 400 at 10:30, traded on and lost 1,000 | EV-R-20250614-004-a | self-criticism |
| KR-0618, KR-0615 | ACHR re-shorted into strength | EV-R-20250301-012-a | a loss he reviews as a lesson |

## 6. Escalation verdicts

The 12 interpretive escalations that were still OPEN for the methodology researcher, answered from the original messages (training period only). The same table is in `08_Intermediate/Synthesis/P5-EXC/escalations.md`. RESOLVED: 9. UNRESOLVED: 3.

| ESC-ID | evidence | VERDICT | resolution |
|---|---|---|---|
| ESC-DB-S-01-01 | S-20250115-010, S-20250116-001 (EV-S-20250115-010-d, EV-S-20250116-001-g, EV-S-20250130-001-e); Oliver-text search; R-20241113-012; S-20250212-003 (EV-S-20250212-003-a) | UNRESOLVED | No Oliver-authored message or image in the training archive shows the 3-question daily template (trend, momentum, over-extended) or the 7-check graded review. Searches of Oliver's text for these terms and for "fight for", "C++", "letter grade", "checklist" and "template" found only "as lance said, don't fight for the trend" (R-20241113-012). Several checks match documented Oliver practice: in play (KR-0202), EV (KR-0115), tape (KR-0302), size by grade (KR-1201), entry and management judged separately (KR-0512). The template and the C++/D/F grades stay student practice; their origin is UNKNOWN. |
| ESC-DB-S-01-03 | S-20250105-001 to S-20250105-012 (EV-S-20250105-002-a, EV-S-20250105-006-b, EV-S-20250105-010-b, EV-S-20250105-012-b); S-20241223-007 (EV-S-20241223-007-a) | UNRESOLVED | The typed answers settle the ratio's role. It is a character gauge for spread and slippage risk, not a filter: "75 I still consider to play , also actually 3 I still consider to play"; "I'm open for all choice actually". The unit is only implicit: he answered the student's 75 (180M float / $2.40) without correcting it, and another student used the same float/price form on 2024-12-23 with no Oliver reply on the point. Why about 10 is "golden" when higher ratios mean lower spread is not in the typed text; the voice message is unreadable. KR-0206 stands. |
| ESC-DB-S-03-02 | S-20250212-002 to S-20250212-004 (EV-S-20250212-003-a, EV-S-20250212-004-a) | RESOLVED | "this detail of work same as mine" compares the depth of the work. It sits between "every time i saw your work, i pretty sure you will become profitable soon" and a suggestion to add what the template lacks ("what is the ideal price and moment you will trade, entry , exit, sizing"). It is not evidence that the template is Oliver's own format. |
| ESC-DB-S-05-02 | S-20250218-001; R-20250218-001, R-20250218-002 (IMG-0fcbab1dc986); S-20241210-003 (IMG-e538757f667b) | UNRESOLVED | No message text names NNOX; two Oliver images do. His 2024-12-05 watchlist (posted 2024-12-10) lists "NNOX alert 7.5". His 14-Feb-2025 review shows a Reuters item with Nano-X Imaging down 3.8% premarket after Nvidia exited its stake, which fits the LOW inference of SES-20250214. The archive has no price data to fix the date, and no February 2025 Oliver watchlist names NNOX. Keep the session at LOW; "from Oliver's watchlist" is supported only for December 2024. |
| ESC-TB-R-2025-02-a-03 | R-20250228-002 to R-20250228-011 (EV-R-20250228-002-a, EV-R-20250228-006-a, EV-R-20250228-010-a); IMG-7b3f3136016f, IMG-4d963b5c0452, IMG-e9103aeee7b4 | RESOLVED | The trade was a long on the gap-down-into-daily-support pattern that TDOC and VTRS show ("can't blindly think short gap down bouncy ball stock"; sketch labelled "exhaustion gap"). He took it small for low confidence: "i long and eat small / need time to watch more , trade more , then sin can size up". The sell-the-news line generalises the pattern to up-trends, and a long cannot be a sell-the-news trade. Which of TDOC or VTRS he traded is UNKNOWN; TRD-20250227-TDOC-01 and TRD-20250227-VTRS-01 stay "unclear", one of them taken. The chart record of IMG-e9103aeee7b4 ties the long to the sell-the-news line; that reading is not supported. |
| ESC-TB-R-2025-03-a-02 | EV-R-20250307-015-a, EV-R-20250401-013-a, EV-R-20250321-031-a, EV-R-20250429-018-a, EV-R-20250524-004-a, EV-R-20250522-007-a, EV-R-20241119-027-a | RESOLVED | Grades rate how big and how long he can play a setup, stock or day: "what I mean A+ , and what i mean nothing special is by can I Size very aggressively and hold longer 做標準". They do not rate P&L: "this is A+ because I earn small just because I played small". "C setup" is the lowest grade he still trades, at super small size, as a test or scalp. Examples: "super small size in every C setup"; WRD "not very inplay, just grade C scalp"; a 129.71 long with a 129.69 stop, "試下" (just try it). It is not a pattern class, and B has no definition. Recorded as KR-1201. |
| ESC-TB-R-2025-06-a-02 | R-20250625-020, R-20250625-022, R-20250626-001, R-20250626-002 (EV-R-20250625-020-a, EV-R-20250625-022-a, EV-R-20250626-001-a, EV-R-20250626-002-a); R-20250401-014 | RESOLVED | No other mention or definition exists in the training archive (searched "goose" and "kyce", all authors). The syntax matches his references to Lance: "keep learning goose, kyce every day" and "can forsee goose these range earn a lot", compared with "lance this play may be 100k" (R-20250401-014). Best reading (INFERRED, MEDIUM): "goose" and "kyce" are outside traders he studies, and "goose play" is range trading of a strong stock in that trader's style (BBAI). It is not a setup in his playbook: after the 1.4K loss he calls it "still a black magic for me" and returns to "what I m good at". The traders' identity is UNKNOWN. |
| ESC-TB-R-2025-10-b-02 | R-20251015-002 to R-20251015-021 (EV-R-20251015-002-a, EV-R-20251015-006-a, EV-R-20251015-009-a, EV-R-20251015-014-a, EV-R-20251015-018-a); IMG-8fef271d0dd9, IMG-b6f3f387de71, IMG-e8608e56bc54 | RESOLVED | The sequence runs: breakdown short at 0.43 ("pre market support= opening range low"); "I did it again and again / teach again and again"; "my mistake here, I capscreen my win again"; "wtf missed the bottom"; then the teaching "every time you see price capi, and vol x2 / you know we are so near to the bottom". Reading (INFERRED, MEDIUM): he took and won the breakdown short, was screenshotting that win when the capitulation low printed, and missed the long. TRD-20251014-BURU-02 is a missed trade; TRD-20251014-BURU-01 is a taken short whose result is not stated. |
| ESC-TB-R-2025-10-b-03 | R-20251024-001 to R-20251024-004 (EV-R-20251024-002-a, EV-R-20251024-004-a; IMG-5d1f064ec92f, viewed); R-20251023-002 (EV-R-20251023-002-a) | RESOLVED | The screenshot shows the watchlist-channel post headed "23-Oct-2025" with a time-only stamp of 22:49. He reposted it to the review channel at 11:02 HKT on 24 October, so it was written at 22:49 HKT on 23 October, which is 10:49 ET during the 23-Oct session. "琴日無做過D 咩good trade" (yesterday I made no good trade) therefore refers to 22-Oct, the session of R-20251023-002, where he took one or two small winners and finished early. The two agree once "good trade" means a quality trade, not a winning one. The stage 1-2-3-4 text is general commentary written during the 23-Oct session; its "no good trade" clause belongs to SES-20251022. |
| ESC-TB-S-2024-12-a-01 | S-20241209-001, S-20241210-001 to S-20241210-004 (EV-S-20241210-001-a, EV-S-20241210-004-a; IMG-e538757f667b); EV-R-20250124-013-a, EV-R-20250124-014-a, EV-R-20250502-012-a, EV-R-20250502-016-a, EV-R-20250530-006-a | RESOLVED | The reading ‘the same price-action reading also applies in pre-market’ is supported. His later premarket reads use the regular-hours vocabulary: weak price action, holding a range, tight near the low, the 2-minute bar low holding. The reading ‘only price action matters in pre-market’ is contradicted by his use of the daily chart and news in premarket preparation (KR-0120, KR-0211, KR-0219). The lesson-3 class content is not in the messages. |
| ESC-TB-S-2025-01-a-01 | S-20250105-019 to S-20250105-027, S-20250106-001 to S-20250106-005 (EV-S-20250106-001-a, EV-S-20250106-004-a) | RESOLVED | INFERRED, MEDIUM. The 02:35 HKT messages ("May be next time i group all the question and answer / I won't reply like this", with a burn-out reason) came six hours after two unanswered requests that evening: STU-006's tape-confirmation question (S-20250105-020) and STU-007's goals-document request (S-20250105-021 to S-20250105-027). They followed a day of one-by-one answers to STU-006 and address that day's flow of questions collectively. The only acknowledgement came from STU-007 ("ok"). Neither pending question is answered in the archive. |
| ESC-TB-S-2025-01-a-02 | S-20250102-001 to S-20250102-004 (EV-S-20250102-003-a) | RESOLVED | "Yes / Keep 住有" answers ‘is someone impersonating you?’. "keep住有" is the Cantonese continuous form: ‘there keep being [such accounts]’. Housekeeping only; no trading content. |

## 7. Open questions and evidence gaps

Ranked by decision impact. These feed Phase 6 validation. Each row says what later evidence would settle the question. The table keeps the state at the freeze; the answers are in the section ‘Later evidence’.

| Rank | Question | Register entries | What would settle it | Impact |
|---|---|---|---|---|
| 1 | When does he bank a spike, and when does he hold on the bar stop? | CON-160, CON-250, CON-205, CON-044 | For each exit, record the distance to the bar-low stop, whether volume sustained, the daily room, and his own label. Then test whether the blow-off condition separates praised holds from regretted exits. | high |
| 2 | When is an entry before the trigger acceptable? | CON-141, CON-208, CON-239 | For each early entry, record the invalidation distance (ticks, or one bar), the tape at the level and the index state, and compare with waited entries. | high |
| 3 | 1-minute or 2-minute bar for the stop and the trigger? | CON-041, CON-084, CON-142 | Tag the bar timeframe he names with stock speed (low float or large cap), setup and side. | high |
| 4 | Day 1 or Day 2 after a daily turn? | CON-005, CON-081, CON-102, CON-212, CON-284 | Classify daily-turn trades by day count and trigger (a fresh failure at the top, or a chase), with results. | high |
| 5 | Which x2 volume bar is the capitulation, and what marks the right side of the V? | CON-203, CON-285 | Record bar-by-bar volume multiples and the entry bar on capitulation longs. | high |
| 6 | Which news gaps are tradable for a capitulation or an opening drive? | CON-120, CON-204, CON-273, CON-127 | Record the news type (earnings, offering, "Tier 1", crash), gap size and daily support for each news-gap trade. | high |
| 7 | Where does ‘short every setup’ end? | CON-286, CON-164 | Record the day count and extension at each repeated short, and whether he states a stopping point. | high |
| 8 | Is the daily loss cap honoured? | CON-042 | Record the cap grade on loss days and whether he stopped at it. | high |
| 9 | When does relative volume replace the x2 rule in crowded or very large names? | CON-202 | Record the name's usual volume, its float and the multiple at the turn for each capitulation entry without x2. | high |
| 10 | On poor days, is "smaller" about risk or about share count? | CON-062, CON-043, CON-301 | Collect size statements with stock price and stop distance on dull days. | medium |
| 11 | When to stop: clock, opportunity or fatigue? | CON-040, CON-083, CON-302 | Collect stated stop times and their reasons. | medium |
| 12 | Is there a pre-open sign of a one-way trend day? | CON-181 | Collect the days he calls one-way, with their daily and premarket features. | medium |
| 13 | Do overnight swing holds persist after November 2025? | CON-082, CON-263 | Holdout statements and trades with overnight holds. | medium |
| 14 | Taxonomy residues | CON-207, CON-215, CON-225, CON-275, naming in CON-002 | Label usage in later reviews. | low |
| 15 | Escalation residues | ESC-DB-S-01-01, ESC-DB-S-01-03, ESC-DB-S-05-02 | Only new archive material (class slides, a voice transcript, price data) would settle them. | low |

Evidence gaps:

- **Outcomes are mostly missing.** No OPEN timing question can be tested on results from the training archive. Most trades carrying the labels concerned have no documented result (for example, 83 of 107 breakdown trades, CON-237).
- **The register's explanation types are researcher judgement.** Oliver supplies the reconciling condition in only 12 entries.
- **The 9 methodology escalations already UNRESOLVED in `01_Data/Escalations.jsonl` are not re-opened here.**

<!-- later-evidence:start register -->
## Later evidence (December 2025 to June 2026)

The 53 contradictions that were open at the freeze were compared with all later evidence. 6 are settled, 18 lean to one side, 18 are still open, 10 had no new evidence and 1 was an extraction error that has since been corrected. ‘Settled’ needs a condition that he states himself or keeps to on several dates; one trade settles nothing. The status line of each block keeps the state at the freeze, and a line ‘Later evidence’ below it gives the new one.

| ID | Tension | By June 2026 | Which side, or what decides |
|---|---|---|---|
| CON-082 | [Swing trading: "I don't know how" (2025-08) versus overnight holds as a playbook (2025-11)](Strategy_Evolution.md) | settled | Day trade first; swing when day trading stops paying |
| CON-120 | [Capitulation with news: avoid, or trade?](Stock_Selection.md) | settled | Tradable but hard; no news is the easy case |
| CON-127 | [Offering gap-downs: bounce or continuation?](Stock_Selection.md) | settled | Price versus offering price decides |
| CON-160 | [Hold winners on the bar stop versus sell the first spike (cross-setup)](Exit_Logic.md) | settled | Remaining reward decides: far, hold bar stop; near, take |
| CON-204 | ["No news" as a must versus a winning capitulation long on a news gap](Setups/SET-CAPITULATION.md) | settled | No news is preferred, not a must |
| CON-250 | ["Hold it" with the bar low vs selling into the first spike](Setups/SET-BREAKOUT-LONG.md) | settled | Remaining reward decides: far, hold bar stop; near, take |
| CON-002 | [daily over-extended vs daily capitulation](Setup_Taxonomy.md) | leans to one side | Different: capitulation adds a climax to over-extension |
| CON-004 | [capitulation short timing](Setup_Taxonomy.md) | leans to one side | Wait for the back side on daily capitulation shorts |
| CON-021 | [‘Context is not the trigger’ versus index-timed entries](Decision_Hierarchy.md) | leans to one side | A: index picks focus, the stock's own break triggers |
| CON-040 | [How long to trade: stop around 10:30, or keep trading?](Risk_Management.md) | leans to one side | B: keep trading while setups last |
| CON-083 | [Trading window: end at 10:30, or trade to 1:30](Strategy_Evolution.md) | leans to one side | B: no fixed end while setups remain |
| CON-086 | ["Back side": intraday lower highs, a 2-minute breakout, a daily prior-bar-low break, or the first big red bar](Strategy_Evolution.md) | leans to one side | Daily sense: prior daily bar low break |
| CON-103 | ["Back side": a prior-bar-low break or intraday lower highs?](Market_Context.md) | leans to one side | A: daily back side needs a prior daily bar low break |
| CON-181 | [No chase versus regret over one-way moves that never bounce](No_Trade_Conditions.md) | leans to one side | A: do not chase the extended leg; wait for a bounce |
| CON-203 | [Volume x2 as the entry signal versus ‘the real capitulation volume comes later’](Setups/SET-CAPITULATION.md) | leans to one side | Volume x2 arms the trade; a turn confirms |
| CON-205 | [Quick EMA/VWAP targets versus holding for more](Setups/SET-CAPITULATION.md) | leans to one side | Scale out at EMA and VWAP, keep a runner |
| CON-225 | ["Bouncy ball" at a low on a long versus ‘not bouncy ball, price rejection’](Setups/SET-BOUNCY-BALL.md) | leans to one side | B: a weak stall at the low means short |
| CON-254 | [The preferred late form vs his early finish](Setups/SET-RANGE-AT-TOP-BREAKOUT.md) | leans to one side | Later setups are traded and worth staying for |
| CON-263 | [Day-trade exits versus holding the multi-day breakout as a swing](Setups/SET-MULTIDAY-BREAKOUT.md) | leans to one side | Entry chart sets the exit chart |
| CON-273 | [Crash gap-downs: the drive is ‘hard to guess’ vs the Tier 1 gap makes it "more likely"](Setups/SET-OPENING-DRIVE.md) | leans to one side | A: do not guess; act on the first move |
| CON-285 | [‘Wait for volume x2’ versus a loss taken on volume x2](../03_Visual_Library/Comparative_Cases/README.md) | leans to one side | x2 is needed but not enough |
| CON-286 | [‘Short every setup’ versus "don't chase shorting in day 3"](../03_Visual_Library/Comparative_Cases/README.md) | leans to one side | Short each fresh setup; never chase an extended leg |
| CON-323 | [琴日 ("yesterday") relative to which day?](Trading_Glossary.md) | leans to one side | A: usually the session being reviewed |
| CON-325 | ["bouncy ball" names opposite directions and a contrast case](Trading_Glossary.md) | leans to one side | Label means consolidation shape; direction follows the break |
| CON-005 | [daily turn timing](Setup_Taxonomy.md) | still open | – |
| CON-041 | [Trailing stop timeframe: 1-minute or 2-minute bar?](Risk_Management.md) | still open | – |
| CON-081 | [Day 1 or day 2 as the attack day, across 2024-12 and 2025-09](Strategy_Evolution.md) | still open | – |
| CON-084 | [Bar-low stop: 1-minute or 2-minute](Strategy_Evolution.md) | still open | – |
| CON-085 | [Capitulation short: a checklist in 2025-01 and 2025-07, ‘I cannot short the top’ in 2025-10](Strategy_Evolution.md) | still open | – |
| CON-102 | [Day 1 or day 2: which is the attack day after a daily turn?](Market_Context.md) | still open | – |
| CON-126 | [Strongest in the group versus the laggard](Stock_Selection.md) | still open | – |
| CON-141 | [Wait for the break versus enter before it](Entry_Logic.md) | still open | – |
| CON-142 | [A 1-minute or a 2-minute trigger bar](Entry_Logic.md) | still open | – |
| CON-161 | ["You don't need to watch tape for exit" versus tape exits at levels](Exit_Logic.md) | still open | – |
| CON-208 | [Buy the exact bottom versus wait for the right side of the V](Setups/SET-CAPITULATION-LONG.md) | still open | – |
| CON-212 | [Day-1 attack on CRML versus the stated Day-2 preference three weeks earlier](Setups/SET-DAILY-OVEREXTENDED-TURN.md) | still open | – |
| CON-215 | ["Anti" as a setup name versus "Anti" as a title on losing trades](Setups/SET-ANTI.md) | still open | – |
| CON-237 | [‘Short breakdown higher win rate’ versus a record of failed breakdowns](Setups/SET-BREAKDOWN-SHORT.md) | still open | – |
| CON-249 | [No breakout long on gap-up daily runners vs QBTS 2024-12-10](Setups/SET-BREAKOUT-LONG.md) | still open | – |
| CON-277 | [Range scalps: a low-grade fallback vs a deliberate source of income](Setups/SET-RANGE-SCALP.md) | still open | – |
| CON-284 | [‘I earn on Day 2’ versus a very strong first-day-turn bias](../03_Visual_Library/Comparative_Cases/README.md) | still open | – |
| CON-301 | [‘Go smaller when there is no opportunity’ versus "the beauty of sizing up" three days later](Exceptions_and_Contradictions.md) | still open | – |
| CON-042 | [Stated daily loss caps versus documented losses above them](Risk_Management.md) | no new evidence | – |
| CON-043 | [Reduce size after losses, or keep A+ size regardless of recent losses?](Risk_Management.md) | no new evidence | – |
| CON-062 | [Sizing down after losses: endorsed vs criticised](Psychology.md) | no new evidence | – |
| CON-122 | [Holding up while peers fall: short or long?](Stock_Selection.md) | no new evidence | – |
| CON-207 | [Capitulation short label on a fast bounce into resistance](Setups/SET-CAPITULATION-SHORT.md) | no new evidence | – |
| CON-275 | [Which daily-capitulation plan is ‘the best case lance really like’?](Setups/SET-OPENING-DRIVE-FAILED.md) | no new evidence | – |
| CON-302 | [Tired or unwilling: stop trading, or "be professional"](Exceptions_and_Contradictions.md) | no new evidence | – |
| CON-322 | [食 has three or four senses](Trading_Glossary.md) | no new evidence | – |
| CON-324 | ["A", "A+" and "tier" are used for different things](Trading_Glossary.md) | no new evidence | – |
| CON-326 | ["bounce short": 2024 numbered play or a 2025 borrowed mindset](Trading_Glossary.md) | no new evidence | – |
| CON-228 | [Extracted trade directions that conflict with the original text or chart](Setups/SET-BOUNCY-BALL.md) | an extraction error, since corrected | – |

### New contradictions

Six more were found while the later evidence was compared with the frozen rules. CON-420 to CON-422 are in [Support_After_a_Fall.md](Support_After_a_Fall.md), CON-430 and CON-431 in [Later_Evidence.md](Later_Evidence.md).

### CON-400 · Cut at once when wrong versus capitulation starter lots with no hard stop
- **Position A:** If price does not go his way straight after entry, he cuts on the spot (31 January, said of entries made while watching the book).
- **Position B:** On IBRX (24 March) two 400-share lots had no stop order, the second bought lower; he says he allowed 1 to 2 dollars.
- **Possible explanation:** He gives timing difficulty and small starter size as the reason. No rule says which entries may be held against him. The frozen stop rules do not provide for this.
- **Evidence:** EV-S-20260131-028-a, EV-R-20260325-031-a, EV-R-20260325-019-a, EV-R-20260325-025-a
- **Status:** OPEN (impact on decisions: high)

### CON-401 · Wait for volume capitulation versus buying a fall without it
- **Position A:** When price is very over-extended and capitulating, "i must wait for vol capi to signal me to entry" (RERE, 11 March).
- **Position B:** He bought JOBY for a bounce although there was no capitulation (29 January), and IBM as over-extended enough, with no tape support and 400 shares (23 April).
- **Possible explanation:** Possibly a smaller bounce scalp has a lower bar than a full capitulation trade. He does not state this. Continued as CON-421 in Support_After_a_Fall.md.
- **Evidence:** EV-R-20260312-004-a, EV-S-20260130-007-a, EV-R-20260424-005-a, EV-R-20260424-012-a
- **Status:** OPEN (impact on decisions: high)

### CON-402 · Daily bias fixes the side versus planning both sides at the open
- **Position A:** With a failing daily history and a gap down, TPET was to be shorted only (4 March).
- **Position B:** He planned long above or short below the range (GUTS), planned both sides and bought OLMA after a huge daily gap down, and in June said a very strong open drive should be followed.
- **Possible explanation:** Possibly one side only when daily history, gap and day count all agree. The June answer lets the open override a higher-timeframe bias.
- **Evidence:** EV-R-20260305-013-a, EV-R-20260130-008-a, EV-R-20260310-010-a, EV-R-20260310-023-a, EV-S-20260607-003-a
- **Status:** OPEN (impact on decisions: high)

### CON-403 · Buy the first drive into daily support versus wait and short the bounce
- **Position A:** He bought into the fall at daily support: PSTG with a resting bid (3 December) and DVLT at 0.8701 (23 December).
- **Position B:** On NFE (18 March) the drive into daily support was too over-extended; his read was to wait for a bouncy ball and short, not buy the touch.
- **Possible explanation:** The conditions that separate these are not stated. This is the gap the blind test exposed. Continued as CON-420, with more cases, in Support_After_a_Fall.md.
- **Evidence:** EV-R-20251204-022-a, EV-R-20251224-004-a, EV-R-20260319-006-a, EV-S-20260319-070-b
- **Status:** OPEN (impact on decisions: high)

### CON-404 · A tight stop as grounds for size versus tight stops that shook him out
- **Position A:** On TPET the whole-dollar level allowed an exit at 0.9950 or 0.9900, so he could be relatively aggressive (5 March).
- **Position B:** He faults a 1-minute bar stop on TTD and a 2-minute bar stop on HUMA; with huge potential reward the risk should sit at the day low.
- **Possible explanation:** Likely different cases: a level break with a near invalidation, against a capitulation or trend with large reward. INFERRED; he gives no single rule.
- **Evidence:** EV-R-20260306-010-a, EV-R-20260227-009-a, EV-R-20260321-008-a
- **Status:** EXPLAINED (impact on decisions: medium)

### CON-405 · Bouncy ball short daily condition versus the A+ NFE case
- **Position A:** The frozen bouncy ball rules ask for a gap down or an over-extended up move (with a listed intraday run-up exception).
- **Position B:** NFE, graded A+ (18 March), was in a daily downtrend with neither; DVLT (9 January) faded a gap up. Older examples point the same way: ABR (21 February 2025) and NU (15 November 2024) had neither, as far as their charts show.
- **Possible explanation:** The daily condition cannot be mandatory. What replaces it, perhaps a drive into support then a consolidation, is not stated.
- **Evidence:** EV-R-20260319-001-a, EV-R-20260319-004-a, EV-R-20260110-004-a, EV-R-20250222-009-a, EV-R-20241116-009-a
- **Status:** OPEN (impact on decisions: medium)
<!-- later-evidence:end register -->

## Related documents

- Source documents of the contradiction blocks:
  - methodology: [Setup_Taxonomy.md](Setup_Taxonomy.md), [Market_Context.md](Market_Context.md), [Stock_Selection.md](Stock_Selection.md), [Entry_Logic.md](Entry_Logic.md), [Exit_Logic.md](Exit_Logic.md), [Trade_Management.md](Trade_Management.md), [Risk_Management.md](Risk_Management.md), [No_Trade_Conditions.md](No_Trade_Conditions.md), [Psychology.md](Psychology.md), [Strategy_Evolution.md](Strategy_Evolution.md);
  - setups: [Setup_Encyclopedia.md](Setup_Encyclopedia.md) and the setup entries in `Setups/`;
  - chart cases: [Comparative cases](../03_Visual_Library/Comparative_Cases/README.md).
- Working notes and the escalation table: `08_Intermediate/Synthesis/P5-EXC/notes.md` and `08_Intermediate/Synthesis/P5-EXC/escalations.md`.
