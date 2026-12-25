---
batch_id: TB-R-2025-08-a
role: journal-analyst
scope: oliver-review, 2025-08 (part a), training split
---
# TB-R-2025-08-a analysis

## 1. Period summary
- Six review blocks, seven trading sessions: 4-Aug (JOBY, FIG, watchlist), 5-Aug (third-party scan), 12-Aug (MVST, BBAI), 13-Aug (PSKY), 27-Aug (KDP), 28-Aug (OTLK), 29-Aug (OPAD).
- All blocks have Oliver's own date header (trading date = header date). Posting lag is one day (HKT morning after the US session). Block RB-20250805-01 also carries a forward-looking third-party scan for 5-Aug (R-20250805-021 to -027).
- Reviews are Oliver's own selection of cases (selection bias): the batch shows days he chose to explain, with frequent "work really well" or "missed" framing. Nothing here supports performance statistics.
- Oliver's grading labels seen: "Play of the Day" (MVST, 12-Aug), "play of the day OTLK Breakout" (28-Aug), "Multiday breakout play" (JOBY), grades "B" / "C" on his DAS watchlist (meaning undefined), "Anti concept" (PSKY).
- Only a few executions are described. PSKY 13-Aug is the one documented taken trade (two shorts, chart-annotated). OPAD is probably taken but unclear. KDP was not taken, OTLK was missed, MVST/BBAI/JOBY/FIG have no stated execution.

## 2. Candidate principles (each with counterexample directly beneath)
### P1. Daily chart context outranks premarket for stock selection
- Evidence: EV-R-20250805-004-a, EV-R-20250805-005-a ("daily > pre market", EXPLICIT), -018-a; consistent examples on other sessions: EV-R-20250828-009-a (KDP daily capitulation, "can bounce a lot"), EV-R-20250830-003-a (OPAD "Strong daily"), EV-R-20250814-040-a (big picture before the breakout).
- Classification EXPLICIT; confidence HIGH on the statement (explicit rule plus consistent examples from three other sessions), but all are Oliver's selected cases.
- Counterexample / limit: on 29-Aug (EV-R-20250830-005-a) the premarket behaviour after the news ("bounce all day in pre market, not that weak") is used as strength evidence; OTLK on 28-Aug (EV-R-20250829-008-a) is reasoned from the opening drive, 0.93 ask and tape, with no daily statement in the review. So the rule ranks daily above premarket for focus, it does not remove intraday reading.

### P2. Daily set-up plus intraday trigger (break of premarket and daily resistance = chase long)
- Evidence: EV-R-20250805-007-a, EV-R-20250805-010-a (JOBY, chart IMG-06c7a45bff1c: break of 18.47 at the 09:30 bar). One session only: MEDIUM.
- Counterexample: none seen. Not stated whether Oliver traded it; his swing remarks (EV-R-20250805-013-a) say he swings only when intraday aligns with daily and is already winning.

### P3. Capitulation requires over-extension, super big bars and volume about x2-x3
- Evidence: EV-R-20250813-003-a (MVST: over-extended from EMA, vol spike x2), EV-R-20250814-016-a / -017-a / -018-a (PSKY: no super big green, no x2/x3 volume, so no capitulation short), EV-R-20250814-017-b (INFERRED rule). Two sessions, one explicit and one by absence: MEDIUM.
- Limit: BBAI opening drive "capitulation difficult" (EV-R-20250813-006-a) shows the label is applied to opening drives too; criteria for that variant are not given.

### P4. Over-extended stock that has turned: short each breakdown (Anti concept)
- Evidence: EV-R-20250814-021-a, -022-a, -024-a to -027-a (plan), -029-a (executed), -042-a (rule), -043-a (comparison with lance's daily capitulation plays). Single session: MEDIUM.
- Counterexample directly under it: the first short was flattened on a prior-bar-high break (EV-R-20250814-033-a, long-wick bar), so "every breakdown" still needed a stop discipline; and Oliver says he left the second short too early (EV-R-20250814-037-a). The principle is attributed partly to lance, who is not in this batch's evidence.

### P5. Daily capitulation then failed opening drive: buy the break of the 2-minute prior bar high and hold
- Evidence: EV-R-20250828-004-a, -008-a, -009-a (KDP, NOT taken, hypothetical). Chart (IMG-9e0171d2f760) shows a near-all-day climb, a hindsight observation. Confidence LOW-MEDIUM (one hypothetical case).
- Similar structure: OPAD 29-Aug "opening drive into support and failed long" (EV-R-20250830-007-a), same idea at a support line, taken but not held.

### P6. Speed of switching to the day's mover
- Evidence: EV-R-20250829-004-a, -006-a, -015-a (OTLK missed again). One session: MEDIUM (an explicit self-correction, repeated-miss claim rests on "again").

### P7. Short selling and SSR conditions favour longs for Oliver's set-up
- Evidence: EV-R-20250830-009-a, -010-a. CONTEXT_DEPENDENT (his broker/locate conditions, SSR); not a general rule.

## 3. Setups seen (raw labels)
- "Capitulation" (MVST), "opening drive capitulation" (BBAI), "daily capi -> intraday opening drive failed, break above 2min prior bar high long" (KDP), "opening drive into support and failed long" (OPAD), "Breakout" with "0.93 bid boom" (OTLK), "Multiday breakout play" / "swing trade classic setup" / "break pre market and daily resistance chase long" (JOBY), "FIG breakdown 113, 111, 110" and "hold bid" (FIG), "Anti concept" with "lower high" and "range low breakdown short" (PSKY), "long consolidation right below the top" (PSKY long side).

## 4. Decision chains
- PSKY 13-Aug (pre -> during -> post -> retrospective):
  - Pre/plan (retrospective account of the plan): after the first big red bar at ~17.5 wait for a lower high; short the resistance if it forms, else short the range-low breakdown (EV-R-20250814-024-a to -027-a, sketch IMG-b049fd0c7d00).
  - During: "this time is short the breakdown"; first short targets EMA and is flat on a prior-bar-high break; second short re-enters the breakdown (EV-R-20250814-029-a, -032-a to -034-a; chart IMG-0952f436aae7, prices only as chart ranges).
  - Post: "i can't hold to VWAP"; holding the second short would have been 35k (hindsight).
  - Retrospective: size (20k) too big and fast profit made him leave early; big picture before the breakout.
- JOBY / FIG 4-Aug: daily-first selection, then intraday trigger; outcome (setup worked) is POST_OUTCOME; own execution not stated.

## 5. Missed and rejected opportunities
- OTLK 28-Aug missed (status missed); KDP 27-Aug not taken (status watched); PSKY capitulation short rejected (status rejected); FIG "110 normally will miss".

## 6. Risk and psychology
- Exit too early on the second PSKY short because of size and quick profit; self-critique "我都好廢".
- Swing-hold reluctance (EV-R-20250805-013-a): only holds a swing when intraday aligns with daily and is already profitable.
- Frustration and self-blame on OTLK ("too lazy too slow"). Long vs short and EV reasoning tied to SSR fill problems.

## 7. Terminology (original + gloss)
- 食 not used here. "走得太快" = left too quickly. "好廢" = pretty bad/rubbish (self-deprecating). "打穿" = break through. "出入手" = entries and exits.
- "hold bid" = bid that holds price (context-dependent reading). "bid boom" = bids appearing (INFERRED). "capi" = capitulation. "Anti" = Oliver's key buy/sell point concept (definition not given in batch).

## 8. Contradictions and cross-checks
- P1 counterpoints above (premarket used as strength on 29-Aug; OTLK without daily rationale).
- IMG-0952f436aae7 'out' pairing is unresolved (ESC-TB-R-2025-08-a-01).
- Third-party charts (Nate) carry dates 8/04/25 yet Oliver says the scan is for 5-Aug; treated as a post-4-Aug-close scan for the 5-Aug session, UNVERIFIED.
- Cross-channel check (I-10): searches in the student channel and review channel for PSKY, JOBY, OTLK, OPAD, KDP, MVST, BBAI, FIG, PSTV found no other messages for these sessions, so the 'lance' and 'Nate' material cannot be verified from chat.

## 9. Open questions
- Did Oliver trade JOBY, FIG, MVST, BBAI, OPAD? Only PSKY execution is described.
- Meaning of the watchlist grades B/C and 'CS' (a broker or locate service, undefined).
- Units of "20k" and "35k" on PSKY (shares vs dollars).
- Whether the PSKY first short and the 'out' mark correspond (escalated).

## 10. Escalations
- ESC-TB-R-2025-08-a-01 (PSKY 'out' / order of shorts, to advanced-chart-reviewer), ESC-TB-R-2025-08-a-02 (OPAD status, to methodology-researcher).

## 11. Coverage and method notes
- 153 text lines read (6 context-only messages at the top belong to the previous batch and were not extracted). 87 Oliver text messages are owned; 79 are cited. Uncited: six date headers, "short side:" label and one emoji-only message.
- Chart linkage: image-bearing message IDs added to `message_ids` whenever `chart_ids` is non-empty; images are linked only to the adjacent referring text.
- Chart-read prices (PSKY entries and exits, KDP stop, MVST and OTLK levels) carry chart IDs and are ranges, not fills. Several chart status lines are later than the last drawn bar (leak noted in the trade hindsight fields).
- Third-party material (Nate review, lance attributions) is UNVERIFIED and not treated as Oliver's method.
