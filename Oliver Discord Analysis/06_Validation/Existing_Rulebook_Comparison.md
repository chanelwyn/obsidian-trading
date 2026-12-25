---
title: Comparison with the older rulebook and Chan's notes
type: comparison
status: final
version: 1.0
phase: 7
generated_by: coordinator (from CMP-1 and CMP-2)
date: 2026-12-25
holdout_status: includes_holdout
tags: [oliver-research, validation, comparison]
---
# Comparison with the older rulebook and Chan's notes

> **Read this after the blind replays.** It names later stock-days that appear in the [replay sets](../04_Manual_Mastery/Learning_Roadmap.md#two-rules-for-the-whole-course).

## What was compared, and how

The archive already held an older rulebook, and the vault holds Chan's own setup cards and routines. Neither was used as evidence. They were opened for comparison only after the framework had been frozen ([Framework_Freeze.json](Framework_Freeze.json)), so they could not shape it. Where a document and Oliver's posts disagree, the posts decide.

| Document | Claims checked | Claim records | Report |
|---|---|---|---|
| Older rulebook, [Master_Trading_System_Rulebook.md](../../Oliver%20Discord%20Achive/Master_Trading_System_Rulebook.md) | 223 | [CMP-1.jsonl](../08_Intermediate/Comparison/CMP-1.jsonl) | [CMP-1.md](../08_Intermediate/Comparison/CMP-1.md) |
| Chan's setup cards, routines, example replays and practice roadmap | 209 | [CMP-2.jsonl](../08_Intermediate/Comparison/CMP-2.jsonl) | [CMP-2.md](../08_Intermediate/Comparison/CMP-2.md) |
| Monthly knowledge base (`oliver_monthly_kb.json`) and monthly notes (`Oliver_Monthly_MD/`) | text matching only | – | below |

| Verdict | Older rulebook | Chan's notes | Meaning |
|---|---|---|---|
| Confirmed | 126 | 78 | his posts say or show it |
| Overstated | 62 | 60 | right in part, but stated as wider, stricter or more certain than he does |
| Contradicted | 18 | 23 | his posts say otherwise, or the facts of the example are wrong |
| False precision | 9 | 0 | a number, order or threshold he does not give |
| Not found | 8 | 12 | the searches found nothing. That is no proof that he never said it |
| Own addition | 0 | 36 | Chan's own routine. No claim about Oliver, so nothing to correct |

Both comparisons read messages, evidence records and chart records. They opened almost no chart images. The final audit read 24 of the 432 verdicts again: 18 held, 5 were partly wrong and 1 was wrong. All six had been too strict or in the wrong category; they are corrected here, with one similar verdict from outside the sample. So expect that some of the other verdicts are too strict as well. The decision-changing ones below were checked again against the rule check and the later evidence.

## The older rulebook

**In short:** use it as a list of topics, not as rules. More than half of its claims hold. The rest are mostly his remarks about one stock on one day, rewritten as a general rule.

### Ten claims to stop using

| The rulebook says | His posts say | Use instead |
|---|---|---|
| Short once the tape is all green into a big ask | In that passage he **buys** the big ask, on the right side of the V | KR-0061; EV-R-20251010-031-a, EV-R-20251010-034-a |
| Starter lots carry no stop | Once, with a size he could sit with, until a double-volume bar gave the low | KR-1326, CON-400; EV-R-20260325-025-a, EV-R-20260325-031-a |
| Trail on the 2-minute bar as the core exit | He says it for breakouts with rising volume. He often banks into speed, and uses 1-minute bars too | KR-0072, KR-0073, KR-0058; EV-R-20241017-019-a, EV-R-20241018-012-a |
| A 2x volume bar is mandatory | It is his signal for a full-size capitulation. In crowded names relative volume can be enough, and waiting for it can miss the move | KR-0047, CON-401, CON-421; EV-R-20250718-028-a, EV-R-20251015-037-a |
| A daily turn needs a failed opening drive **and** a trend turn | He numbers them as two separate best cases | KR-0026; EV-R-20241001-012-a |
| Never catch a falling knife | He teaches the right side of the V. He also buys some fast flushes | KR-0056, CON-208; EV-R-20241113-005-a, EV-R-20241218-018-a |
| For ASTS, use Lance's rule: half off at breakeven, trail the rest | He says this is what Lance would do and that he could not hold it himself | KR-0072; EV-R-20240906-002-c |
| Theme news: put up to 20% into the names that profit | He bought the leader's laggard itself, 200 shares, to avoid names already up 10% | KR-0030, KR-1333; EV-R-20251204-030-a |
| Every direct offering is a short towards the offering price | He also warns that a huge gap down on an offering has good odds of going up | KR-0029, KR-1308, KR-1322; EV-R-20251016-084-a |
| The DRUG break of 5 dollars was a high-win-rate buy | He wrote "actually not easy if do the breakout 5", and he missed the trade | EV-R-20241016-029-a |

### Numbers he does not give

One tick beyond the prior 2-minute bar for the trail; a 30% to 40% gap as a bounce signal; half out at VWAP; ‘4 dollars from the 10 EMA’; a base of 2 to 4 minutes; ‘90% green’ tape; 100 million shares on day 1; bars of 2 million shares; 80% of levels formed in extended hours. Each comes from one stock on one day, or from nowhere. ‘About 10% from the EMA’ he does use, twice (BTCS, 9 July 2025, R-20250710-039; NFE, 18 March 2026, EV-S-20260319-072-a), but as a description and not as a threshold. The method has no fixed measure for these (KR-0021, KR-0045).

### Dates

Many of its case dates are the Hong Kong posting date, one day after the US session. Examples: TNYA is 17 December 2024 (not 18), QBTS 12 December 2024 (not 13), NVDA 27 January 2025 (not 28), CRML 15 October 2025 (not 16), CODX 28 October 2025 (not 29). A replay on the listed date shows the wrong day.

## Chan's setup cards

**In short:** the cards are sound on structure and trigger. They are often **stricter** than Oliver, which is a fair choice of your own but should not be recorded as his rule. They leave out a few filters that he does use.

| Card | Setup page | Same as his posts | Stricter than he is | Missing or looser |
|---|---|---|---|---|
| 1 Bouncy Ball | [short](../02_Methodology/Setups/SET-BOUNCY-BALL-SHORT.md), [parent](../02_Methodology/Setups/SET-BOUNCY-BALL.md) | break of the base, weak bounce, earlier leg down | no short-sale restriction allowed; lower high required; only a confirmed break | the title says two-sided, the card is short only |
| 2 Opening Drive | [page](../02_Methodology/Setups/SET-OPENING-DRIVE.md) | premarket and opening-range breaks, no chasing | A+ daily chart; sector and index must agree | a gap through a daily level, with a premarket that points the same way |
| 3 Daily Bar Turn | [page](../02_Methodology/Setups/SET-DAILY-OVEREXTENDED-TURN.md) | break of the prior daily bar, failed strength at the open | never the front side; lower high and lower low first | he also trades the long mirror |
| 4 Breakout Long | [page](../02_Methodology/Setups/SET-BREAKOUT-LONG.md), [range at top](../02_Methodology/Setups/SET-RANGE-AT-TOP-BREAKOUT.md) | level, tight base, quick follow-through | every context item; a held ask and repeated tests | his stop is closer: the breakout bar low, or one tick under the level |
| 4 Multi-Day Continuation | [second day](../02_Methodology/Setups/SET-SECOND-DAY-PLAY.md), [multi-day](../02_Methodology/Setups/SET-MULTIDAY-BREAKOUT.md) | strong day 1, quiet day 2, level break | strong regime and index | the short mirror; his warning against chasing on day 3 |
| 5 Offering Price Anchor | no setup: news that sets a target (KR-0216, KR-0404, KR-1322, KR-1323) | the offering price as target, a long is possible there | confirmation before a long | the card starts from the short; he says dips near the price can bounce easily |
| 6 Trapped Gap | [page](../02_Methodology/Setups/SET-TRAPPED-GAP.md), added after the freeze | trapped buyers, and where their stops lie | catalyst, failed reclaim and tape all required | a high-volume breakout day before the gap; the gap that is far too large |
| 7 Capitulation Long | [page](../02_Methodology/Setups/SET-CAPITULATION-LONG.md) | climax, turn, EMA and VWAP as targets | never add lower; never without 2x volume | ‘gap fill’ as a target is not his |

### Where the difference changes a decision

1. **Trapped Gap, entry.** The card waits for a failed bounce and reclaim. In his March 2026 example he shorted at the open, as the stops were hit (EV-R-20260318-019-a, EV-R-20260318-023-a).
2. **Trapped Gap, a far larger gap.** If the open is far below the stops, holders may wait or buy more (EV-R-20260318-015-a). The card has no such warning.
3. **Adding lower in a capitulation.** The card forbids it. In March 2026 he bought a second small lot lower, planned, with no stop until a double-volume bar (EV-R-20260325-019-a, EV-R-20260325-031-a). It is one case and an open contradiction (CON-400), not a new rule.
4. **Daily turn, first short.** The card waits for a lower high and a lower low. He also shorts a failed opening drive before that (EV-R-20250912-020-a).
5. **Bouncy ball filter: the card was right to leave it out.** In September 2025 he said that without a gap down or an over-extended daily he would not look for this short (EV-S-20251001-006-a). In March 2026 he called a case with neither an "A+ Trade" (EV-R-20260319-001-a). We now read the filter as a preference (CON-405).
6. **Offering price.** After an offering gap down the open is usually near the price already, so there is little left to short (EV-R-20251029-019-a, EV-R-20260130-019-a; KR-1323).
7. **No trigger, no entry.** He documents entries inside the base and before the break (EV-R-20250107-027-a, EV-R-20241213-013-a). When this is justified is still open (CON-141).
8. **Breakout stop.** A stop under the base, VWAP or a swing low is wider than his, so the same money at risk buys fewer shares (EV-R-20241111-012-a, EV-R-20241115-023-a).
9. **Opening drive, what qualifies it.** Not an A+ daily, but a gap through a daily level and a premarket that agrees (EV-R-20240922-001-b, EV-R-20250502-017-a). He broke this once himself, out of habit (KR-1331).
10. **A-grade only.** His grades run down to C, which he trades small (EV-R-20250307-015-a). Trading only A is your rule.

### Notes and links to correct

Nothing in the vault was changed. These are for Chan to decide.

| Note | What to look at |
|---|---|
| `03 Replay/03.1 A+ Examples/RLAY 2024-09-11.md` | It says strong daily uptrend. The chart shows an overnight gap down from about 8.9 to 7.1; the flat top formed after the open (IMG-66c27c00c79f) |
| `TIGR 2024-10-04.md` | 4 October is a second-day play that he missed. The reasons in the note (premarket resistance, breakout volume) belong to 3 October (EV-R-20241004-017-a, EV-R-20241005-004-a) |
| `KWEB TAL 2024-10-01.md` | The session is 30 September. He also lost heavily that week by shorting TAL's front side, which the note leaves out (EV-R-20241001-023-a) |
| `ASML 2024-10-15.md` | He calls it "ASML is hard money" and not for beginners. He bought 20 shares before any turn (EV-R-20241016-026-a, EV-R-20241016-018-a) |
| `03 Replay/VIPS 2024-08-20.md` | The heading says 2026-08-02. The rest is an empty template |
| `02 Setup Card/6 - Trapped Gap.md`, line 17 | It starts `chane# Trapped Gap`, so the heading does not show |
| All setup cards | They cite a ‘Combined Setup File’ that is not in the repository. What rests only on it could not be checked |
| Benchmark links in the cards | QBTS 2024-12-19 is a bottom **long**, not a short. TIGR 2024-10-04 is neither a bouncy ball nor an opening drive. CPRI day 3 is a missed **short** under a long card. ZONE is the session of 10 November 2025, a losing opening-drive short. DRUG was missed and outside his playbook |
| `Replay Ticker List.md` | Fifteen entries carry the Hong Kong date. JBLU 2025-10-30 matches nothing (2024-10-30 is likely), and SMR 2024-09 matches nothing (2024-10-23 is likely). Details per line: [CMP-2_replays.jsonl](../08_Intermediate/Comparison/CMP-2_replays.jsonl) |

Benchmark replays for the empty levels 5 to 10 of the practice roadmap are in the [Learning roadmap](../04_Manual_Mastery/Learning_Roadmap.md#your-ten-practice-levels).

## The monthly knowledge base and notes

They are his posts, regrouped by month. A text comparison found 5,543 of the 5,545 text blocks of the monthly notes, and all 6,032 entries of the JSON file, word for word in the review log. They add nothing new, so counting them as a second source would count the same post twice. November 2024 is missing from the monthly notes.

## What the comparison added to the reconstruction

The two reports named gaps in our own framework. Each was checked and closed, or left out with a reason.

| Gap | What was done |
|---|---|
| Trapped buyers and the place of their stops; his ‘Tier 1 gap’ and ‘professional gap’ | [SET-TRAPPED-GAP](../02_Methodology/Setups/SET-TRAPPED-GAP.md), KR-1320 |
| Bounce after the third trading halt; holding into a halt only with a cheap average | KR-1324 |
| Early entry over a shared pullback high | KR-1321, KR-1340 |
| Offering or extreme gap at a daily support: buy the first move up, stop at the day low | KR-1308 |
| At-the-market offering: dilution as a rough price estimate | KR-1322 |
| Measured move to find where a fall may end | KR-1325 |
| Swing in and out on the daily chart, sized as a share of equity | KR-1333 |
| Leaving a very good setup after one leg | CON-430 (open), KR-1332 |
| Chart layout: daily, 15-minute without extended hours, 2-minute with them | noted here only: EV-R-20251205-064-a, EV-R-20251205-068-a |
| Update the trading platform before the open | noted here only, an operating habit: EV-R-20250222-006-a |
| Index exhaustion after very large index days; broker turnover as a sign of coming earnings | left out: one remark each, the first marked "just my thinking" (EV-R-20241008-014-a, EV-R-20241004-019-a) |
| Selling short puts at a daily support | left out: options in a separate account, outside this reconstruction (EV-R-20251202-013-a) |

## Limits

- ‘Not found’ rests on text searches in English and Cantonese. Text inside images, videos and paid material outside the archive was not searched.
- Similar sentences were grouped, so the counts depend on how a document was cut into claims.
- The comparison shows how far a document agrees with his posts. It does not show which version trades better.
