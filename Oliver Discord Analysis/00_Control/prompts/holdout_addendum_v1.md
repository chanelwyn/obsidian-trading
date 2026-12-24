# Holdout addendum (v1, 2026-12-24)

Read this together with `visual_v3.md`, `journal_v2.md` or `room_v2.md`. Where they differ, this page wins.

**The holdout may be opened.** The framework was frozen at Git commit 5efd851 and the freeze record was committed in 05e5b31, before any holdout message or image was read. Batches whose ID starts with VBH or TBH are holdout batches, and you are allowed to read them. Lines in your role file or in the base prompt that forbid holdout material do not apply to your own batch.

1. **Commands.** Add `--allow-holdout` to every `show.py` command (`--batch`, `--ids`, `--msg`, `--search`, `--img`).
2. **Output paths.** Write under `Oliver Discord Analysis/08_Intermediate/Holdout/`:
   - chart records: `Holdout/Chart_Analysis/<BATCH>.jsonl`
   - text batches: `Holdout/Monthly_Analysis/<BATCH>/`
   - reports: `Holdout/Agent_Reports/<BATCH>.md` (if you are refused writing `.md`, write the same content to `Holdout/Agent_Reports/<BATCH>.txt` and say so)
   - escalations: `Holdout/Escalations/<BATCH>.jsonl`
3. **Stay independent of the framework.** Your records will be used to test it. Do not open anything in `02_Methodology/`, `03_Visual_Library/`, `06_Validation/`, or the training records (`01_Data/Evidence.jsonl`, `Trades.jsonl`, `Principles.jsonl`, `08_Intermediate/Monthly_Analysis/`). Do not write that a trade "confirms" or "breaks" a rule of ours. Record Oliver's own words and what the chart shows.
4. **Decision points matter most here.** For every trade, missed trade, wait and pass, record as exactly as the source allows:
   - the bar or time at which he acted, wanted to act, or decided not to (from the text, or from a mark on the chart with its chart ID);
   - what he says he knew **before** acting (daily picture, news, premarket, market, levels), kept apart from what he learned afterwards;
   - his setup name and grade in his own words;
   - the stop, the add and the exit, if stated;
   - the result, if stated.
   For chart records: give the time of every entry, exit, add and note mark in `visible.marks`, read by counting bars from a labelled tick, and the time of the first and the last visible bar.
5. **Several batches in one task:** finish one batch completely (output, report, `validate.py` PASS) before starting the next.
6. **Quoting.** Double quotation marks only for the archive's exact words; translations and summaries go in single marks or none.
