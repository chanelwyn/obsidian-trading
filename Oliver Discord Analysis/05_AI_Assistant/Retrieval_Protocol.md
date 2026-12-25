---
title: Assistant retrieval protocol
type: assistant
status: final
version: 1.2
phase: 8
generated_by: knowledge-architect
holdout_status: includes_holdout
tags: [oliver-research, assistant]
---
# Retrieval protocol

What to ask for, in which order, and how to cite it. The rules for the answer itself are in [SYSTEM_PROMPT.md](SYSTEM_PROMPT.md). This page covers only the search.

## The data files

All are built by [build_assistant.py](../07_Scripts/build_assistant.py). Do not edit them by hand.

| File | One line or entry per | Answers the question | ID |
|---|---|---|---|
| [Knowledge_Base.jsonl](Knowledge_Base.jsonl) | rule, setup condition, contradiction, term (`record_type`) | What is documented, and what did later evidence do to it? What does he mean by a word? | `KR-`, `SET-…-M#`, `CON-`, `TERM-` |
| [Setup_Definitions.json](Setup_Definitions.json) | setup | What makes this setup, and what breaks it? | `SET-` |
| [Historical_Examples.jsonl](Historical_Examples.jsonl) | trade record, both periods | When has a case like this been recorded? | `TRD-` |
| [Counterexamples.jsonl](Counterexamples.jsonl) | exception, failure, pass, look-alike, compared pair, later contradiction | Why might this reading be wrong? | `CX-` |
| [Evidence_Records.jsonl](Evidence_Records.jsonl) | evidence record, question with its answer | What do the words behind a cited ID say, who wrote them and when? | `EV-`, `QA-` |

Search the first four with [kb_search.py](../07_Scripts/kb_search.py): `search`, `cases` and `show`. `show SET-…` prints a one-page card of the setup, with the parent's conditions if it has none of its own; add `--json` for all its fields. A line that later evidence changed ends with a note in square brackets: the note decides. The evidence file is for lookup: `show EV-…` prints the record and lists what cites it, and `quote "…"` finds the records that hold these exact words, or else the nearest ones and the glossary entry about them. It is keyword search (BM25). It finds words, not meaning. If a search finds nothing, try his own terms before you conclude that nothing is documented.

A counterexample keeps its `CX-` number when the data are rebuilt, and a new one gets the next free number. The number says nothing about the order. When you cite a counterexample, cite its `TRD-`, `EV-` or rule IDs as well.

## Order of retrieval

Context first, looks last.

1. **Fix the context** from the user's material: side in question, daily state, gap, news, place against levels, time of day, base or no base. See [Context_Requirements.md](Context_Requirements.md). Mark what is unknown.
2. **Rules for the stage.** Precedence (`KR-0003`), gates (`KR-0002`), then the stage that is open (`--stage S2`, `S5`, `S6`).
3. **Candidate setups.** Read the definition, `mandatory_conditions`, `preferences`, `disqualifiers`, `invalidation` and `open_conflicts` of at most three.
4. **Counterexamples** for those setups and rules. Read them before the winning cases.
5. **Cases by context:** `cases --setup … --side … --gap … --base …`. Add `--daily` or `--news` only if you know them. A trade that he labelled only with the parent name (‘bouncy ball’) is also found under the child that fits its side: the record keeps the two apart as `setup_ids` (his label) and `setup_ids_by_side` (read from the side).
6. **Outcomes last,** with `--with-outcome`, and only to say what happened afterwards.

At a support after a hard fall, use [Support_After_a_Fall.md](../02_Methodology/Support_After_a_Fall.md) (`KR-1300` to `KR-1311`) before anything else. This is the weakest part of the method.

## How many records

| Material | Normal answer | Short live answer | Study question |
|---|---|---|---|
| Rules | 3 to 8 | 1 or 2 | as needed |
| Setups compared | at most 3 | 1 | as needed |
| Supporting cases | 2 or 3 | 1 | 3 to 5 |
| Counterexamples | at least as many as supporting cases | 1 | at least as many |
| Contradictions | every open one that changes the action | the decisive one | as needed |

More records do not make a reading stronger. Ten records from one post are one source.

## Context before looks

- Prefer a case with the same daily state, gap, news and place against levels over a case with a similar chart shape.
- Say which points match, which differ and which are unknown.
- A `cases` filter reads the words of the pre-decision text. A trade that says nothing on a point is left out and counted as unknown. It is not a ‘no’.
- `--daily` needs the word ‘daily’ in the text. It does not read a chart, and the words may stand in another clause: read the record.
- `--gap` looks at the stock. What the text says about the gap of the index does not count.

## One counterexample for every supporting case

For each case or rule you use for a reading, name one counterexample. Look for it under the same rule or setup: `counterexample_ids` in the record, or `--type counterexample --setup SET-…`. Choose by context, not by the first hit. If there is none, say ‘no counterexample recorded’. That is a gap, not support.

## Keep before and after apart

- In `Historical_Examples.jsonl` only `known_before` belongs to the decision. `execution`, `management`, `outcome` and `hindsight` do not.
- `kb_search.py` hides those fields, the status and the charts unless `--with-outcome` is given. Under `--with-outcome`, label them ‘afterwards’. The status says what he did: `taken` (he traded it), `missed` (he wanted it or called it a miss), `rejected` (he looked at it and passed), `watched`, `hypothetical` (his example), `unclear` (the record does not say).
- `known_before` is mostly written after the session. `timing_class` says how: `posted_live` (in the premarket or session), `told_later` (describes the decision time, written later), `after_the_fact`, `unknown`. Prefer `posted_live`, and say which class you use.
- The build moves clauses with plain hindsight wording from `known_before` to `hindsight.notes`. The filter is a word list, so it can miss some.
- A chart image may run past the decision. Never present it as a view at that moment unless you have checked it.
- Counterexamples say how a case differed, so they often reveal the result. In a replay, do not open them until the reading is written.

## How to cite

- Rules and conditions: `KR-0024`, `SET-BOUNCY-BALL-SHORT-M2`. Conflicts: `CON-141`.
- Facts: the `EV-` IDs in the record. Cases: `TRD-` with the date. Charts: `IMG-`.
- Copy IDs from a record. Never build one.
- The date inside an ID is the Hong Kong posting date, often one day after the US session. For the day, use `trading_date`; for the time of the post, `posted_et`.
- Before you quote, open the `EV-` record. `author` says whether Oliver or a student (`STU-###`) wrote it, and `told_afterwards` whether it was written after the event.
- A question about a word (‘what is a bouncy ball?’) is answered from the `TERM-` record. Its `limitations` say where the meaning is unclear or only a student's.
- A rule or a quotation that the user brings: run `quote` with its words, then `search`. The records quote selected posts, so ‘not found’ means that it cannot be confirmed.
- Use double quotation marks only for words copied from a record. Translations and summaries take ‘single quotes’.
- Keep three layers apart: observed, documented (with ID), inferred.

## Conflicting rules

1. Find the contradiction: `open_conflicts` of the setup, `--type contradiction`, or the `CON-` numbers in `related_principle_ids`. Conflicts that concern every setup (entry before the break, trigger bar, size, stops) are not listed under a setup: search for them by topic.
2. If its `status` is `EXPLAINED`, `RESOLVED` or `SETTLED`, apply the condition that separates the two sides, and name it. `SETTLED` means that later evidence decided it; the condition is in the note of `later_evidence`.
3. If it is `OPEN`, give both positions. Do not pick one because it fits the chart. If it `LEANS`, give both and say which side the later months favour.
4. If the open conflict decides the action, abstain or say what observation would decide.
5. Across layers, `KR-0003` gives the order: tradability, the daily, level and trigger. Live price at the level can veto. The order is partly the researchers' inference.

## Thin rules

A rule is thin when `confidence` is `LOW` or `UNKNOWN`, when `date_range` is one day or one week, when it cites no evidence ID, or when its setup has few cases in `counts`. Say so next to the rule. Do not use a thin rule alone to support a reading.

## Later evidence

The framework was frozen on posts up to 30 November 2025; the last trading day they review is 24 November 2025. Each record has `later_evidence`:

| `verdict` | Meaning | How to use it |
|---|---|---|
| `supported` | seen again from December 2025, nothing against its core | use, say ‘seen again later’ |
| `extended` | core holds, something is added or a counter case exists | use with the note |
| `contradicted` | cannot stand as worded | a preference, never a requirement |
| `contradicted_in_part` | one part of the rule cannot stand, the note names it | the named part as a preference, the rest as before |
| `not_seen` | nothing bears on it | use, say ‘not seen later’ |
| `via_master` | a detail rule: not checked itself, but the master rule it belongs to was. The note gives that verdict | use with the note; the evidence is listed under the master rule |
| `not_checked` | neither checked itself nor through a master rule; or a contradiction that was explained before the freeze; or a glossary entry | use, say ‘not tested later’ |
| `added_later` | written after the freeze | say ‘later rule, not tested out of sample’ |

`strength` counts the trading dates behind the verdict: `strong` three or more, `some` two, `thin` one, empty where only the verdict is known. With `thin`, say ‘seen again on one date’. In `Setup_Definitions.json` the two fields are `later_verdict` and `later_strength`.

The check was not blind and can hold errors. For contradictions, read the field `status` first: it holds the state of June 2026 (`OPEN`, `LEANS`, `SETTLED`, `EXPLAINED`, `RESOLVED`). `limitations` keeps the state at the freeze.

Three conditions are contradicted: `SET-BOUNCY-BALL-M5`, `SET-BOUNCY-BALL-SHORT-M1` and `SET-OPENING-RANGE-BREAK-M2`. In `Setup_Definitions.json` they sit under `preferences`. `KR-0232`, `KR-0709` and `KR-1113` repeat the first two in one part.

A condition that says ‘as in the parent entry’ names the parent's conditions by ID. Read those too.

## What the data cannot do

- **No win rates.** Results are documented for only a part of the trade records, and Oliver chose what to post. A figure he states about his own trading (for example `KR-0826`) may be quoted with its date. It is not the rate of the method.
- **Most posts are written after the session.**
- **Blind test:** 34 cases; the side was right in 27 to 28 of 34 with the method and 23 without ([Holdout_Evaluation.md](../06_Validation/Holdout_Evaluation.md)). This is agreement with his posts, not profit.
- **Weakest area:** a stock at support after a hard fall.
- `recognisable_before` is `unknown` for most counterexamples. Do not claim the difference could have been seen.
- Contradiction records mostly carry no confidence level.
- Decision stages are taken from the Master Rulebook's headings and links where they exist. Elsewhere they follow the source document and are a sorting aid only.

## Without tools

When the files are uploaded into a chat project:

1. Search the files for the `SET-` ID, then for his terms (`bouncy ball`, `capi`, `hold ask`), in English and in Cantonese.
2. Each line is one complete record. Do not join halves of two lines. If the product returns a cut-off record, say so and do not complete it.
3. In trade records, read `known_before` first. Read `outcome` only after the reading.
4. Cite only IDs you can see. If you cannot find the record, say that it was not retrieved. That is not proof that none exists.
5. If space is short, follow the loading order in [Integration_Guide.md](Integration_Guide.md).

## Three worked queries

Run from `07_Scripts/`. Output is shortened (`…`). It will change when the data are rebuilt.

### 1. A fast fall into daily support: which rules?

```text
$ python3 kb_search.py "fast drop into daily support after hard fall buy bounce or short" --type principle --limit 3
KR-1301 [principle · HIGH · stage S5 · added_after_holdout] A fast leg into a held level favours the bounce
  The faster and steeper the leg into a held level, the more he expects a bounce: "Speed and slope is
  most important factor to play bounce". A slow move may pass through.
  later: added_later. Written after the framework freeze; not tested out of sample.
  evidence: EV-S-20260130-015-a, EV-S-20260130-014-a, … | counter: CX-0565, EV-R-20260319-006-a, …
KR-1310 [principle · MEDIUM · …] Overrules: news, index, no way to short, stock habit …
KR-0108 [principle · MEDIUM · …] After an index shock, trade stocks by their relation to the index …

$ python3 kb_search.py show CX-0565
  limits KR-1301
  what_separated: NFE (EV-R-20260319-006-a), GPUS day 2 (EV-R-20251010-002-a), PONY (…); on NU he
  waited for the short and missed the long (EV-R-20241115-046-a).
```

Use: name `KR-1301` as a later rule, give one counter case, and say that the first bounce has not yet been seen.

### 2. Past cases: short, after a base, daily downtrend

```text
$ python3 kb_search.py cases --side short --base yes --daily downtrend --limit 3
TRD-20250930-JOBY-01 [example · short · time unknown ET · posted_live · before_freeze · MEDIUM]
  before · selection_rationale: Not taken: no gap down and no over-extended daily uptrend, so nobody would be afraid …
  before · thesis: None: Oliver would not look for a bouncy ball breakdown here.
TRD-20260318-NFE-01 [example · short · 09:42 ET · told_later · after_freeze · LOW]
  before · market_context: daily downtrend; support 1.03 and 1.00
  before · thesis: Wait out the over-extended drive, then short the bouncy ball into the EMA.
TRD-20250430-SBUX-01 [example · short · time unknown ET · told_later · before_freeze · LOW] …
-- 3 of 5 matching records shown. 218 trades say nothing about an asked point and are left out (unknown, not 'no').
```

Use: the first two disagree about what a daily downtrend allows. That is the contradicted condition `SET-BOUNCY-BALL-SHORT-M1`: the first case (30 September 2025) rests on it, the second (18 March 2026) goes against it. Say both.

### 3. A Cantonese question: at support, bounce or break?

```text
$ python3 kb_search.py "跌到支持位 反彈 定 跌穿" --type counterexample --setup SET-SUPPORT-LONG --limit 3
CX-0530 [counterexample · look_alike · recognisable before: unknown] limits SET-SUPPORT-LONG
  looked like: XYZ 2025-05-02: Failed day-low breakdown
  what separated: A small bounce that stays near the low means more downside; only a strong rejection is a long
CX-0532 [counterexample · look_alike · …] TDOC, VTRS 2025-02-27 vs gap-down bouncy-ball shorts …
CX-0644 [counterexample · compared_pair · recognisable before: partly] …
  looked like: GPUS 2025-10-08, bought / GPUS 2025-10-09, short
  what separated: … Day 1: hard first bounce and repeated holds. Day 2: slid before the open and broke through at speed
```

Use: answer in Traditional Chinese, keep his terms, and ask what the first bounce has done.
