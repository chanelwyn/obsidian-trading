---
task: P9-AUD-F
role: independent-auditor
model: claude-opus-5-6
effort: UNKNOWN
verdict: PASS WITH FIXES
claims_checked: 84
passed: 54
passed_minor: 15
partial: 12
failed: 3
cannot_check: 0
material_findings: 11
holdout_used: true
---
# P9-AUD-F: assistant data and comparisons

## Method

I checked every claim of pack F (26 trades, 18 counterexamples, 24 comparison verdicts, 16 setup conditions) against the original messages, with neighbouring messages where the excerpt was short. I opened the charts of the trades that carry prices or a chart story, read three attached files as text, and read the passages of the older rulebook and of Chan's cards that the claims are about. Where a fault looked mechanical I searched the full data set for more cases; those extra finds are marked as outside the sample.

## Results

| Part | Claims | PASS | PASS_MINOR | PARTIAL | FAIL |
|---|---|---|---|---|---|
| Trades | 26 | 15 | 7 | 4 | 0 |
| Counterexamples | 18 | 11 | 4 | 1 | 2 |
| Comparison verdicts | 24 | 14 | 4 | 5 | 1 |
| Setup conditions | 16 | 14 | 0 | 2 | 0 |
| All | 84 | 54 | 15 | 12 | 3 |

Error types (a claim can have more than one): EVIDENCE 14, CLASS 8, TEMPORAL 5, MISSING_COUNTER 3, STRENGTH 2, CHART 1, QUOTE 1.

## Material findings

1. **The outcome stands in ‘known before’ (TAL, SMR, WOLF, BURU).** The market context tells the slide, the flush, the later consolidation or the closing price. A learner or the assistant would read the result as a decision-time fact.
2. **WOLF, 2025-03-31:** the result ‘mixed’ belongs to the later consolidation longs. On the recorded 2.60 entry he writes "earn very fast move".
3. **CX-0393 (OP) and CX-0398 (RGTI) are not counterexamples.** He skipped OP only because of a broker ban, and lists RGTI among good opportunities he did not take. ‘What separated’ shows the attraction of the trade.
4. **CMP-1#116:** NOT_FOUND is unfair. He turned long at daily support as SPY turned (R-20250507-007). OVERSTATED fits.
5. **CMP-1#200:** not a single case. BTCS on 2025-07-09 also has "20 ema almost 10% aways from price" (R-20250710-039).
6. **CMP-2#88:** the card makes no mapping claim. The verdict faults the card for our own label.
7. **SET-BOUNCE-SHORT-M2:** ‘supported’, although the stop at the high is not seen in any later case.
8. **SET-CAPITULATION-SHORT-M2:** ‘supported’ rests on a backside breakdown (WVE), not on a short of the top. The first reading, ‘not seen’, was right.

## Patterns that suggest a systematic problem

- **Leaks in `market_context`.** 5 of 26 sampled trades have one (4 material). A narrow search of all 792 trades for chart stories gave 39 candidates; I read them and propose edits for 11 more trades. This is a lower bound, because the search only covered contexts that mention a chart and a few verbs. The filter `HINDSIGHT_RX` in `build_assistant.py` looks for words such as ‘afterwards’ and misses chart stories (‘then a steady slide’, ‘drop to’, ‘close of’). A full pass over `market_context` and `selection_rationale` is needed.
- **Kind `pass` in the counterexamples (21 records).** The script fills ‘what separated’ from `selection_rationale` and `thesis`, which are the reasons for the trade, and it treats ‘watched’ like ‘rejected’. Use only a documented reason against the trade, and leave out records without one. CX-0397 (QBTS) has the same fault as CX-0398; CX-0653 (ORBS) lacks the reason he gave.
- **Results of trades that he may not have taken.** Two records with status ‘unclear’ count as wins: IONQ (inferred only) and TRD-20250506-PONY-02, which is Kyle's trade. The counts of documented wins in Discretionary_Reasoning.md may need to be rebuilt after the fix.
- **Basis ‘stated’ on an unknown result:** 393 of 615 records. It should be empty.
- **Strength is lost in the assistant.** `Setup_Definitions.json` shows ‘supported’ without the ‘thin’ or ‘some’ of the rule check. 5 of the 31 supported setup conditions in the RC files were thin; the setup pages say ‘on one date’, the assistant does not.
- **Comparison verdict FALSE_PRECISION** is used in CMP-2 for lists without any number (#11, #36, and #116 outside the sample).

## Bias checks

Timing: retrospective reviews are labelled as told later throughout the sample. Student trades are kept apart from Oliver's. The comparison leaned slightly towards harsh verdicts: all five partial verdicts and the failed one were too hard on the other document or used the wrong category, none was too mild.

## Edits

54 rows in `P9-AUD-F_edits.jsonl`. Every `old` text was tested against the current data or document. Rows with `old: null` fill an empty field. Changing OP, RGTI and QBTS to ‘missed’ removes three counterexamples from the generated file. The change of the WOLF result to ‘win’ is a judgement; splitting the record is the alternative.

## Not checked

- Videos, and charts of trades where the text alone settled the claim.
- Fill prices beyond what the posted tables show.
- The other 211 claims of CMP-1 and 197 of CMP-2, and the remaining trades beyond the pattern search.

## Added by the coordinator, 25 December 2026: numbers of the counterexamples

The `CX-` numbers in this report, in its verdicts and edits and in `06_Validation/Audit_Sample_Final.json` are those of the file as the auditor read it (commit `62723e9`, 673 records). Corrections after the audit removed some records, and the numbers moved. From version 1.0 on, a counterexample keeps its number.

| In the audit | In version 1.0 |
|---|---|
| CX-0149 | CX-0146 |
| CX-0207 | CX-0201 |
| CX-0336 | CX-0330 |
| CX-0338 | CX-0332 |
| CX-0348 | CX-0342 |
| CX-0352 | CX-0345 |
| CX-0391 | CX-0381 |
| CX-0393 | removed (TRD-20250721-OP-01 is a missed trade) |
| CX-0397 | removed (TRD-20250917-QBTS-01 is a missed trade) |
| CX-0398 | removed (TRD-20250917-RGTI-01 is a missed trade) |
| CX-0504 | CX-0484 |
| CX-0517 | CX-0496 |
| CX-0531 | CX-0510 |
| CX-0541 | CX-0520 |
| CX-0599 | CX-0578 |
| CX-0652 | CX-0631 |
| CX-0653 | CX-0632 |
| CX-0671 | CX-0650 |
| CX-0672 | CX-0651 |
| CX-0673 | CX-0652 |
