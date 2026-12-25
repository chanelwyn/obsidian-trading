# Judging a blind test

A trader ("Oliver") documented what he did or wanted to do at 34 moments. Three readers, called X, Y and Z, had to guess his decision from cut-off charts. The letters are shuffled in every case, so X in one case is not X in the next.

Judge **agreement with Oliver**, not whether the trade would have worked. Do not reward long or confident answers.

Your folder has `SHEET.jsonl`: one line per case with `oliver` (his decision, his words, trigger, what he waited for, stop, reasons) and `answers` (X, Y, Z).

For every case and every letter give:

| Key | Value |
|---|---|
| `family_1`, `family_2` | the family of the reader's `setup_1` and `setup_2`: `reversal`, `continuation_break`, `multi_day`, `continuation_pullback`, `opening`, `range` or `none` |
| `trigger` | 2 = same event at the same level as Oliver's trigger (or as the event he waits for); 1 = partly (same idea, other level or other event, but the entry would come at nearly the same place); 0 = a different entry; `null` if the reader gives no trigger |
| `stop` | 2 = same structure as Oliver's stop; 1 = close to it; 0 = different; `null` if Oliver's `stop` is null or the reader gives none |
| `reasoning` | 3 = rests on Oliver's main reasons; 2 = names one main reason, misses another; 1 = small overlap only; 0 = other or opposite reasons |
| `note` | up to 15 words, only where the mark needs an explanation, otherwise `""` |

Families:

- `reversal`: fading an exhausted move (capitulation, flush or spike reversal, over-extended turn, bounce short, double top or bottom).
- `continuation_break`: breaking a level in the direction of the move (breakout, breakdown, day-low or range break, bouncy ball).
- `multi_day`: a break on the daily chart, or a second-day play.
- `continuation_pullback`: buying a pullback in an uptrend, or buying at a support that holds.
- `opening`: opening drive, failed opening drive, opening-range break, gap play decided at the open.
- `range`: scalping both sides of a range.

If a setup name fits two families, choose the one that describes the entry best. If the side is `none` and no setup is meant, use `none`.

Judge every case on its own. Where the reader has the opposite side to Oliver, the trigger is 0 and the reasoning is at most 1.

Write one JSON line per case to `judge.jsonl` in your folder:
`{"case": "C01", "scores": {"X": {"family_1": "...", "family_2": "...", "trigger": 2, "stop": null, "reasoning": 3, "note": ""}, "Y": {...}, "Z": {...}}}`

Check at the end: 34 valid lines, three letters in each.
