---
title: Visual library prompt
type: prompt
version: 1.0
phase: 8
tags: [oliver-research, prompt, charts]
---
# Visual library prompt (Phase 8)

`OUT` = `Oliver Discord Analysis/`. Goal: a reader who opens a chart should learn what to look for, which look-alike fools them, and what a picture cannot tell. Scripts build the complete chart index and the lists of won, lost, rejected and missed trades. Your part is what a script cannot do: look at the pictures, choose the best teaching charts and describe what is visible.

## Rules

- Open every image you describe (`python3 query.py --allow-holdout chart <IMG-ID>` in `OUT/07_Scripts` gives the path and the record; then use Read on the path). Describe what you see, not what the setup page says. If the picture and the record disagree, say so.
- Two layers, always apart: what was visible **when he decided**, and what the picture shows **afterwards**. Most screenshots show the finished move. Say where on the chart the decision was.
- A mark (arrow, S, B, circle) is no proof of a fill. Never invent prices, times or results; read prices only when the axis is legible.
- Both evidence sets are open now. Later charts are in `Chart_Records_Holdout.jsonl`.
- "Double quotes" only for Oliver's exact words. UK English, short sentences, plain words. No advice, no performance promises. Students only as `STU-###`; do not use a chart that shows a personal name or account data without saying so in `caution`.
- No other agents, no git commits, no edits outside your files. Batch your lookups: one script that prints the candidates for a setup beats twenty calls.

## Inputs

- `OUT/02_Methodology/Setups/SET-*.md`: sections 8, 20, 21, 22 and 23 (visual marks, examples, counterexamples, misses). `OUT/02_Methodology/Setup_Taxonomy.md` for definitions.
- `OUT/01_Data/Trades.jsonl`, `Trades_Holdout.jsonl` (`status`, `outcome.result`, `chart_ids`, `setup_labels_raw`), `Chart_Records*.jsonl`.
- `OUT/03_Visual_Library/Comparative_Cases/` holds 28 compared pairs. Link to a pair (`CC-###`) instead of describing it again.
- Your setups are named in the task message.

## Per setup

Look at four to seven charts: the clearest example, a second one from another stock or time frame, a failed or badly traded one, a rejected or missed one, and the closest look-alike. If a kind does not exist in the archive, say so.

## Output

**`OUT/08_Intermediate/Visual_Library/<TASK_ID>_picks.jsonl`**, one line per chosen chart:
`{"setup_id":"SET-...","img_id":"IMG-...","trade_id":"TRD-... or null","kind":"clear_example|second_example|failed|rejected|missed|look_alike","timeframe":"2m","decision_point":"where on the chart he decided, or unknown","visible_then":"what could be seen at that moment, at most 45 words","shown_later":"what the picture shows afterwards, at most 25 words","notice":"the one thing to learn, at most 25 words","caution":"what misleads in this picture, or null","evidence_ids":["EV-..."],"inspected":true}`

**`OUT/08_Intermediate/Visual_Library/<TASK_ID>_guide.md`**, no front matter, one section per setup:

```markdown
## SET-... · name
**In one look:** one sentence.
- **Daily chart:** what to see, or UNKNOWN.
- **Intraday, before the trigger:** two or three marks that can be checked.
- **At the trigger:** what the last bars and the volume do.
- **Not visible in the picture:** what must come from news, tape, borrow, index.
- **Fooled by:** the look-alike and the one feature that separates it, with IDs.
- **Start with:** IMG-... (why), IMG-... (why).
- **How sure:** one line on how many charts support this and where they disagree.
```

At the end of the guide file add `## Reading tips across setups`: at most eight points you noticed on many charts (for example time zone of the axis, hidden premarket, several days on one panel, status line that shows a later price).

Check at the end by script that every ID exists and every picked image was opened. Reply under 150 words: charts opened, picks per kind, setups with no failed or no missed example, contradictions between picture and record.
