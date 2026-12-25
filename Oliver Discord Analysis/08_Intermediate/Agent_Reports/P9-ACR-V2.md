---
task: P9-ACR-V2, P9-ACR-V3, P9-ACR-V4
role: advanced-chart-reviewer (three reviewers)
model: claude-opus-5-6
effort: not recorded
verdict: PASS WITH FIXES
claims_checked: 104
passed: 4
passed_minor: 83
partial: 14
failed: 3
cannot_check: 0
material_findings: 13
holdout_used: true
report_written_by: coordinator, from the reviewers' verdicts and hand-over
---
# P9-ACR-V2 to V4: the other 104 entries of the chart library

## Why there was a second part

The first check ([P9-ACR-V.md](P9-ACR-V.md)) opened 36 of the 140 entries and found nine faults that matter. That rate was too high to leave the rest to a script. So three reviewers opened the other 104 as well. Each entry of the library has now been read by its author and checked by a second reader on the picture.

## Verdict

PASS WITH FIXES. No entry names the wrong stock or the wrong side, and none invents a trade. In 13 entries a learner would have drawn a wrong conclusion about the setup, the moment or the reason. The prompt is [library_check_v1.md](../../00_Control/prompts/library_check_v1.md).

## Results

| Kind | Entries | Pass | Minor | Partial | Fail | Material |
|---|---|---|---|---|---|---|
| Clear example | 17 | 2 | 13 | 2 | 0 | 0 |
| Second example | 32 | 1 | 28 | 3 | 0 | 3 |
| Missed | 19 | 0 | 15 | 4 | 0 | 3 |
| Failed | 15 | 1 | 11 | 2 | 1 | 2 |
| Rejected | 4 | 0 | 4 | 0 | 0 | 0 |
| Look-alike | 17 | 0 | 12 | 3 | 2 | 5 |
| **Second part** | **104** | **4** | **83** | **14** | **3** | **13** |
| First part | 36 | 9 | 16 | 10 | 1 | 9 |
| **All entries** | **140** | **13** | **99** | **24** | **4** | **22** |

The kinds are those before the corrections. Error types in the second part (an entry can have more than one): evidence 89, chart 50, missing counterexample 18, numeric 12, temporal 8, class 6. Evidence is by far the most frequent: his own reason or his own label stood in a post that the note did not cite.

## Material findings

1. **BMRA (IMG-3bb7b127c941), pullback long.** The note said that the false break he wants was still missing at circle 3. Circle 3 is that false break. The next picture shows the bounce to about 1.16.
2. **ZIM (IMG-7b3a44720a70), bouncy ball.** The base does not sit under a falling VWAP. VWAP is flat and price swings around it.
3. **PDD (IMG-d060b085dc8b), look-alike of the ANTI.** The note denied a label that he gives himself, ‘Form Higher lower’. What is missing against an ANTI is a big counter-move and a retest.
4. **ZONE (IMG-db5c78ba0dec), look-alike of the opening drive.** The note hid that he was short and lost, and gave his later view of the news as a judgement at the time.
5. **FUTU (IMG-65ddd68ab42b), filed as failed.** The setup worked and he calls it "really A+". Only his own fill and his exit within seconds went wrong. Moved to the second examples.
6. **PLUG (IMG-8e0f6a140f06), filed as a bounce short.** In his list of plays he underlines ‘bouncy ball’, and the next post says "this is the case of plug". Moved, and the label of the trade record corrected.
7. **PSKY (IMG-0952f436aae7), ANTI.** The fast average was not broken at the first entry. It was still below price and he names it as the target.
8. **LAES (IMG-3d4e7f6c5af7), daily breakout.** His circles sit on three later breaks, not on pauses at the daily line.
9. **BURU (IMG-4e5854170128), filed as a look-alike of the bounce short.** It is one, and he calls it a missing trade. Moved to the missed trades.
10. **NU (IMG-acdf674f0b2a), failed bouncy ball.** The note said that it looks exactly like the winning cases. He names the difference himself: a strong stock that gaps down into daily support.
11. **HIMS (IMG-c0a29d385726), filed as a look-alike of the failed opening drive.** He calls it an easy play of exactly this setup. Moved to the second examples.
12. **GPUS (IMG-f5b6f92d544c), look-alike of the range at the top.** The bar that failed stood under ‘visible then’, and the caution suggested that the leg worked out later.
13. **TIGR (IMG-f8f61c304f97), second-day play.** The moment was wrong: the entry is the break of a small range at 9.97, near 10:50, not the reclaim at 09:40 to 10:00.

## What was done

- **Check of the proposals.** The coordinator compared the 13 material findings, every change of page and 12 further readings with the pictures, and 115 edits that rest on posts with the text of those posts. All were right. One proposal was replaced by a softer wording (TIGR IMG-02e91462366b), and one was not needed once the trade record was corrected (PLUG).
- **Edits.** 382 of the 383 proposed edits are in, and two more by the coordinator.
- **Six entries moved.** ROKU (IMG-7645a00a69c5) from missed to second example; FUTU from failed to second example; NAK (IMG-bd927bbd5595, pullback page) from failed to look-alike; BURU from look-alike to missed; HIMS from look-alike to second example; PLUG from the bounce short to the bouncy ball short.
- **Records.** 16 fields on eight charts and 13 fields on nine text records are corrected in the logged files `corrections_P9-LIB.jsonl` (charts) and `P9-LIB_corrections.jsonl` (text). The first readings stay as they were.
- **Documents.** The same wrong readings had reached some setup pages and comparisons. All mentions of the 104 pictures were compared with the corrected notes; about 50 sentences changed. RZLV is one example: the short was at about 09:39, not 09:37.
- **Settled questions.** The reviewers met sentences that still called an answered escalation open. About 18 were repaired, and `check_methodology.py` now compares every such sentence with the escalation records.

## Limits

- The second look was given by the same model family as the first reading.
- Times and prices read from an axis stay approximate: plus or minus one bar, one or two ticks.
- Look-alikes and missed trades had the most faults. They rest most on judgement.
