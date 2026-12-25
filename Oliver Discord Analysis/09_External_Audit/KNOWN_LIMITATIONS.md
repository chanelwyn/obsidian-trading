---
title: Known limitations
type: audit
status: final
version: 1.0
phase: 9
holdout_status: includes_holdout
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, audit]
---
# Known limitations

What we know to be weak, so that an auditor need not find it first. Gaps in the content of the method are in [Knowledge_Gaps.md](../06_Validation/Knowledge_Gaps.md).

## Sources

- **Posts, not trades.** The archive holds what Oliver chose to write. There are no broker records, order books, time and sales, or news feeds. Results are stated for 153 of the 330 trades that he took.
- **Bad days are under-represented.** He says that he stops writing when he is losing. In the first 15 months, 217 of 322 US sessions have a review.
- **Written afterwards.** Most reviews were posted after the close, in Hong Kong daytime. Even an account of his thinking ‘before the trade’ was mostly written when the result was known.
- **Material outside the archive.** The archive points to it but does not hold it:

| Kind | Examples of the messages that link to it |
|---|---|
| Patreon posts | R-20240914-002, R-20241005-007, R-20241005-008, R-20241009-001, R-20250404-001, R-20250408-001, R-20250715-026, R-20251119-003 |
| His own videos | R-20251011-004, R-20251115-001 |
| Videos of other traders that he recommends | S-20250929-002, S-20251001-012, S-20251006-001, S-20251007-002, S-20251008-004, S-20251011-001, S-20251218-017 |
| Evernote pages, among them his swing journal | R-20251121-001, R-20251122-001, R-20251125-001 |
| Classes and course notes | only second-hand remarks, for example S-20260131-044 |

- **One file was not read:** a voice message of 91 seconds (`ATT-da12e19ae371f56d`, posted with S-20250105-002). No speech recognition was available.
- **Two channels, two kinds of evidence.** The review channel is his diary. The student room mixes him, 69 students and their documents. Eight ideas of students were first filed as his and corrected late.

## Reading

- **AI models did all of it.** They read messages, looked at pictures, translated, wrote, audited and marked. The auditors are separate runs that did not see the writers' reasoning, but they come from the same model family and can share its blind spots.
- **Pictures.** Every picture was looked at once. A second look went to 15 in the pilot, 30 in Phase 6, all 127 of the chart library in Phase 9, and those behind the open questions. In the library, 22 of 140 notes had a fault that mattered, and 19 of the 127 chart records were corrected. Among the pictures seen only once, similar faults will remain. Prices read from an axis are approximate.
- **Wording of chart notes.** The word ‘gap’ stood for a long first bar in 131 notes until a check of all 491 notes with this word corrected it. No other word has had such a check.
- **Translation.** Cantonese quotes stand in the original with a translation. No native speaker has checked the translations.
- **Dates.** Hong Kong time is inferred from the posts with high confidence (D-003), not documented by the export. Four header dates were corrected as typing errors (D-006).
- **31 of 102 difficult points** stay unresolved.

## Method

- **The order is ours.** He never wrote down the whole chain. Nine stages and their order are assembled from partial sequences.
- **Strength words are judgements.** ‘Mandatory’, ‘strong default’ and ‘preference’ come from how he speaks and what he does, often on a handful of dates.
- **Setup boundaries are ours too.** 990 labels of his were grouped into 23 setups. Some cases fit two.
- **Counts depend on what he posts.** ‘Seen on five dates’ is not a frequency.
- **Thin setups:** trapped gap, range scalp, reversal pattern, Anti, capitulation short, failed opening drive.

## Validation

- **Small blind test.** 34 cases, drawn from trades that he found worth posting. Only the gain in acting or waiting between the same model with and without the framework has p below 0.05, and six comparisons were made.
- **Doubtful cases.** 17 of the 34 have a weak point that the final audit found after the test: part of the move visible, a doubtful statement, or weak support for the key. Without them the readers with the framework name his side in 16 and 17 of 17, without it in 11.
- **The model may know the charts.** The blind-test charts carried no name or date, but a language model could in principle recognise a price history from its training. Nothing suggests that it did; it cannot be excluded.
- **The rule check was not blind.** The checkers knew the rules.
- **The guide for support after a fall and the 23 later principles** were made from all posts and have no unseen test.
- **No abstention test.** Nobody has tested whether the framework says ‘nothing here’ on a quiet chart.

## Assistant and learning material

- Tested with two Claude models on fifteen written cases. No GPT or other model was tested, and the project's coordinator marked the answers.
- The last answers still miss one point in 2 of 15 tests (Claude Sonnet) and 3 of 15 (Claude Haiku).
- The exercises use historical charts that end before the outcome. They have no tape, no news feed and no time pressure.

## Technical

- The scripts ran on Linux and with the Windows builds of Python and Git under Wine, not on a real Windows PC or on macOS.
- `blind_monitor.py`, which watched file access during the blind test, runs on Linux only. Nothing else needs it.
- The blind-test charts match pixel for pixel only with the library versions named in the [reproduction guide](REPRODUCTION_GUIDE.md).
- The search index is an SQLite file built locally. It is not tracked.
- Pseudonyms protect the outputs only. The archive in the same repository still holds the original names.
