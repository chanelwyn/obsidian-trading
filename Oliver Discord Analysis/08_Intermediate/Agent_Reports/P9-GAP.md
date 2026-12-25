---
task: P9-GAP
role: coordinator
verdict: CORRECTED
charts_with_the_word: 491
charts_corrected: 131
text_records_corrected: 71
holdout_used: true
---
# P9-GAP: every ‘gap’ in the archive's chart notes, checked

## Why

The check of the visual library (`P9-ACR-V.md`) found four charts whose notes speak of a gap that the picture does not show (AIIO, DJT, RGTI, ORBS). The word matters here: a gap down is one of the two contexts Oliver names for a bouncy ball short. So the coordinator checked every record that used it.

## The rule for the word

‘Gap’ is kept for a real step between two prices: against the close of the day before, inside the premarket, or at the bell. A first bar that runs on from the last premarket price is an opening drive or drop, not a gap. Oliver's own words stay as he wrote them.

## What was checked

1. Before the correction, 491 chart records contained the word: 422 up to November 2025 and 69 later.
2. A script measured 327 intraday panels: the last premarket price in the grey area against the first price in the white area.
3. The remaining statements were read one by one. About 60 doubtful pictures were opened again.
4. The trades and the evidence records that repeat a wrong statement were corrected with the chart.

## Result

| Corrected | Records | Fields |
|---|---|---|
| Charts up to November 2025 | 129 | 171 |
| Charts from December 2025 on | 2 | 2 |
| Trades | 32 | 34 |
| Evidence records | 39 | 40 |

- **The usual fault:** the first bar after 09:30 was long and the note called it a gap.
- **Percentages:** some notes gave the change of the whole day as the size of the gap. AAOI, for example, rose 43.8% on the day but opened near the close before. These are corrected as well.
- **Real gaps that stay:** among others ZI, PONY (13 May 2025), WOLF, KSS, IOVA, HIMS, UPST and IRBT.
- The corrections are logged with old text, new text and reason in `corrections_P9-GAP.jsonl` (both chart folders) and `P9-GAP_corrections.jsonl`. The first readings stay in the batch files.

## The percentage in the DAS status line

The bottom line of a DAS chart prints `%PRC`. It compares the bar with the last daily close before the day on which the picture was saved. It is the change of the day only if the picture was saved on that day. A picture saved later compares with a later close: the LAC chart of 26 September 2025, saved two days after, compares with the close of 26 September itself. The same holds for charts of NU and OKLO (15 November 2024) and QBTS (10 December 2024). Eight percentages in the records came from pictures saved after their day; the picture itself or his words support all eight.

## What it changes in the method

- **Bouncy ball short.** On 30 September 2025 Oliver said that he looks for it only on a gap down or a daily over-extended uptrend. The files said that his earlier examples fit this. They fit it only in part. ABR, his "perfect example" (21 February 2025), opened at the level of the day before in a weak daily chart. NU (15 November 2024) opened about 1.4% lower. For TIGR and OKLO the charts show a drop from the open and no gap. Real gap downs are IOVA, HIMS and NFE; CRCL and ELBM were over-extended on the daily. This agrees with the later months: read the condition as a preference.
- **No breakout long on gap-up runners (CON-249).** The counterexample QBTS (10 December 2024) shows a weak premarket and a strong first bar, no gap at the bell. The close of 9 December is not in the archive. The contradiction stays open.
- Nothing else in the rules depended on the wrong statements.

## Limits

- Small steps of one or two ticks cannot be told apart from the first bar of the session on a 2-minute picture.
- If the day before is not on the panel, a gap against the prior close cannot be seen. Those records say what the picture shows.
