---
task: P6-AUD-B
role: independent-auditor
model: claude-opus-5-6
effort: UNKNOWN (not visible to the agent)
verdict: PASS WITH FIXES
claims_checked: 81
passed: 52
passed_minor: 19
partial: 10
failed: 0
cannot_check: 0
material_findings: 10
holdout_used: false
---

# P6-AUD-B: setup entries

## Method and sample

The sample is the 81 claims in pack B, drawn at random by the coordinator from the 22 setup entries: 20 mandatory conditions, 22 triggers, stops or disqualifiers, 22 success examples and 17 failure examples.

- Each claim was read against the messages and records it cites.
- 40 images were opened at full size: 37 of the 50 named in the claims, and 3 more to test a finding. The other 13 named images were checked from their chart records or the message text only.
- Counterexamples were looked for in each setup's exceptions, contradictions and example rows, and through trade-label searches. This was not exhaustive.
- Edits are in `P6-AUD-B_doc_edits.jsonl` (34 edits, 11 material). Each `old` text was tested and occurs once in its document. No data record was found to be wrong, so there is no corrections file.

## Results by claim type

| Claim type | Checked | PASS | PASS_MINOR | PARTIAL | Material rate |
|---|---|---|---|---|---|
| Mandatory condition | 20 | 12 | 1 | 7 | 35% |
| Trigger, stop or disqualifier | 22 | 13 | 8 | 1 | 5% |
| Success example | 22 | 16 | 5 | 1 | 5% |
| Failure example | 17 | 11 | 5 | 1 | 6% |
| All | 81 | 52 | 19 | 10 | 12% |

## Results by document

| Document | PASS | PASS_MINOR | PARTIAL |
|---|---|---|---|
| SET-ANTI | 3 | 1 | 0 |
| SET-BOUNCE-SHORT | 3 | 1 | 0 |
| SET-BOUNCY-BALL | 4 | 0 | 0 |
| SET-BOUNCY-BALL-LONG | 3 | 0 | 0 |
| SET-BOUNCY-BALL-SHORT | 1 | 1 | 2 |
| SET-BREAKDOWN-SHORT | 3 | 1 | 0 |
| SET-BREAKOUT-LONG | 1 | 3 | 0 |
| SET-CAPITULATION | 2 | 2 | 0 |
| SET-CAPITULATION-LONG | 2 | 1 | 1 |
| SET-CAPITULATION-SHORT | 1 | 1 | 2 |
| SET-DAILY-OVEREXTENDED-TURN | 2 | 1 | 1 |
| SET-DAY-LOW-BREAKDOWN | 2 | 1 | 0 |
| SET-MULTIDAY-BREAKOUT | 2 | 0 | 1 |
| SET-OPENING-DRIVE | 2 | 1 | 1 |
| SET-OPENING-DRIVE-FAILED | 3 | 0 | 1 |
| SET-OPENING-RANGE-BREAK | 1 | 1 | 1 |
| SET-PULLBACK-LONG | 4 | 0 | 0 |
| SET-RANGE-AT-TOP-BREAKOUT | 3 | 1 | 0 |
| SET-RANGE-SCALP | 2 | 0 | 0 |
| SET-REVERSAL-PATTERN | 3 | 1 | 0 |
| SET-SECOND-DAY-PLAY | 2 | 1 | 0 |
| SET-SUPPORT-LONG | 3 | 1 | 0 |

## Errors by type

A claim can carry more than one type. Rates are out of 81 claims.

| Type | Claims | Rate |
|---|---|---|
| STRENGTH | 11 | 14% |
| MISSING_COUNTER | 6 | 7% |
| TEMPORAL | 6 | 7% |
| CLASS | 5 | 6% |
| EVIDENCE | 4 | 5% |
| OVERREACH | 4 | 5% |
| NUMERIC | 4 | 5% |
| QUOTE | 2 | 2% |
| BIAS | 1 | 1% |
| CHART | 1 | 1% |

## Material findings

1. **SET-CAPITULATION-SHORT#21-failure_example: leaked outcome.** The CPRI 2024-11-14 row lists a rally "to about 21" as known before the decision. The first short was at 20.40 at about 10:59, when the high was near 20.5. Price reached about 20.97 at about 11:05, after the stop (IMG-cdf2e2044148).
2. **SET-CAPITULATION-SHORT#9-mandatory.** "Must actually have capitulated" is rated HIGH. The same section says "Grade, not gate", and he shorted RXRX and ABSI on 2025-01-22 without enough capitulation (EV-R-20250123-015-a, EV-R-20250123-024-a).
3. **SET-CAPITULATION-LONG#9-mandatory.** "Do not buy before the turn shows" is rated HIGH, but CON-208 is open and lists six taken exact-low longs.
4. **SET-BOUNCY-BALL-SHORT#9-mandatory.** The gap-down or over-extended condition rests on one answer (S-20251001-006). HE 2024-09-24 was taken after an intraday run-up instead of a gap down (EV-R-20240925-006-a). HE's daily chart was not checked.
5. **SET-BOUNCY-BALL-SHORT#20-success_example.** GPUS 2025-10-09 formed no base (IMG-d403378c0fef). Section 24 of the same document says so. It breaks the setup's own base condition, so it is not a valid success example.
6. **SET-DAILY-OVEREXTENDED-TURN#18-trigger_or_stop.** The prior-daily-low disqualifier is rated HIGH from one post that relays Lance's definition. RZLV 2025-09-11 was shorted and won with that low unbroken (EV-R-20250912-020-a).
7. **SET-MULTIDAY-BREAKOUT#9-mandatory.** "The same level" and "enters only when it happens" are not in the sources. RXRX used an intraday trigger of 5.10 against a daily line of 5.06 (IMG-5b8c6896ea74, IMG-2e2ff8dd481e).
8. **SET-OPENING-DRIVE-FAILED#9-mandatory.** "Not into the drive" is rated HIGH. HIMS 2024-10-03 (IMG-c0a29d385726) and ZONE 2025-11-10 (IMG-db5c78ba0dec) are shorts into the drive at resistance.
9. **SET-OPENING-DRIVE#9-mandatory.** Agreement between daily and premarket is rated HIGH. EA 2025-01-23, a winner in the same document, was taken against both (EV-R-20250124-021-a).
10. **SET-OPENING-RANGE-BREAK#9-mandatory.** "No documented opening-range trade goes against the daily" is wrong. BURU 2025-10-15 was taken long after the daily "drop a lot" (EV-R-20251016-043-a).

## Known-before-the-decision column

- Clear leaks in the sample: 1 (CPRI).
- Partial leaks: 2. WOLF 2025-03-31 uses a 2.88 print from inside the later consolidation. RDDT 2024-10-30 says the pullback was "holding" support, although the entry was on a false breakdown.
- Hindsight diagnoses: 2 (Chinese names 2024-10-08 to 2024-10-09; FLNC 2025-02-11).
- Outside the sample, IONQ 2024-11-12 in SET-CAPITULATION-SHORT gives the final peak of 25.45, while his first shorts lost before the turn. The image was opened and an edit is included (IMG-57c34f79c388).
- Also outside the sample, TAL ("no intraday capitulation yet") and GEO ("against the trend") read as hindsight. Rows for IBRX, SFIX, ROKU and the WOLF breakdown put the trade itself in the known column. These have no edits, and need a check before blind exercises use them.

## Setup direction and family

Every setup's direction and family fit how he uses the names, with two caveats:

- PDD as the long mirror of ANTI is the researcher's inference. The row says so.
- ZONE is a gap fade into resistance, not a failed drive. The document discloses this.

## Systematic patterns

1. **Mandatory conditions are too absolute.** 7 of 20 are material findings. In most of them the counterexample is already in the same document, but the bullet does not mention it. The unsampled mandatory bullets should be compared with each document's exceptions and example tables.
2. **HIGH is given to single-date statements.** The research schema asks for two dates or several consistent examples.
3. **Translations appear in quotation marks** as if they were his words.
4. **Full-chart extremes reach the known column.** Any price there should be checked against the entry time.

## Bias checks

- Selection: examples favour trades he chose to post. Many results are undocumented, and the documents say so.
- Hindsight: found in the known columns, as listed above.
- Survivorship: GPUS, a winning trade, is counted under a setup that never formed.
- Missing counterexamples: 6 of 81 claims.

## Not checked

- The 13 named images that were not opened (each is listed in its verdict note), and unsampled bullets.
- Example rows outside the sample, beyond a read of the known columns.
- Holdout material, which was not opened.
