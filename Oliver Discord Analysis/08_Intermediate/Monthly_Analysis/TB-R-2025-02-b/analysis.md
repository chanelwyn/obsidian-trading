---
batch_id: TB-R-2025-02-b
role: journal-analyst
scope: review block RB-20250301-01 (header 28-Feb-2025, trading date 2025-02-28)
---
# TB-R-2025-02-b analysis

One dated block: a single post (30 messages, 5 charts) written 2025-03-01 11:58-12:06 HKT about the 28-Feb-2025 session, i.e. a retrospective written after the close. Everything is a retrospective account (`retrospective_account: true`). Reviews are Oliver's own selection of cases; he chose to dwell on a losing trade, which is useful for lessons but gives no base rate. Context-only messages (R-20250228-004 to -011, owned by the previous batch) show him warning that a gap-down bouncy ball stock cannot be shorted blindly and that "same thing can apply to uptrend" (sell the news); they are not extracted here.

## Period summary
- Session SES-20250228. Block type daily_review; assignment basis: header "28-Feb-2025" plus chart dates 2025-02-28 (HIGH).
- Main topic: a loss from repeatedly shorting ACHR after bad news (EV-R-20250301-002-a). Oliver states about -1k lost in the ticker before he gave up (EV-R-20250301-020-a).
- Secondary: IOVA bouncy ball short at 3.80 and a long at 3.65, both 10k shares, "both didn't hold well" (EV-R-20250301-027-a, -028-a); RUN breakdown short, 10k cut to 3.6k, took profit at 7.05 (EV-R-20250301-030-a).

## Candidate principles
### P1. A very strong pre-market bounce that holds near its top, then a break of the premarket key level, means do not short
- Evidence: EV-R-20250301-007-a, -008-a ("price action is bullish more than bearish"), -010-a (7.10 break), -022-a (two keynotes). Classification EXPLICIT; confidence MEDIUM, not HIGH: one session, Oliver-selected review, and the lesson is stated after a loss (hindsight).
- Chart support: IMG-4cfde68cdc0d (premarket range ~6.8-7.2 near the top of a bounce from ~5.9), IMG-4735d04e3f60 (break of the 7.13 line at the open), IMG-5bdbf1550d80 (break of 7.67 and ~7.8 high to ~8.3). Oliver names 7.10; the chart line reads 7.13.
- Counterexamples directly under this principle:
  - IOVA the same day: a gap-down news stock with a bounce was shorted at 3.80 ("bouncy ball short") and a long at the bottom 3.65 both "didn't hold well" (EV-R-20250301-027-a, -028-a), so a bounce on its own was not a reliable signal in either direction.
  - RUN the same day: a breakdown short worked only after size was cut and profit taken at 7.05 (EV-R-20250301-030-a); no ACHR-style lesson is drawn from it.
  - Earlier-week context (R-20250228-005): "can't blindly think short gap down bouncy ball stock" is consistent with P1 but was said about another stock.
  - Earlier months show gap-down bounce shorts working (e.g. R-20241101-006 'for every bouncy ball, I just try short it' in TB-R-2024-10-b); so P1 qualifies, not overturns, the bouncy ball short.

### P2. "Capi bounce in a bad news stock" reasoning can be wrong when the market misread the news
- Evidence: EV-R-20250301-012-a ("how far it bounce from 6.5 ... $1 move is capi bounce in a bad news stock ! ... go higher mean higher EV"), -016-a ("people analyse wrongly the news"). EXPLICIT; MEDIUM.
- Counterexample (what the principle challenges): the idea that higher price after a bounce means more EV for a short. Oliver says this was exactly the mistake: price went from ~7 to ~8.3 and ACHR turned positive on the day (chart, partial; status lines leak later 8.5-8.6 prices).
- Limit: the bounce premise ("capi bounce") is his own label for his thinking at the time, reported after the loss.

### P3. Treat a loss as feedback: prove wrong, find the miss, improve
- Evidence: EV-R-20250301-025-a. EXPLICIT; MEDIUM (a single reflective statement; psychology theme, not a trade rule).

### P4. Size handling when a breakdown does not follow through
- Evidence: EV-R-20250301-030-a (RUN: 10k, "didn't go immediately", cut down to 3.6k, took profit at 7.05). EXPLICIT; LOW-MEDIUM (one trade; sequence of the size cut and the exit is ambiguous). Consistent with the earlier rule "if no momentum I just cut it so fast" (R-20241101-021, TB-R-2024-10-b) but not independent proof.

## Notable decision chain (ACHR)
- Pre-session context (chart): bad news 27-Feb; after-hours drop from ~8.1 to ~5.9, fast rebound to ~7.1 within the after-hours session; premarket range ~6.8-7.2; the 7.13 line and the 7.67 line are printed on the chart.
- Oliver's reasoning while shorting (told afterwards, RETROSPECTIVE): "only look for how far it bounce from 6.5", $1 move seen as capi bounce, keep shorting as price goes higher.
- During the session (as he describes it): break of 7.10 premarket resistance at the open; mild pullback; break of ~7.8; positive on the day; he realised he was wrong and moved on to other stocks.
- Outcome (post): about -1k in ACHR by then; no entry prices, times or size stated.
- Lessons (retrospective): two ignored factors, (1) very strong premarket bounce, (2) premarket key level break; "don't even think short".
- Plan vs actual: his plan was a capitulation-bounce short; the evidence that the stock was not a downtrend stock appeared at the open and he continued shorting instead of stopping at the 7.10 break.

## Other trades
- IOVA short 3.80 and long 3.65: both 10k, both "didn't hold well". No result is stated; both records carry result unknown with the verbatim aggregate in `pnl_note`. The word "crush" in "I crush IOVA bouncy ball short..." is ambiguous and is not interpreted as a win.
- RUN: breakdown short; the chart shows breaks of the 7.91 line (prior close, inferred) and ~7.2; which breakdown he refers to is not stated.

## Setups seen (raw labels)
"capi bounce", "bouncy ball", "bouncy ball short", "long the bottom", "breakdown", "pre market resistance", "pre market key level".

## Missed / watched
None stated. No trade recorded as missed.

## Risk and psychology
- Anger and frustration in wording ("i know im fucking wrong", "so i fuck up") followed by a constructive reframe (EV-R-20250301-025-a).
- He gave up on ACHR at the point the stock turned positive on the day; loss about -1k. Position sizes: IOVA 10k each, RUN 10k then 3.6k; ACHR size not stated.

## Hindsight flags
- Red lines, circles and "T" letters on the charts were drawn after the session; the 'T' meaning on IOVA relies on a legend from another date.
- Status lines on ACHR (10:30, 10:48), IOVA (11:06) and RUN (10:40) show later prices than the last drawn bars (outcome leakage); no prices were taken from them.
- All "at that moment" statements are written afterwards.

## Evidence quality notes
- 12 evidence items cover every substantive Oliver message in the block; image-only messages (five charts) are linked through `chart_ids` and the adjacent text.
- Temporal classes: all reasoning and lesson items are RETROSPECTIVE; the outcome items (-1k, IOVA "didn't hold well") are POST_OUTCOME. No PRE_DECISION item is recorded because no message dates a plan before the trades.
- Prices used as stated: 6, 6.5, 7, 7.10, 7.8, 3.80, 3.65, 7.05; chart-read levels (7.13, 7.67, ~8.3, ~3.74, ~7.2, ~7.03) are attributed to the chart records and not used as fills.
- The ACHR trade is one record for a series of shorts ("keep shorting"); per-add prices are unknown.
- Trade statuses: ACHR, IOVA (x2) and RUN are taken (stated); none missed or watched.

## Terminology
- capi = capitulation bounce/top; bouncy ball = bounce into a falling EMA followed by breakdown; eat = take profit (食); "higher EV" = higher expected value for the short; "cut down to 3.6k" = reduce position to 3,600 shares.

## Contradictions and open questions
- P1 vs the bouncy ball short rule (see counterexamples).
- Whether 7.10 (Oliver) and 7.13 (chart) are the same level (assumed approximate).
- Which RUN breakdown level corresponds to the 10k short.
- Whether the IOVA trades lost money ("didn't hold well") is not stated.

## Escalations
None (no material ambiguity; trading date by header).
