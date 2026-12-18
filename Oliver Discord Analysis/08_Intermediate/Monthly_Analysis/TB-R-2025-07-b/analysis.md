---
batch_id: TB-R-2025-07-b
role: journal-analyst
period: reviews of 21, 23, 24, 25 and 29 July 2025 (posted 22-30 Jul HKT)
---
# TB-R-2025-07-b analysis

Scope: 152 owned review messages in 5 blocks, 5 trading sessions, 12 trade records, 73 evidence items. All five blocks start with Oliver's date header, so trading dates come from headers and agree with the chart dates. Every account is retrospective (written after the close); I flag it in each record. Reviews are Oliver's own selection of cases (selection bias): the sessions here show his clean examples and a few self-criticisms, not a random sample of days.

## Sessions at a glance
| Session | Block | Type | Main content |
|---|---|---|---|
| SES-20250721 | RB-20250722-01 | daily_review | OPEN "A+ daily capi" (short only after the crush), OP skipped (broker restriction), P&L and commission arithmetic |
| SES-20250723 | RB-20250724-01 | daily_review | IXHL: multi-day strong low-priced stock, 0.91 breakout, tight range under 0.95, long-short-long |
| SES-20250724 | RB-20250725-01 | case_study | ESPR capitulation and the 4-point checklist |
| SES-20250725 | RB-20250728-01 | daily_review | ABSI opening drive: short the open, long the bottom, weak trade management |
| SES-20250729 | RB-20250730-01 | daily_review | TLRY daily capitulation + opening drive failed turn long |

## Candidate principles (all MEDIUM unless stated; evidence IDs given)
### 1. Do not short above VWAP unless it really capitulates (HIGH)
- Rule "as lance said, if above vwap, don't short it unless it really capitulate" (EV-R-20250722-006-a), attributed to lance; the ESPR checklist requires price "far away from ema vwap" (EV-R-20250725-005-a). Explicit rule plus a consistent example in a second session, hence HIGH. Classification EXPLICIT.
- Application: on OPEN he said "I still don't think short is a good decision now" during the 3-leg push (EV-R-20250722-010-a) and "wait for the backside" (EV-R-20250722-004-a); the 4.40 peak followed (post-outcome).
- Counterexample / qualifier placed here: "lance still play some kind of 3 leg over extended and turn" (EV-R-20250722-008-a): a short in a 3-leg push is not forbidden; the condition is a turn. Also, Oliver admits the following pullback was "impossible to catch" (EV-R-20250722-016-a), so waiting cost him the first part of the move.
- Condition for A+: real capitulation, "2x vol spike, 2x bar spike" (EV-R-20250722-012-a, -013-a). Multiplier base not defined (open question).

### 2. Four-point capitulation checklist (HIGH)
- "一個好既capitulation 我發現一定一定要哂呢4點": daily capitulation into daily resistance; no news; price really capitulating far from EMA/VWAP; volume x2 x3 (EV-R-20250725-005-a). Extras: big float, not low float; volume OK to play big; tape (EV-R-20250725-007-a).
- Consistent with OPEN 21-Jul (A+ daily capi, vol spike, far from VWAP). HIGH on rule plus a consistent example from another session.
- Counterpoint inside the batch: Oliver says many failed capi trades lack price capi, volume capi, or ignore news (EV-R-20250725-009-a). That is a statement about others, not tested on data here.
- The ESPR "No news" annotation sits on a screenshot headed June 9th; "No news" is Oliver's conclusion, not shown by the image.
- Whether Oliver traded ESPR is not stated; the trade record is `unclear`.

### 3. Strong low-float stocks: breakout long or dip long (MEDIUM)
- "low float long: ... confirm daily is strong intraday is strong then you only can do: 1 breakout long 2 dip long" (EV-R-20250724-041-a). Day-1 small, super high volume names should be watched for a daily bouncy ball near the high (EV-R-20250724-003-a); "normally they will attack again in only 2-3days" (EV-R-20250724-010-a).
- Example IXHL (single stock, single session): bouncy ball under 0.91, target = range (0.91 + 0.04 = 0.95, EV-R-20250724-020-a), tight range under 0.95 with no price rejection, breakout with volume, then "vol spike, then sustain is key" (EV-R-20250724-033-a).
- Counterexample to check: "in strong stock, intraday strong the dip ever work" (EV-R-20250724-023-a) is an absolute claim from one dip; no failed dip is shown in this batch. The capitulation play requires big float (principle 2), so the two rules apply to different float classes.

### 4. Trade management and sizing (MEDIUM)
- ABSI: short the open (30k) and long the exact bottom (20k), "4.5k profit", but "my trade management very very bad", "i cut my size very quick to underperformance", "still have problem in trading management holding winning size longer" (EV-R-20250728-011-a, -013-a, -015-a, -020-a).
- IXHL: sized down a lot "because of yesterday"; could have been a 20k day at usual size (EV-R-20250724-040-a). The reference of "yesterday" is unclear (ESC-TB-R-2025-07-b-02).
- OPEN: "can be easily 5k or 10k but i only won 2k" (EV-R-20250722-029-a). Three sessions in this batch show the same self-critique (partial size / early exit); recurring theme, but all are Oliver's own statements.

### 5. Opening-drive plays (MEDIUM)
- TLRY: daily capitulation downside into daily support, then "opening drive failed turn long opp / just buy the break prior bar high", target the pre-market range 0.60-0.62 (EV-R-20250730-010-a, -013-a). The execution replay (IMG-1842e1a455aa) shows buys about 0.577-0.580 and sells about 0.6005-0.6065, inside the stated target; no amount stated.
- ABSI: gap-down onto 2.6 daily support; short the open drive, buy the support wick. Two different directions in one session, anchored to the same level.

### 6. Finding the trade is the hard part (MEDIUM)
- "what i did is stilll easy... but most difficult part for beginners is how to find this stock on time" (EV-R-20250730-014-a); at least 50% of total profit from classic setups and scanner-setting advice (EV-R-20250728-023-a, -024-a). Oliver also says the ABSI trade is "quiite easy" and that a student took the same trade (EV-R-20250728-016-a: UNVERIFIED relay; no student-channel match for ABSI).

## Trades and outcomes (stated only)
- OPEN short after the crush: "i only won 2k" (win, stated). Entry price, time and size not stated.
- Day P&L: Tradervue cards show 2,996.85 (42 trades, 740,598 shares) and 1,545.59 (72 trades, 1,140,102 shares); Oliver's commission arithmetic (0.0005 per share) is his own assumption.
- IXHL: three marks (L ~1.00, Short ~1.04, Long ~0.93-0.94) on the chart; no P&L stated; "20k day" is hypothetical.
- ABSI: aggregate 4.5k; not split per leg.
- TLRY: no amount; chart sells above buys (result win, basis chart, MEDIUM).

## Missed / watched
- OP (21-Jul): "OP is the one bouncy ball at high and break"; not traded because of a Schwab restriction on sub-$1 stocks; hypothetical "earn another 2k easily" is hindsight.
- Early OPEN short during the 3-leg push: rejected by Oliver.

## Psychology and risk
- Broker risk: reports that Schwab bans sub-$1 trading; plans to wait for Webull or another broker; trades "assuming paid commission" to limit volume (EV-R-20250722-047-a).
- Commission thought experiment: gross 8k with 2k commission possible if he played bigger (speculation).

## Terminology
- capi / capitulation (daily capi, "capitulation upside", "capitulation down side"); bouncy ball (OPEN at the 3.90 bid, IXHL under 0.91, OP at the high); backside; opening drive / opening drive failed turn; 3 leg push up; eat all leg; BB upper to lower (BB = Bollinger band); 至愛 = favourite; 哂 = all; 只少 = at least.
- "0.4" in the IXHL notes means about 0.04 (inferred from 0.91 + 0.4 = 0.95).

## Contradictions and tensions
- Capitulation play needs big float (R-20250725-007) while the IXHL/OP/low-float plays are long-biased low floats: different setups, not a conflict.
- "Don't short above VWAP" (R-20250722-006) vs lance's "3 leg over extended and turn" (R-20250722-008): qualifier, not contradiction.

## Open questions and escalations
- ESC-TB-R-2025-07-b-01: OPEN short entry reference (3.90 bid) not pinned down.
- ESC-TB-R-2025-07-b-02: "yesterday" in R-20250724-040.
- Multiplier base for "2x vol spike, 2x bar spike" is undefined.
- "tlrt" (R-20250722-042) probably a typo for TLRY; not recorded as a ticker.
- Chart status lines on several 2m images are later than the last drawn bar (leak); recorded as flags only.

## Temporal notes
- No record is PRE_DECISION: Oliver dates no plan or level before the decision. Levels such as 0.91, 0.95, 2.6 and 0.60-0.62 are stated in retrospective posts.
- POST_OUTCOME items: P&L statements (OPEN 2k, ABSI 4.5k, day cards), the pullback "impossible to catch", the 20k hypothetical.
- Chart leaks: IXHL daily images carry the 23-Jul status line and 1.01 tag; ABSI daily image already draws the 25-Jul bar; ESPR daily image draws the full 24-Jul bar.
- Hindsight flagged: OP "earn another 2k easily"; IXHL "20k day"; OPEN "5k or 10k".
