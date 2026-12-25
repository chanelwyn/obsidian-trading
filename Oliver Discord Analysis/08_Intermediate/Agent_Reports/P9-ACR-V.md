---
task: P9-ACR-V
role: advanced-chart-reviewer
model: claude-opus-5-6
effort: not recorded
verdict: PASS WITH FIXES
claims_checked: 36
passed: 9
passed_minor: 16
partial: 10
failed: 1
cannot_check: 0
material_findings: 9
holdout_used: true
report_written_by: coordinator, from the reviewer's verdicts and hand-over
---
# P9-ACR-V: check of the visual library on the pictures

## Verdict

PASS WITH FIXES. No entry names the wrong stock or the wrong side of the trade, and none invents a trade. The faults are of another kind: an entry on the wrong page, a gap that the picture does not show, a time or price that is slightly off, or a note that tells the reader something seen only later.

The reviewer could not write this page itself. The coordinator wrote it from the verdicts (`P9-ACR-V_verdicts.jsonl`) and the proposed edits (`P9-ACR-V_edits.jsonl`), after checking the material findings on the pictures.

## Method

- **Sample:** 36 of the 140 entries, six of each kind (clear, second, missed, failed, rejected, look-alike). 22 are from the second notes file, 14 from the first.
- **Each entry:** the picture was opened at full size, its cited posts and neighbours were read, and the note was compared field by field: decision point, visible then, afterwards, notice, caution, evidence.
- **Against the note:** for each entry the reviewer looked for a post or a second picture that speaks against it.

## Results

| Kind | Entries | Pass | Minor | Partial | Fail |
|---|---|---|---|---|---|
| Clear example | 6 | 1 | 4 | 1 | 0 |
| Second example | 6 | 3 | 2 | 1 | 0 |
| Missed | 6 | 1 | 3 | 2 | 0 |
| Failed | 6 | 2 | 2 | 1 | 1 |
| Rejected | 6 | 1 | 3 | 2 | 0 |
| Look-alike | 6 | 1 | 2 | 3 | 0 |

Error types (an entry can have more than one): chart 15, numeric 7, evidence 7, class 5, temporal 4, missing counterexample 1. Nine findings are material.

## Material findings

1. **UNCY (IMG-ed27406425eb), the one failure.** The page listed it among trades that did not work. The break ran from 0.50 to 0.73 and he took profit in the first spike. Moved to the good examples.
2. **UPS (IMG-4a11b7c954e5).** Filed as a support long. He calls it a capitulation long (R-20250131-023, R-20250131-028). Moved.
3. **GPUS (IMG-2645f850466d).** Filed as a look-alike of the long bouncy ball. He says of it "this is not bouncy ball" and "this is price rejection". The trap is to short it, so it belongs to the short form. Moved.
4. **CAN (IMG-195c5e350ace).** Filed as a look-alike of the second-day play. It is one: a fast dip into day-one support, on day two, with a stated win. Moved.
5. **AIIO, DJT and ORBS (IMG-312be8ea5016, IMG-c83d5dcfb310, IMG-ee8c8561e393).** The notes speak of a gap. The pictures show a first bar that runs on from the last premarket price. RGTI (IMG-d780fed339fa) has the same fault without harm to its lesson. All corrected, and the reason for the check of every gap statement in the archive (`P9-GAP.md`).
6. **PONY (IMG-9afdf93e1226).** ‘Visible then’ showed a stronger turn than he could see at 09:34. Corrected.
7. **ASTS (IMG-150a2dafbcf2).** The decision point said ‘before the open’. Price met the line only in the 09:30 bar. Corrected.

## What was done

- All 44 proposed edits to the notes are in. The eight edits to source records (AIIO, DJT, RGTI) are covered by `P9-GAP`.
- The other 104 entries were compared with their trade records by script. PRQR (IMG-c22acfcb196d) stood under ‘failed’ although he made money; it moved to the good examples.
- Eleven entries differ from the trade record for a good reason, for example a chart he refused on a day when he traded the same stock differently. Each now says so in a line ‘Why here’.
- `build_chart_library.py` compares kind, setup, status and result of every entry with the trade record. It stops if one does not fit and does not explain itself.

## Limits

- 104 entries were compared with the records, not opened again on the picture by a second reader. The rate of the sample (9 material findings in 36) says that faults of detail will remain among them.
- The weakest kind was the look-alikes. They are the notes that rest most on judgement.
