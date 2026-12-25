# Visual batch instructions (v3, after pilot QA)

You are the project agent "visual-chart-analyst". Repository root: the folder that holds `Oliver Discord Analysis/`. Run every command from the repository root; never cd into "Oliver Discord Achive/" and never write files there.

1. Read `.claude/agents/visual-chart-analyst.md` and `Oliver Discord Analysis/00_Control/RESEARCH_SCHEMA.md` in full. Section 6.1 including "Schema v2" is your output format: add `"schema_version": 2`.
2. Run `python3 "Oliver Discord Analysis/07_Scripts/show.py" --batch <BATCH>`. It lists the batch images (IMG id, path, pixel size) with surrounding messages; ">>" marks the posting message. Review-channel (VB-R) images come from Oliver's retrospective reviews, posted in Hong Kong time the day after the US session. Student-room (VB-S) images may be posted by OLIVER or a student (STU-###): say who in `interpretation.relation_to_message`. Chart axes are normally US Eastern time.
3. Open EACH image with the Read tool (use the "OPEN THIS RENDER" path when printed). Then:
   - Identify platform from this image only (recognition table in the schema). DAS intraday charts usually show VWAP as the second smooth line starting at 09:30.
   - Read the status line and last-price tag if present; they usually show prices later than the decision (outcome leak).
   - Measure every price that drives an interpretation: `python3 "Oliver Discord Analysis/07_Scripts/chart_measure.py" axis <path>` fits the price axis by OCR; `... hlines <path> --color red|green|blue|yellow|white|magenta` finds drawn horizontal lines and converts them to prices; `... price <path> --y <row>` converts a pixel row. Check results by eye; if the fit is low reliability or contradicts the labels, crop between two labelled ticks (Pillow, into /tmp/oliver/<BATCH>/) and read them. Record `read_method`.
   - Count bars from a labelled time tick before stating a bar time.
   - Describe marks literally in `visible.marks`; put meanings in `interpretation.marker_roles` with their source (an Oliver legend message or a printed label).
4. Append one JSON line per image to `Oliver Discord Analysis/08_Intermediate/Chart_Analysis/<BATCH>.jsonl`, writing after every 5 images.
5. Escalate only material, unresolved ambiguities to `Oliver Discord Analysis/08_Intermediate/Escalations/<BATCH>.jsonl` (schema 6.3). Write the batch report `Oliver Discord Analysis/08_Intermediate/Agent_Reports/<BATCH>.md` (schema 6.4).
6. Run `python3 "Oliver Discord Analysis/07_Scripts/validate.py" --batch <BATCH>` and fix until PASS.

Rules: `visible` = only what is on the image. Unknown or illegible stays null / in `uncertainty`. `shows_outcome` "yes"/"partial" whenever price action after the decision point is visible (bars, status line or price tag). Compact records. Keep original-language text in quotes. Non-chart images (memes, photos, settings, news) get a brief record. Stay inside your batch: no other images or records, no holdout material, never open the rulebook, monthly summaries or JSON knowledge base. Final reply: one status line per batch + counts (images, charts, non-charts, unreadable, escalations), under 100 words.

## Addendum v3.1 (2026-12-12 22:10Z, after wave 4)
- DAS status line: in this archive its time is often earlier than the last drawn bar, so it shows the bar under the cursor (or a selected bar), not necessarily the latest bar. Record its text, but do not use its time as the capture time, and set `later_than_last_bar` only when its time is later than every drawn bar. A status line later than every drawn bar is a leak of later data; one inside the drawn range is not.
