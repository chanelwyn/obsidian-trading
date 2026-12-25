---
title: CMP-2 comparison of Chan's notes with the archive
type: comparison
task_id: CMP-2
status: draft
tags: [oliver-research, comparison]
---
# CMP-2: Chan's notes against Oliver's posts and our reconstruction

Claim records are in `CMP-2.jsonl` (cited below as #n). Replay lines are in `CMP-2_replays.jsonl`. No note was changed. This compares documents with evidence; it is not trading advice.

## Counts

| Verdict | Claims |
|---|---|
| CONFIRMED | 78 |
| OVERSTATED | 60 |
| OWN_ADDITION | 36 |
| CONTRADICTED | 23 |
| NOT_FOUND | 12 |
| Total | 209 |

Counts and seven records were corrected in the final audit (rows CMP in `P9-AUD-F_edits.jsonl`, and #116).

Against our reconstruction: same 89, differs 111, missing 9. Several CONTRADICTED verdicts are about example facts (date, direction, context or a note link), not about method. ‘Differs’ also covers claims that neither he nor we make.

## Setup cards: where they match, and where they are stricter, looser or added

| Card | Our setup | Matches | Stricter than him | Looser than him or missing | Chan's own |
|---|---|---|---|---|---|
| 1 Bouncy Ball | SET-BOUNCY-BALL-SHORT (title says two-sided: SET-BOUNCY-BALL) | break of the base, weak bounce, prior down-leg | SSR must be off; lower high required; confirmed breakdown only | no gap-down or daily over-extension filter (#19); no long side | unrealised P&L rule |
| 2 Opening Drive | SET-OPENING-DRIVE | premarket and opening-range breaks, no chasing | A+ daily required; sector and SPY must agree | no gap or premarket-agreement filter (#32) | unrealised P&L rule |
| 3 Daily Bar Turn | SET-DAILY-OVEREXTENDED-TURN | prior daily bar break, failed opening strength | never front side; lower high plus lower low first | short only; he trades the long mirror | scaling and P&L rules |
| 4 Breakout Long | SET-BREAKOUT-LONG, SET-RANGE-AT-TOP-BREAKOUT | level break, tight base, quick follow-through | every context item required; held ask and repeated tests required | stops wider than his breakout-bar low | ‘institutional’ story |
| 4 Multi-Day Continuation | SET-SECOND-DAY-PLAY, SET-MULTIDAY-BREAKOUT | strong day 1, quiet day 2, level break | strong regime and index conditions | no short mirror; no day-3 chase warning (#102) | institutional and bull-market priority |
| 5 Offering Price Anchor | none (KR-0216, KR-0404) | offering price as target; long possible there | confirmation before long; reversal-candle trigger | no warning against a short-only bias (#113) | two-trades wording, checklists |
| 6 Trapped Gap | none | trapped buyers, stop location | catalyst, failed reclaim and tape required | no prior breakout day; no far-gap case (#129, #130) | stops, targets, examples |
| 7 Capitulation Long | SET-CAPITULATION-LONG | climax, turn, EMA and VWAP targets | never add lower; no trade without 2x volume; confirmation always | gap-fill target is not his | checklists |

Every card cites a ‘Combined Setup File’ that is not in the repository, so nothing that rests only on it could be checked. Line 17 of the Trapped Gap card starts `chane# Trapped Gap`, so the heading does not render.

## Differences that would change a trading decision

1. **Trapped Gap entry.** The card requires a failed bounce and reclaim (#132, #137). His TME short was taken as the stops fired at the open (EV-R-20260318-019-a, EV-R-20260318-023-a).
2. **Trapped Gap disqualifier.** A gap far below the stops may make holders wait or buy more (#130; EV-R-20260318-015-a). The card does not have this.
3. **Adding lower.** The capitulation card says never average into a falling knife (#148). On IBRX he bought a second starter lot lower, with no stop until a double-volume bar (EV-R-20260325-019-a, EV-R-20260325-031-a). The size was small and planned. This is one late case.
4. **When a daily turn may be shorted.** The card waits for a lower high and lower low (#63). He also shorts failed opening drives before the daily break, and tops from tape (EV-R-20250912-020-a, EV-R-20240830-007-a).
5. **Bouncy ball filter.** Without a gap down or daily over-extension he says he will not look for the short (#19; EV-S-20251001-006-a). The card would let through trades he would skip. Stated once.
6. **Offering price.** The card leads with a short from well above the price. He says offering gap-downs usually open around it, and dips can bounce easily (#112, #113; EV-R-20251029-019-a, EV-R-20251224-015-a, EV-R-20260130-019-a).
7. **Anticipation.** ‘No trigger, no entry’ is stricter than him; he documents entries inside the base and before the break (#9; EV-R-20250107-027-a, EV-R-20241213-013-a).
8. **Breakout stop.** Consolidation low, VWAP or swing low is wider than his usual 1-minute breakout-bar low or one tick under the level (#77; EV-R-20241111-012-a, EV-R-20241115-023-a). This changes size.
9. **Opening drive qualification.** An A+ daily is not required, but a gap through a daily level with a premarket pointing the same way is (#28, #32; EV-R-20240922-001-b, EV-R-20250502-017-a).
10. **A-grade only.** The Daily Operating System allows only A-grade market and setup. His grades run down to C, which he still trades small (#161; EV-R-20250307-015-a).

## Chan's live-trading and review notes

The three live-trading notes are Chan's own routine (all OWN_ADDITION, #161 to #182). Most matches him. Stricter than him: A-grade only, a catalyst for every name, no early entry, no position without a stop, no unplanned scaling. Different in emphasis: weekly win rate and average R (he says he seldom checks win rate and works from stop distance). The `04 Review/` notes make no claim about Oliver's method.

## Example replays that need correcting

| Note | Problem |
|---|---|
| RLAY 2024-09-11 | Says strong daily uptrend and price held near highs. The chart shows an overnight gap down from about 8.9 to 7.1; the flat top formed after the open (IMG-66c27c00c79f). |
| TIGR 2024-10-04 | 4 October is a second-day play he missed. The premarket-resistance and breakout-volume reasons belong to 3 October (EV-R-20241004-017-a, EV-R-20241005-004-a). |
| KWEB TAL 2024-10-01 | The session is 30 September. He lost big shorting TAL's front side, which the note omits (EV-R-20241001-023-a). |
| ASML 2024-10-15 | He calls it "ASML is hard money" and not for beginners; he bought 20 shares before any turn (R-20241016-026, EV-R-20241016-018-a). |
| VIPS 2024-08-20 | The heading says 2026-08-02; the note is otherwise a blank template. |

Benchmark links in the cards that point the wrong way: QBTS 2024-12-19 (a bottom long, not a short), TIGR 2024-10-04 (not a bouncy ball or opening drive), CPRI Day 3 (a missed short under a long card), ZONE 2025-11-11 (session 10 November; a losing opening-drive short), RDDT (a first pullback) and DRUG (missed, outside his playbook). Several ‘Examples’ links have no note.

Replay list: NWL, LAZR, KWEB, TAL, QBTS, OPEN, ORBS, NFE 03-19, CODX, RXRX, XPEV, NAK, ESPR, BULL and CORT are HKT posting dates, one day or more after the session. JBLU 2025-10-30 matches nothing (2024-10-30 is likely). SMR 2024-09 matches nothing (2024-10-23 suggested). NFE and ORBS appear twice. CPRI, the two TIGR lines and CAN need the care noted in their `problem` fields.

## The two cards without a matching setup

**Trapped Gap: yes, it deserves a setup page, at LOW to MEDIUM confidence.** He teaches it as gap analysis (EV-R-20260318-025-a) and shows two wins: TME 2026-03-17 (TRD-20260317-TME-01) and DVLT 2026-03-19 (TRD-20260319-DVLT-01). It has its own qualification (breakout buyers whose stops can be located), its own trigger (the open at or under those stops, or a premarket support break) and its own exception (a much larger gap). Limits: two cases, one week, both from the former holdout, and no stated stop rule. The name ‘Trapped Gap’ is not his. BMEA's ‘Tier 1 gap’ (EV-R-20251008-003-a) is a related idea about trapped holders.

**Offering Price Anchor: no, not as its own setup.** It is real and recurring (CODX 2025-10-28, CLF 2025-10-30, SIDU 2025-12-23, JOBY 2026-01-29, LAES 2026-03-16, SIDU 2026-04-20), but it is news that fixes a target or floor. The entries come from breakdown, capitulation or failed opening-drive triggers. It suits a short playbook section under news (extending KR-0216 and KR-0404), with priced offerings separated from at-the-market offerings. ‘Institutional equilibrium’ is not his idea.

## Gaps in our reconstruction (every `missing`)

| # | Gap | Evidence |
|---|---|---|
| 125, 126 | Gap analysis of trapped buyers as a setup | EV-R-20260318-009-a, EV-R-20260318-025-a |
| 128, 129 | The stop level sits under the breakout day; a high-volume breakout creates the trapped buyers | EV-R-20260318-004-a, EV-R-20260320-007-a |
| 130 | A much larger gap is a different case | EV-R-20260318-015-a |
| 133, 134 | Triggers: the open itself, or a flat premarket support break | EV-R-20260318-019-a, EV-R-20260320-010-a |
| 136 | Expected forced selling until the stops are used up | EV-R-20260318-023-a |
| 205 | Measured move to locate an exhaustion area (ASML; used again on IBRX) | EV-R-20241016-015-a, EV-R-20260325-021-a |

## Practice Roadmap: levels with no benchmark replay

Levels 5 to 10 have none. Suggestions, chosen for what they show, not for result:

| Level | Session | Trade ID | Chart | Message |
|---|---|---|---|---|
| 5 Opening Drive | NWL 2025-10-31, class example | TRD-20251031-NWL-01 | IMG-8e52fc136ff5 | R-20251101-017 |
| 5 | OKLO 2024-11-15, premarket-low break (win) | TRD-20241115-OKLO-01 | IMG-8a2f5095fb82 | R-20241116-015 |
| 5 | CRML 2025-10-15, chased drive short (loss) | TRD-20251015-CRML-01 | IMG-7d6daca91cbc | R-20251016-003 |
| 6 Order Flow | QBTS 2024-12-12, held ask then flip | TRD-20241212-QBTS-02 | IMG-4dcafa3b3e2f | R-20241213-002 |
| 6 | AIIO 2025-09-26, held ask at 2.50 | TRD-20250926-AIIO-01 | IMG-6af6faee524b | R-20250928-008 |
| 6 | SFIX 2024-09-25, weak tape yet the setup failed | TRD-20240925-SFIX-01 | IMG-f03e4da6a714 | R-20240926-002 |
| 7 Sequences | NFE 2026-03-18, bouncy ball to capitulation | TRD-20260318-NFE-01 | IMG-67a183fa48b7 | R-20260319-005 |
| 7 | ORBS 2026-03-10, rejected short to reclaim long | TRD-20260310-ORBS-02 | IMG-25a7d9a5c994 | R-20260311-008 |
| 7 | CAN 2025-07-15, day-1 breakout to day-2 dip buy | TRD-20250715-CAN-01 | IMG-195c5e350ace | R-20250716-003 |
| 8 Context | NVDA 2025-01-27, leader break (watched) | TRD-20250127-NVDA-01 | IMG-eff7fbb06d2d | R-20250128-016 |
| 8 | RGTI 2024-12-19, weakest of a group | TRD-20241219-RGTI-01 | IMG-9f47ba84f9fc | R-20241220-002 |
| 8 | XPEV 2025-04-07, index panic turned long | TRD-20250407-XPEV-01 | IMG-d4ee2f30191d | R-20250408-002 |
| 9 Management | SNOW 2024-09-25, half out, half trailed | TRD-20240925-SNOW-01 | IMG-24d2b046d24e | R-20240926-009 |
| 9 | RXRX 2025-06-06, bar-low trail | TRD-20250606-RXRX-01 | IMG-104c47f649b1 | R-20250607-002 |
| 9 | CAN 2025-07-14, exited early | TRD-20250714-CAN-01 | IMG-35f493e49bfa | R-20250715-003 |
| 10 Mastery | TIGR 2024-10-03, top grade but not held | TRD-20241003-TIGR-01 | IMG-f1a1efb00445 | R-20241004-014 |
| 10 | IBRX 2026-03-24, news, starter lots, volume bar | TRD-20260324-IBRX-02 | IMG-5d6d7eecf7ed | R-20260325-002 |
| 10 | TME 2026-03-17, planned before the open | TRD-20260317-TME-01 | IMG-8be9acfb4491 | R-20260318-005 |

## What was not checked

- The ‘Combined Setup File’, ‘Master Trading System Rulebook’ links and other linked notes that are not among the named files.
- Chart images: only the RLAY chart was opened. Other chart facts come from the chart records.
- NOT_FOUND rests on text searches in English and Cantonese of his messages and evidence records; text inside images and unarchived Patreon or video material was not searched.
- Setup pages were read by section for the relevant setups, not in full.
- Outcomes and fills of the suggested replays were not re-verified, and intraday data for replaying them is not in the archive beyond the posted screenshots.
