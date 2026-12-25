---
title: CMP-1 comparison of the older rulebook
type: comparison
phase: 7
tags: [oliver-research, comparison]
---
# CMP-1: `Master_Trading_System_Rulebook.md` against the archive

223 claims checked, one line each in `CMP-1.jsonl`. The rulebook is not evidence; the posts decide.

## Counts

| Verdict | Claims |
|---|---|
| CONFIRMED | 126 |
| OVERSTATED | 62 |
| CONTRADICTED | 18 |
| FALSE_PRECISION | 9 |
| NOT_FOUND | 8 |
| OWN_ADDITION | 0 (not used for this document) |

Counts and five records were corrected in the final audit (rows CMP in `P9-AUD-F_edits.jsonl`).

By block (confirmed of total): 1: 16/41; 2: 18/36; 3: 22/29; 4: 16/32; 5: 18/30; 6: 19/29; 7: 17/26. Block 1 is the least reliable.

Our reconstruction: same 108, differs 96, missing 19. On a line that is not CONFIRMED, `differs` means the rule or page named in `kr` does not assert the document's stronger or wrong version and `note` says what the posts say. This was checked against KR statements and searches of the setup pages, not every sentence of those pages.

A repeated weakness: many case-study dates are the Hong Kong posting date, one day after the US session (TNYA, QBTS, NVDA and others).

## Disagreements that would change a trading decision

1. **Side reversed on a tape signal (n153).** The document says to short after ‘all green’ prints into a big ask. In the cited passage he buys the 0.50 big ask (right side of the V). EV-R-20251010-031-a, EV-R-20251010-034-a.
2. **Entry without a stop presented as method (n213).** He held one 800-share IBRX starter without a stop, at a size he said he could sit with. It is not a general licence. EV-R-20260325-025-a, EV-R-20260325-031-a.
3. **The 2-minute trail as the core exit (n24).** He states it for breakouts with rising volume. His usual exit is banking speed, and 1-minute bars are also used. EV-R-20241017-019-a, EV-R-20241018-012-a.
4. **A 2x volume bar as mandatory (n123, n139).** It is his signal, but he also says relative volume is enough in crowded names and that waiting for x2 can miss the move. EV-R-20250718-028-a, EV-R-20251015-037-a, EV-R-20251015-042-a.
5. **Daily capitulation needs both a failed opening drive and a trend turn (n6).** He lists them as two alternative cases. EV-R-20241001-012-a.
6. **Never catch a falling knife (n45).** He teaches the right side of the V but also buys some fast flushes. EV-R-20241113-005-a, EV-R-20241213-005-a, EV-R-20241218-018-a.
7. **50% off at breakeven, rest on the 2-minute high (n23).** The rulebook gives it as Lance's rule for ASTS. He says that Lance would do so and that he could not hold it himself. EV-R-20240906-002-c.
8. **Thematic catalyst: put up to 20% into the beneficiaries (n177).** He bought TSLA itself, 200 shares, his stated maximum, to avoid chasing names already up 10%. EV-R-20251204-030-a.
9. **Every direct offering as a short toward the offering price (n147).** He also warns that a direct offering with a huge gap down has high odds of going up. EV-R-20251016-084-a.
10. **DRUG 5 dollar breakout as a high-win-rate buy (n10).** He wrote that it was "actually not easy if do the breakout 5". EV-R-20241016-029-a.

## Gaps in our reconstruction (every `missing` line)

19 lines, 16 distinct gaps. Lines marked ‘later’ rest on posts from December 2025 on, after the framework freeze.

| Gap | Lines | When |
|---|---|---|
| Index exhaustion after explosive index days (one-off HSI thought, weak support) | n17 | earlier |
| Broker turnover as a sign of coming earnings (one-off, weak support) | n18 | earlier |
| Update the DAS platform before the open (operational) | n102 | earlier |
| ‘Tier 1 gap’: fresh news traps holders, short the opening drive | n143 | earlier |
| Third-halt bounce entry | n169 | later |
| Hold a runner into a halt only with a cheap average | n170 | later |
| Day 3 early entry on a shared Day 2 and Day 3 high | n172 | later |
| Offering or extreme gap into daily support: buy the first up-move, stop at day low | n173 | later |
| ‘Professional gap’ concept | n174 | later |
| Chart layout: 2-minute with extended hours, 15-minute without | n180 | later |
| Swing sizing as a share of equity | n187 | later |
| Short puts at daily support and their profit-taking (options are outside the KR scope) | n188, n189 | later |
| A swing entered on the daily chart is exited on the daily chart | n190, n194 | later |
| Trapped-gap short at the open through swing buyers' likely stops | n202, n222 | later |
| At-the-market offering dilution as a price estimate | n203 | later |
| Do not leave an A+ setup after one leg | n219 | later |

The first two may not deserve a rule. `06_Validation/Rule_Check/*_new.jsonl` already notes several of the later ones (trapped gap, staged entries, offering handling, attention limits).

## What was not checked

- Chart images were not opened. Prices and chart readings rest on message text, chart records and evidence records.
- Many lines were decided from evidence records without reading the surrounding messages again.
- The setup pages were searched, not read. Of the Rule_Check files only the `_new` files were read.
- `NOT_FOUND` means the searches named in the note found nothing; it is not proof of absence.
- Near-identical sentences are grouped, and connecting or descriptive wording (for example ‘highly repeatable’) was not scored separately.
- Results such as dollar amounts were checked only where the document states them as part of an example, and against his own account, not broker records.
