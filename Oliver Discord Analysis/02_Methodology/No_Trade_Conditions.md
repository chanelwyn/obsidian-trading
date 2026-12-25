---
title: No-Trade Conditions
type: methodology
status: final
version: 1.0
phase: 5
task_id: P5-NOTRADE
generated_by: methodology-researcher
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, methodology]
---
# No-Trade Conditions

## Purpose and scope

This document reconstructs when Oliver does not trade, trades less, waits, passes on a candidate he has seen, or misses a trade his own rules called for. It covers market and day conditions, stock disqualifiers, timing (too early, too late, waiting for confirmation), the personal conditions he states, rejected and missed opportunities, and a table of documented waits. It is research into a documented method, not advice.

- **Evidence base:** training period only (US Eastern trading dates up to 2025-11-24). What came later is added in the parts marked ‘Later evidence’ (from 2025-12-01). Starting slices: the no-trade topic digest (182 evidence records tagged `no_trade`, `waiting` or `missed`); the trade records with status `rejected` (7), `watched` (7) and `missed` (95) out of 656; the `no_trade` field of the 227 session records (17 non-empty); sections 18 and 23 of the setup entries in [Setups/](Setups/); and the original messages behind every load-bearing quote, opened with `show.py`. Two chart images were inspected directly (IMG-cb304b3e2e81, IMG-962a06adf297).
- **Not repeated here:** stopping for the day, loss caps, overtrading and discipline are in [Risk_Management.md](Risk_Management.md) and [Psychology.md](Psychology.md); market regime is in [Market_Context.md](Market_Context.md); candidate filters are in [Stock_Selection.md](Stock_Selection.md). The principles below cite those KR IDs instead of restating them.
- **Terms:** a *pass* (status `rejected`) is a candidate Oliver saw and declined for a stated reason; a *wait* is a decision to hold off until a named trigger prints; a *miss* is a trade his own rules called for that he did not take (absent, slow, biased); a *no-trade day* is a day on which he says he made no trade, or no meaningful one.
- **Decision quality versus outcome:** anything known only after the decision is labelled "after the fact" and kept in separate columns. A pass that followed his stated conditions is recorded as consistent with them even when the stock later moved. Outcomes come from his own words, his execution screenshots or chart records, never from outside price data.
- **Timing labels:** support timing counts the cited evidence by the extraction's temporal class. *Decision-time accounts* (`PRE_DECISION`, `DURING_EXECUTION`) describe what Oliver knew or did at the time, but most were written after the session. *After the fact* means `RETROSPECTIVE` or `POST_OUTCOME`. *Posted live* means the message itself was posted in the premarket or regular session of the trading day. The lines are computed by `07_Scripts/fill_support_timing.py`.

## Summary

- Thin days mean smaller and fewer trades, rarely none. Of 227 training sessions, 12 carry a `no_trade` flag and only one (2024-09-04) says no trade was made; the rest are "no good" or ‘no meaningful trade’ days, or single passes (KR-0700, KR-0701).
- Market-wide conditions mostly change size and direction, not participation: a strong regime vetoes the opposite-direction pattern (KR-0703), and event days are "be safe" days that can still be easy (KR-0702). No rule is documented for holidays, half days, macro releases or market-wide low volume (KR-0704).
- The firmest disqualifiers concern the stock: he cannot short or fill it (KR-0706), it has no defined level (KR-0708), it is on the wrong side of the daily chart (KR-0709), or news drives or caps the move (KR-0710). Spread and thin liquidity usually mean wait, trade small or let it go rather than a ban (KR-0707).
- Timing fails in two documented ways. Too late (alert after the flush, already over-extended, Day 3, gap to target) means no chase (KR-0712); too early (no price x2 and volume x2, above VWAP, prior daily bar low intact) means wait (KR-0713).
- Waiting is written as a named trigger plus a price alert (KR-0714). Of the 31 waits in Table 1, 17 ended in a trade (13 on the awaited trigger, 4 on a different one), 4 in a miss, 1 in a pass, 1 in a chase he called a mistake, and 8 have no documented end.
- A pass names the missing condition and stands after the stock moves (PSKY, OPEN, FMC, PONY, JOBY); he judges the decision against his setup conditions, not the result (KR-0717).
- Misses are graded and kept as cases: accepted when his rule said wait, the trade needed a chase or it was outside his playbook; criticised when he was absent, slow or biased. 45 of the 95 `missed` records give no cause; where one is given, not being at the screen or not watching the stock is the most common (KR-0719, Table 2).
- After a miss he looks for the next structure on the same stock (range low, the next flat top, the first lower high, a volume x2 bar) instead of chasing (KR-0720).
- The personal no-trade reasons he gives are few (out all day, tired, at the loss cap); a loss leads to smaller size, not to stopping, and most absences are counted as costs (KR-0716).

## Principles

**A. Day and market conditions**

### KR-0700 · Thin days: trade less and smaller, rarely not at all
- **Statement:** When the premarket list is empty or the day is "boring", Oliver's documented response is to trade smaller, lower the day's loss cap and wait for intraday alerts, while still taking small or easy trades. Among the session records, only one day (2024-09-04) states outright that he made no trade; the others flagged are "no good" or ‘no meaningful trade’ days, or single passes.
- **Type:** practice
- **Classification:** OBSERVED · **Confidence:** MEDIUM — the ‘smaller, not none’ behaviour is stated on 9+ dates (KR-0620, HIGH); the ‘rarely none’ half rests on session records: 12 of 227 training sessions carry `no_trade.occurred = true` and only one says "無trade 到" (no trade). Session flags are incomplete, so absence of a flag proves nothing.
- **Applies when:** the premarket is graded C or has "nothing interesting", there is no news, no good daily chart, or the market is slow and range-bound; **Does not apply / limits:** on A days the opposite holds (KR-0815 in Psychology.md); event days are in KR-0702 and multi-week dull periods in KR-0701
- **Evidence:** EV-R-20240822-004-a, EV-R-20241022-002-a, EV-R-20241112-013-a, EV-R-20241108-022-a, EV-R-20241212-002-a, EV-R-20250214-001-a, EV-S-20250708-003-a, EV-R-20250910-002-a, EV-R-20251125-006-a, EV-R-20240905-001-a
- **Counterexamples / exceptions:** EV-R-20250131-030-a (stopped after two trades for a personal reason, KR-0716); EV-R-20250626-007-a and EV-R-20250614-009-a (stepping away in dull periods is stated as an option, KR-0701). Examples of the behaviour: "I didn't find any good opp. I only keep scalping JD" (2024-08-21); "全部都係test lot 400-600股" (all test lots of 400-600 shares) on a "defense day" (2024-11-11); "呢日勁悶 ... 周圍搵野炒" (very dull day ... looked around for something to trade, 2024-12-10); a "boring day" with "no home run setup" on which he still played SES, WULF and WOLF "big enough" (2025-07-07).
- **Support timing:** decision-time accounts 2, after the fact 8, posted live 0, on 10 dates · **Period:** 2024-08-21 to 2025-11-24
- **Related:** KR-0620, KR-0617, KR-0627, KR-0802, KR-0105, KR-0224

### KR-0701 · Dull periods: day-trading exposure is cut for days or weeks
- **Statement:** Beyond single days, Oliver describes stretches without news or earnings in which his setups do not work. His stated responses are to trade smaller, accept small losses, step away ("何不如襯悶市抽離返股市", why not step away from the market while it is dull), or study swing charts. At the end of the training period he set a day-trading loss cap of "about 200 usd" because swing trading high-beta stocks "now is better EV than what I normally did in day trading".
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated on 2025-06-13, 2025-06-25, 2025-09-19, 2025-10-27 and 2025-11-24, all in reviews; KR-0821 covers the June 2025 statements in detail.
- **Applies when:** pre-earnings or news-less periods, or when he judges that his strategy currently "唔work" (does not work); **Does not apply / limits:** no rule says how long to step away; the November 2025 shift sits at the edge of the training window; what became of it is in the section ‘Later evidence’
- **Evidence:** EV-R-20250614-008-a, EV-R-20250614-009-a, EV-R-20250626-007-a, EV-R-20250920-002-a, EV-R-20251028-001-a, EV-R-20251125-008-a, EV-R-20251125-009-a
- **Counterexamples / exceptions:** EV-R-20250714-001-a with EV-R-20250714-008-a (on 2025-07-11, "classic boring day + CS lag", he stayed past his usual hours and scalped an afternoon range for "almost another 4k" instead of stepping away).
- **Support timing:** decision-time accounts 0, after the fact 7, posted live 0, on 5 dates · **Period:** 2025-06-13 to 2025-11-24
- **Related:** KR-0821, KR-0617, KR-0620, KR-0700

### KR-0702 · Scheduled event days: "be safe", not abstain
- **Statement:** Before the US election session he wrote "今日開始大選, be safe today again" (the election starts today, be safe today again); his review then called the day easy "because so many gapper". On the tariff-news day he called the session "boring ... if not waiting for breaking news", said "the market quite slow and range" before the news, waited for Trade Ideas alerts, and described the post-news approach as slow, small-spread stocks forming a consolidation at the high.
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** LOW — two events (2024-11-05, 2025-04-09); one line posted before the session.
- **Applies when:** known market-wide events; **Does not apply / limits:** nothing was found on FOMC, CPI or other scheduled releases (KR-0704); election-linked news made capitulation tops hard to catch (EV-R-20241113-033-a) and fed a full-size GEO loss (EV-R-20241107-015-a)
- **Evidence:** EV-R-20241105-008-a, EV-R-20241106-001-a, EV-R-20250410-001-a, EV-R-20250410-003-a, EV-R-20250410-018-a, EV-R-20241113-033-a, EV-R-20241107-015-a
- **Counterexamples / exceptions:** the 2024-11-05 "easy day" itself shows that "be safe" did not mean staying out. Searched `FOMC|CPI|fed |powell|NFP|議息|election|選舉` and "tariff" in Oliver's evidence.
- **Support timing:** decision-time accounts 1, after the fact 6, posted live 0, on 4 dates · **Period:** 2024-11-05 to 2025-04-09
- **Related:** KR-0106, KR-0108, KR-0105

### KR-0703 · A strong regime vetoes one direction, not the whole day
- **Statement:** In a strong market he stops looking for short setups that need weakness: "Adapt the Market is Fucking important ... recent days the market so strong ... bouncy ball not work" (2025-02-07), "i saw so many failed bouncy ball recent day" (2025-02-10), and "this is the long, capi opp market ... later will change to breakdown, bounce short market i believe but not now" (2025-07-09). Bouncy-ball shorts on Chinese names without intraday weakness were "outside my playbook" (2024-10-09). The documented effect is a direction veto, not a no-trade day.
- **Type:** disqualifier (direction-specific)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — four dates, all retrospective; the setup entries carry the same disqualifier (SET-BOUNCY-BALL, SET-BOUNCE-SHORT and SET-BREAKDOWN-SHORT, section 18).
- **Applies when:** several days of failed short patterns or strong long follow-through; **Does not apply / limits:** no market-wide measure is given; the regime is read from how the day's movers behave (KR-0101)
- **Evidence:** EV-R-20250208-024-a, EV-R-20250211-006-a, EV-R-20250710-048-a, EV-R-20241010-001-d
- **Counterexamples / exceptions:** none found in the no-trade and waiting slice; CON-100 in Market_Context.md records a February 2025 bouncy-ball short he still called a "perfect example".
- **Support timing:** decision-time accounts 0, after the fact 4, posted live 0, on 4 dates · **Period:** 2024-10-09 to 2025-07-09
- **Related:** KR-0100, KR-0101, KR-0102, KR-0109

### KR-0704 · Holidays, half days, macro releases and market-wide low volume: no documented rule
- **Statement:** No training-period statement says whether Oliver trades less on US holidays, half days, FOMC or CPI days, or market-wide low-volume days. The only holiday mention is a weekend note that "monday is holiday in US" with "nothing special" planned. The volume conditions he does state are stock-level (volume x2 for capitulation, liquidity for size), not market-level. Day-of-week remarks are context only: "monday without news" (2025-10-27) and "星期5無乜選擇" (a Friday without much choice).
- **Type:** evidence gap
- **Classification:** UNVERIFIED · **Confidence:** LOW — absence after targeted searches; absence of evidence is not evidence that no rule exists.
- **Applies when:** questions about calendar or macro-event conditions; **Does not apply / limits:** answer UNKNOWN; do not infer a holiday rule from the dull-day practice in KR-0700
- **Evidence:** EV-R-20250524-009-a, EV-R-20251028-001-a, EV-S-20250105-019-b
- **Counterexamples / exceptions:** searched (Oliver, training period): `holiday|christmas|thanksgiving|half day|假期|聖誕`, `low vol|no vol|無vol|冇vol|成交少|無成交`, `FOMC|CPI|fed |powell|NFP|議息`, `cold|choppy|chop |無方向|悶|slow market|range day`.
- **Support timing:** decision-time accounts 0, after the fact 3, posted live 0, on 3 dates · **Period:** 2025-01-05 to 2025-10-27
- **Related:** KR-0700, KR-0701

### KR-0705 · Choppy price disqualifies a level or a stock, but chop is also scalped on purpose
- **Statement:** Choppiness is cited at the level or stock scale, not as a market state: on RGTI "14.2 support area, is not easy, so choppy" and "15.30 resistance area also so choppy and no clear consolidation at high, no chance for me to setup breakout trade"; on TSHA, wicks on every bar ("好chok", very choppy) mean he expects its breakouts not to be clean; TIGR "Most of the time is fucking tough". For capitulation turns he rates a rounded drop with chop "not good". He also trades chop deliberately: small-size "easy chop" after a heavy opening loss (BBY) and an afternoon range scalp worth "almost another 4k" (OPEN).
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — four dates for the disqualifier (one a same-day reply in the student room), two dates for deliberate chop scalps.
- **Applies when:** deciding whether a level or a stock offers a defined entry; **Does not apply / limits:** the chop scalps are small-size or edge-of-range trades; trading into the chop just after the open cost him 500 USD on MQ (EV-R-20241106-013-a)
- **Evidence:** EV-R-20250717-027-a, EV-R-20250717-029-a, EV-S-20251003-001-a, EV-R-20241008-032-a, EV-R-20250402-023-a · **Charts:** IMG-d780fed339fa
- **Counterexamples / exceptions:** EV-R-20250305-025-a (BBY "scalp some easy chop with small size"), EV-R-20250714-008-a (OPEN afternoon range scalp), EV-R-20241106-013-a (lost in the opening chop before the winning MQ short).
- **Support timing:** decision-time accounts 1, after the fact 4, posted live 1, on 4 dates · **Period:** 2024-10-07 to 2025-10-02
- **Related:** KR-0708, KR-0210, KR-0622

**B. Stock disqualifiers**

### KR-0706 · Tradability comes before the chart
- **Statement:** If he cannot short the stock at his broker, cannot get filled under SSR, or the broker restricts the name (sub-$1 stocks in July 2025), the trade is off however good the chart, and he keeps grading the chart on its own terms: "All give you A+ / the only on9 thing is that Charles Schwab not allow to short sell CRCL ... but anyway, chart is the chart, this is still perfect spot". After the broker change he said SSR stocks "almost can't fill ... not even small size", preferred longs, and graded a DVLT long "A+ ... because the sizing will not limited by SSR mode". He told a student whose broker could not short to "focus more on long setup".
- **Type:** disqualifier (access: broker ban, no borrow, no fill under SSR)
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on 9 dates from 2024-10-14 to 2025-10-29; four originals opened; one answer posted live in the room (2025-09-24).
- **Applies when:** short setups at a restricted broker, SSR-flagged stocks and sub-$1 names; **Does not apply / limits:** broker- and period-specific (TD in 2024, Schwab from mid-2025); it is not a property of any setup
- **Evidence:** EV-R-20241015-004-a, EV-R-20241022-033-a, EV-R-20250703-008-a, EV-R-20250722-034-a, EV-R-20250830-009-a, EV-R-20250903-009-a, EV-R-20251010-054-a, EV-R-20251030-015-a, EV-S-20250924-010-a
- **Counterexamples / exceptions:** none found of trading through a restriction; EV-R-20250522-008-a (INFERRED, LOW) suggests a blocked WOLF short but the reading is uncertain.
- **Support timing:** decision-time accounts 0, after the fact 9, posted live 1, on 9 dates · **Period:** 2024-10-14 to 2025-10-29
- **Related:** KR-0209, KR-0606

### KR-0707 · Wide spread and thin liquidity: wait longer, trade smaller or let it go
- **Statement:** In the documented cases a wide spread or heavy slippage rarely removes a stock by itself; it changes the decision. He waits for a cleaner trigger ("very patient to wait ... because this stock with crazy spread", CORT), caps size (WRD "only can play small size"; SMMT "i long small size because this stock spread and slippage"; GRPN "唔敢玩大", did not dare to play big), or accepts missing a fast move rather than chasing it ("because this stock so tricky and fast and spready / i don't mind if i wont chase and the stock keep going", SERV). With platform lag he avoids such stocks outright: "when the internet iis lag, i can't play large spread and large slippage stock".
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — direct statements on 9 dates and consistent in kind; two items describe decision-time choices (the 2025-04-07 watchlist quote, the SMMT size note), but every item was posted after its session, so the rule rests on reviews; CORT and SERV originals opened.
- **Applies when:** a candidate with a wide spread, heavy slippage or low volume; **Does not apply / limits:** an outright veto is documented only under platform lag (EV-R-20250128-036-a, EV-R-20250408-007-a); warnings that PGY or XYZ are ‘not for beginners’ are teaching advice, not his own constraint
- **Evidence:** EV-R-20250402-008-a, EV-R-20250410-010-a, EV-R-20250603-017-a, EV-R-20241114-040-a, EV-R-20250218-012-a, EV-R-20250523-004-a, EV-R-20250128-036-a, EV-R-20250408-007-a, EV-R-20241113-017-a
- **Counterexamples / exceptions:** EV-R-20250403-009-a (QSG: he judged the spread small, traded, and lost on the slip; the screen failed in a case he did take).
- **Support timing:** decision-time accounts 2, after the fact 7, posted live 0, on 9 dates · **Period:** 2024-11-12 to 2025-06-02
- **Related:** KR-0602, KR-0204, KR-0623

### KR-0708 · No defined level, no trade
- **Statement:** A stock between levels ("no man land") or without a level he can act on gives him no entry. Chinese names stay on the watchlist "because some time intraday they still can form flat support or resistance", but are ignored while "they stay in no man land"; the quantum names in "daily chart no man land" made a day "唔易炒" (not easy to trade); after an offering price is reached, "no opp ... just no man land" (CODX); on SMCI he "spot 唔到一個位我想打" (could not spot a place I wanted to play) even on replay; on XYZ, "not interested shorting near 44.30 now, unless it form longer term range at low". The response is to set alerts at the levels or drop the name.
- **Type:** disqualifier by default (he has traded a stock between levels and judged it a poor setup)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — six dates (2024-10-09 to 2025-10-30), all after the session; one item is an extraction inference (EV-S-20250929-005-c, LOW).
- **Applies when:** price sits between daily or intraday levels, or the level is choppy (KR-0705); **Does not apply / limits:** "no man land" is the middle zone between two levels ("no man lands (中間位)", EV-R-20251029-029-a; IMG-72ee23f582ef), with no measured distance; KR-0801 ("no chart, no trade") is the general form
- **Evidence:** EV-R-20241010-001-c, EV-R-20241227-002-a, EV-R-20251031-026-a, EV-R-20241105-002-a, EV-R-20250504-015-a, EV-S-20250929-005-c
- **Counterexamples / exceptions:** CORZ (2025-03-06): "just no man land ... some time i earn, but didn't mean this is good setup" (EV-R-20250307-035-a), so he has traded there and judges it a poor setup.
- **Support timing:** decision-time accounts 0, after the fact 6, posted live 0, on 6 dates · **Period:** 2024-10-09 to 2025-10-30
- **Related:** KR-0203, KR-0801, KR-0705

### KR-0709 · Wrong side of the daily: the setup is not even looked for
- **Statement:** The daily chart decides which intraday setups are eligible, and a candidate on the wrong side is passed before any intraday trigger: "如果唔係gap down, 或daily over extended up trend, 我唔會去搵bouncy ball breakdown" (if it is not a gap down or a daily over-extended uptrend, I won't look for a bouncy-ball breakdown); while the prior daily bar low holds, "lance define this still not back side ... 我對short 無乜興趣" (I have little interest in shorting); daily-capitulation runners that gap up again are not breakout longs, and over-extended gap-downs are not breakdown shorts unless a very clear bouncy ball forms; on EA "this pre market weakness only show me, this is far more extended"; on the quantum names "they all drop too much for me"; "if something gap down too much, no longer over extended then no need to chase short"; and on FMC no bounce long against a long-term downtrend with fresh bad news.
- **Type:** disqualifier for the setups he names, chiefly the bouncy-ball breakdown; preference otherwise
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on 11 dates (2024-12-30 to 2025-10-30), including a general teaching rule (2025-09-30); with a live-room reply quoting his December 2024 premarket alert lists for daily over-extended names and a same-day lesson posted during the 2025-09-25 session (the SMMT 09:29 plan is a screenshot posted after the session); five originals opened.
- **Applies when:** selecting and grading candidates premarket and at the open; **Does not apply / limits:** his own exceptions: a "really really bouncy ball at low" can reopen the breakdown short (CON-101 in Market_Context.md), and intraday relative strength can overturn the daily read (FUBO, KR-0229)
- **Evidence:** EV-S-20251001-006-a, EV-R-20250429-004-a, EV-R-20250429-006-a, EV-R-20250312-012-a, EV-R-20250124-018-a, EV-R-20250109-002-a, EV-R-20251005-075-a, EV-R-20251031-004-a, EV-R-20250228-002-a, EV-R-20250926-019-a, EV-S-20241231-009-a, EV-R-20250426-020-a · **Charts:** IMG-d67303bc8a6e, IMG-f0adff779e48
- **Counterexamples / exceptions:** EV-R-20250320-004-a (a week after the gap-down statement he shorted breakdowns on such names; see CON-101 and the resolved ESC-TB-R-2025-03-a-01); EV-R-20250222-009-a (ABR, 2025-02-21, before the rule: a "perfect example" of the short without a gap and without an over-extended daily).
- **Support timing:** decision-time accounts 6, after the fact 6, posted live 3, on 11 dates · **Period:** 2024-12-30 to 2025-10-30
- **Related:** KR-0110, KR-0111, KR-0113, KR-0116, KR-0232, KR-0223

### KR-0710 · News that removes or caps a trade
- **Statement:** News changes the decision in four documented ways. (1) News behind a capitulation made him skip it: "because I saw the MA news, I scared to trade capitulation with news" (MCRB). (2) An offering price caps the move and becomes the target: "price -> 等於目標價" (the price equals the target price); "but sorry, but offering price 12.85" (CLF); after CODX reached its 0.55 offering price, "no opp". (3) Fresh bad news on a stock in a long-term daily downtrend removes the bounce long: "Don't Fight the Trend Until it Really Really Capitulatory" (FMC). (4) Not knowing what the news was made him hesitate at a capitulation low (NAK, a little afraid it was bankruptcy news). His lesson: "Read the fucking news is very valuable for trading decision ... especially for capitulation".
- **Type:** disqualifier (context-dependent)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — five dates (2024-09-06, 2024-09-16, 2025-07-17, 2025-10-28, 2025-10-30), all reviews; the direct rule is 2024-09-16, "capitulation is not good , if stock have news" (EV-R-20240918-005-a); whether news-driven capitulations should be avoided or traded is itself contested (CON-120 in Stock_Selection.md).
- **Applies when:** capitulation setups and offering gap-downs; **Does not apply / limits:** breakout longs want a real catalyst (KR-0213), so news is a requirement there; bankruptcy news alone is not a disqualifier (WOLF was graded "A!! bankruptcy" on a premarket watchlist, EV-R-20250522-004-a)
- **Evidence:** EV-R-20240909-013-b, EV-R-20251029-018-a, EV-R-20251029-038-a, EV-R-20251031-022-a, EV-R-20251031-026-a, EV-R-20251031-004-a, EV-R-20250718-043-a · **Charts:** IMG-97836e130b11, IMG-961924df6081
- **Counterexamples / exceptions:** EV-R-20240909-015-a (on MCRB: "next time I will still do it"); EV-R-20250522-004-a (a bankruptcy-news name graded A).
- **Support timing:** decision-time accounts 0, after the fact 7, posted live 0, on 4 dates · **Period:** 2024-09-06 to 2025-10-30
- **Related:** KR-0211, KR-0212, KR-0215, KR-0216, KR-0811

### KR-0711 · Not in play, or personally disliked: downgraded rather than banned
- **Statement:** A stock that has stopped being in play is at most a small trade: "WRD chart form bouncy ball, but not very inplay, just grade C scalp"; names that went "由in play 去到變到而家唔係太in play" (from in play to not very in play) made the day hard to trade. Asked in the live room why he ignores SOUN, he said "其實都可以" (actually it is fine), but "呢隻我之前成日輸錢" (I often lost money on this one before), so his lack of interest is "純粹" (purely) personal.
- **Type:** preference
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — three dates (one live answer, two reviews), one example per sub-point; the in-play rule itself is stronger in KR-0203.
- **Applies when:** choosing between candidates; **Does not apply / limits:** the SOUN reason is his own and he calls the stock fine; it is not offered as a rule for others
- **Evidence:** EV-R-20250429-018-a, EV-R-20241227-002-a, EV-S-20241224-001-a · **Charts:** IMG-2af9548a3cc4
- **Counterexamples / exceptions:** EV-R-20241108-022-a (he traded APPS and NIO though he "唔係好鐘意", did not really like them, because there was nothing else to do).
- **Support timing:** decision-time accounts 1, after the fact 2, posted live 1, on 3 dates · **Period:** 2024-12-23 to 2025-04-28
- **Related:** KR-0202, KR-0203, KR-0235

**C. Timing: too late, too early, waiting for confirmation**

### KR-0712 · Too late: the move has already happened
- **Statement:** Oliver names specific "too late" situations, and in each the documented decision is not to chase: the alert fires after the flush ("when my alert show me like this / no point for me to chase short in over extended trend", ASTS); the move is already over-extended when he first looks (ARBE "when i watch, it already breakdown and over extended"; APLD "the move from 4.90 to 4.25, already super over extended for me"); the stock has fallen without a single bounce ("4.3 去到2.5 都無彈過一次 ... 我真係唔想再2.5 追short", from 4.3 to 2.5 without bouncing once ... I really did not want to chase the short again at 2.5, NFE); the gap lands on his own target ("一野gap 到去我本身做short 既目標價.. no good", it gapped straight to my short target, DFLI); Day 3 of an over-extended down move ("don't chase shorting in day 3"); and later entries in a down leg that is already extended (RGTI spots 2 and 3 against spot 1).
- **Type:** disqualifier by default (the chases he took anyway are breaches he criticised)
- **Classification:** EXPLICIT · **Confidence:** HIGH — eight dates, with taken trades that follow the rule (the ASTS capitulation long, the NFE breakout long); the only item posted during a session is a same-day lesson (EV-R-20250926-019-a, 12:11 ET); the premarket description of 2025-01-02 (EV-R-20250106-010-a) was posted four days later; ASTS, APLD, SERV and NFE originals opened.
- **Applies when:** the first sighting or the alert comes after the impulse; **Does not apply / limits:** fresh opening-drive breakdowns he plans to "chase short fast" (CON-061 in Psychology.md); a too-late short often turns into a capitulation long instead (ASTS)
- **Evidence:** EV-R-20250130-036-a, EV-R-20250130-031-a, EV-R-20250109-029-a, EV-R-20250416-009-a, EV-R-20250516-018-a, EV-R-20251007-020-a, EV-R-20250926-019-a, EV-R-20250122-036-a, EV-R-20250106-010-a · **Charts:** IMG-17ce22a7e756, IMG-4b393cc7d3c4, IMG-e4a0529763d5
- **Counterexamples / exceptions:** EV-R-20251016-017-a (CRML: he chased the low after an alert, a rule broken rather than an exception, called ‘a very bad FOMO trade’); EV-R-20250516-004-a (NFE: "呢隻大單Trend 就咁睇應該要賺好多", this big one-way trend should have made a lot, see CON-181).
- **Support timing:** decision-time accounts 4, after the fact 5, posted live 1, on 8 dates · **Period:** 2025-01-02 to 2025-10-06
- **Related:** KR-0803, KR-0629, KR-0116, KR-0720

### KR-0713 · Too early: the trigger condition has not printed
- **Statement:** Waiting is the documented decision when the setup's own trigger is missing: a capitulation without price x2 and volume x2 ("Capitulation 如果未去到vol 同price x2, 都可以等下", if it has not reached volume and price x2 you can wait, because entering before the final bar means taking "最傷果下", the most painful part); a front-side stock above VWAP ("as lance said, if above vwap, don't short it unless it really capitulate"; "wait for the backside !!!!"); a stock not capitulating enough ("等short 佢又唔夠capitulate ... 所以我都係到等同望", to short it, it was not capitulating enough, so I just waited and watched, WULF); a steady fall without accelerating red bars ("No reason to play long until it make right side of V", FMC); a prior daily bar low still intact (PONY); and guessing before the open ("don't need to get in early or early guess"). In crowded or very large stocks he says volume x2 must be judged relatively (CON-202).
- **Type:** context-dependent (condition for a full-size entry in the setups named; relative volume in crowded names, CON-202)
- **Classification:** EXPLICIT · **Confidence:** HIGH — ten dates from 2024-10-21 to 2025-10-30, one in the live room ("now im waiting asst nrgv to capi / waiting vol bar x2 / then i will find spot to long", 2025-09-24); NAK, OPEN, PSKY, FMC, WULF and ASST originals opened.
- **Applies when:** capitulation, back-side and turn setups; **Does not apply / limits:** relative volume in crowded names (CON-202); in a fast flush the buying window can be seconds (NAK at 1.00, EV-R-20250718-031-a)
- **Evidence:** EV-R-20250718-035-a, EV-R-20250718-028-a, EV-R-20250903-004-a, EV-R-20251022-005-a, EV-R-20250722-004-a, EV-R-20250722-006-a, EV-R-20250722-012-a, EV-R-20241022-020-a, EV-R-20250814-016-a, EV-R-20251031-006-a, EV-R-20250429-004-a, EV-S-20250924-011-a, EV-R-20250329-006-a · **Charts:** IMG-962a06adf297, IMG-cb304b3e2e81, IMG-a5b49eeb714f
- **Counterexamples / exceptions:** EV-R-20251015-042-a (BITF: "if you wait vol x2, then you will miss"); EV-R-20250718-026-a (NAK: he took earlier large-looking volume for the capitulation; the real x2 bar came later).
- **Support timing:** decision-time accounts 2, after the fact 11, posted live 1, on 10 dates · **Period:** 2024-10-21 to 2025-10-30
- **Related:** KR-0624, KR-0111, KR-0714

### KR-0714 · Waiting is written down as a named trigger plus an alert
- **Statement:** When Oliver waits, he states the exact event he is waiting for and usually sets a price alert, then turns to other stocks: "I alert 2.50 for Second day Breakdown"; "i still wait for breakout 2 min bar high to confirm me back side"; "set alert at 11.60 area for bouncy ball opp if it can form bouncy ball a few bar there"; "set alert and wait, until it bouncy ball 4.25 breakdown"; "set alert waiting for daily bar turn where is 32.50"; "if pony open drop, and bouncy ball near day 1 low ... then i will consider short the breakdown"; "set alert 5.09"; "if it really breakout, then i long"; "等佢form lower high" (wait for it to form a lower high); "waiting vol bar x2". When a stock moves against his plan he sets an alert and leaves it ("this also my style"). He states the general form as "just if xxx, then xxx" and "you should know what situation is the best you are waiting for".
- **Type:** practice
- **Classification:** OBSERVED · **Confidence:** HIGH — 31 documented waits in Table 1 (2024-08 to 2025-10), consistent in form; one live-room message (2025-09-24) and a screenshot of the 09:29 SMMT plan (posted after the session) show the plan form at decision time.
- **Applies when:** any setup whose trigger has not printed; **Does not apply / limits:** the alert only helps if he is at the screen (SMMT, PLUG: KR-0819); waits fail when the condition never forms (SERV, ARBE)
- **Evidence:** EV-R-20240826-007-a, EV-R-20241119-008-a, EV-R-20250312-002-a, EV-R-20250416-009-a, EV-R-20250426-020-a, EV-R-20250429-007-a, EV-R-20250607-008-a, EV-R-20250611-004-a, EV-R-20250814-025-a, EV-S-20250924-011-a, EV-R-20251016-008-a, EV-R-20250508-004-a, EV-R-20250624-025-a, EV-R-20250624-027-a
- **Counterexamples / exceptions:** EV-R-20251016-014-a (CRML: the alert fired and he chased anyway); EV-R-20250426-026-a (SMMT: alert set, stock not monitored, move missed).
- **Support timing:** decision-time accounts 11, after the fact 3, posted live 1, on 13 dates · **Period:** 2024-08-23 to 2025-10-15
- **Related:** KR-0813, KR-0121, KR-0713

### KR-0715 · Opening minutes and time of day: no sit-out rule, but stated conditions
- **Statement:** No statement tells Oliver to sit out the first minutes of the session; he plans opening-drive and opening-range trades. The conditions he gives are specific: the room's 1-minute bar-high break at the open "need the first 1 min bar is range bar or red bar"; "this open too crowded, very tough to have this capi"; on a late NYSE open in a wide-spread stock a bid/ask standoff comes first and he acts when one side breaks. Later in the day he usually sizes down after about 10:30-10:40 (KR-0621), yet he notes that the breakouts he studied form "多數都係10:30 後" (mostly after 10:30) and that daily-setup names "隨時任何一個時間點突破" (break out at any time), so stopping early is a main source of misses (KR-0819).
- **Type:** context-dependent
- **Classification:** INFERRED · **Confidence:** LOW — the absence of a sit-out rule is an inference from searches; each positive condition is a single statement.
- **Applies when:** decisions at the open and after about 10:30; **Does not apply / limits:** the rule "I dont feel comfortable to trade 1st 2min bar yet" is a student's (EV-S-20250115-010-p), not Oliver's
- **Evidence:** EV-R-20250912-014-a, EV-R-20250722-014-a, EV-R-20250226-023-a, EV-R-20250520-016-a, EV-R-20250507-032-a, EV-R-20250506-023-a, EV-R-20250219-015-a
- **Counterexamples / exceptions:** EV-R-20241106-013-a (he lost 500 USD in the choppy area right after the open before the winning MQ short).
- **Support timing:** decision-time accounts 0, after the fact 7, posted live 0, on 7 dates · **Period:** 2025-02-18 to 2025-09-11
- **Related:** KR-0123, KR-0621, KR-0818, KR-0819

**D. Personal conditions**

### KR-0716 · Personal reasons he gives for not trading
- **Statement:** The personal no-trade reasons Oliver states are few: being out all day ("i think both trades are more like capitulation trade / then i take rest / because this day, I go out all day and don't want to trade"), tiredness (KR-0817), a loss cap or drawdown (KR-0625), and having switched the machine off. A loss is not given as a reason to stop entirely; after two losing days his premarket note was "I don't need to make money ... follow my system and execute" (KR-0820, KR-0812). He counts most absences as costs: the review that records the rest names "113 bouncy ball that I missed" and "my problem is : Im too lazy ! if i stay in the game.. actually may be 7k 8k day".
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — the out-all-day statement is one date (original opened); the other conditions are documented with their own evidence in Psychology.md and Risk_Management.md.
- **Applies when:** schedule or personal state limits attention; **Does not apply / limits:** the only explicit no-trade day (2024-09-04) has an unclear reason fragment ("唔係香港"), so it is not counted as a personal reason
- **Evidence:** EV-R-20250131-030-a, EV-R-20250131-028-a, EV-R-20250131-038-a, EV-R-20240905-001-a, EV-R-20241002-009-b, EV-R-20250522-027-a, EV-R-20250307-004-a
- **Counterexamples / exceptions:** EV-R-20241116-001-a (he stopped after 1.1k because "我唔想炒" (I didn't want to trade) and called that behaviour ‘really unacceptable’, a personal stop he rejects).
- **Support timing:** decision-time accounts 1, after the fact 6, posted live 0, on 5 dates · **Period:** 2024-09-04 to 2025-05-21
- **Related:** KR-0817, KR-0819, KR-0820, KR-0625, KR-0810, KR-0812

**E. Passes and misses**

### KR-0717 · A pass names the missing condition and survives the outcome
- **Statement:** Oliver's documented passes cite a specific missing condition, and he keeps the pass after the stock moves. PSKY: ‘for me, psky never capitulation / price 沒有super big green (no super-big green bars) / vol 亦都沒有x2x3 (volume did not go x2 or x3) / so I didn't short any capitulation’, while the stock rose from about 13.7 at noon to about 17.5 by 13:10 (IMG-cb304b3e2e81, my reading). OPEN: "I still don't think short is a good decision now" during a three-leg push from about 2.6 to above 4.2 (IMG-962a06adf297), and the later crush was "for me impossible to catch". FMC: no long "until it make right side of V". PONY: not back side. JOBY: neither a gap-down nor a daily over-extended uptrend. On PSKY and OPEN he later traded the stock on a different trigger. The decision is graded against his setup conditions, not the result.
- **Type:** discretionary judgement (decision-quality standard)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — five of the seven `rejected` trade records, five dates, all post-session reviews; the PSKY and OPEN charts confirm that the stocks moved further after the pass (their status lines also leak the later pullback: 15.46 at 13:38 and 3.89 at 12:12).
- **Applies when:** reviewing passes; **Does not apply / limits:** rejections written after the session may be shaped by hindsight (as noted for KR-0235)
- **Evidence:** EV-R-20250814-015-a, EV-R-20250814-016-a, EV-R-20250814-018-a, EV-R-20250814-029-a, EV-R-20250722-010-a, EV-R-20250722-016-a, EV-R-20251031-006-a, EV-R-20250429-004-a, EV-S-20251001-006-a · **Charts:** IMG-cb304b3e2e81, IMG-962a06adf297, IMG-a5b49eeb714f, IMG-d67303bc8a6e
- **Counterexamples / exceptions:** EV-R-20241205-022-a (MVST: a pass he later judged wrong on his own criteria, "I mis think the EV.. i think this thing no way to turn back", with the lesson to weigh daily extension and volume capitulation together); EV-R-20240909-015-a (MCRB: the news-based pass reversed for next time). Rejected records: TRD-20250813-PSKY-02, TRD-20250721-OPEN-02, TRD-20251030-FMC-01, TRD-20250428-PONY-01, TRD-20250930-JOBY-01.
- **Support timing:** decision-time accounts 2, after the fact 7, posted live 1, on 5 dates · **Period:** 2025-04-28 to 2025-10-30
- **Related:** KR-0235, KR-0825, KR-0713, KR-0709

### KR-0718 · Other traders' trades and out-of-playbook moves are noted, not followed
- **Statement:** Trades that others take, or that sit outside his playbook, are logged as notes rather than chased: the room went long NIO at the open, "i didn't follow, because i m watching rzlv"; on QBTS and RGTI "they only risk little and reward huge / I didn't take this, just as a notes.."; KDP "this trade i didn't take"; ORCL daily over-extended "(this is outside my playbook, But Im building it into my playbook, I'm fine to miss or lose this one ...)"; DRUG "I don't mind miss this opp ... this really out of my playbook".
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — five dates (2024-09-13 to 2025-09-17), all reviews; NIO and QBTS/RGTI originals opened.
- **Applies when:** room calls and patterns outside his current playbook; **Does not apply / limits:** he later adds some of these to his playbook (daily setups, low-float breakouts), so "outside" moves over time (KR-0805)
- **Evidence:** EV-R-20250912-017-a, EV-R-20250918-008-a, EV-R-20250828-006-a, EV-R-20240914-007-a, EV-R-20241016-035-a
- **Counterexamples / exceptions:** EV-R-20241023-015-a (OKLO: "I saw lance did so many time like this ... my problem is I already give up watching this ticker"; a pattern seen in others' trading counted as his own miss).
- **Support timing:** decision-time accounts 0, after the fact 5, posted live 0, on 5 dates · **Period:** 2024-09-13 to 2025-09-17
- **Related:** KR-0805, KR-0237

### KR-0719 · How misses are handled: graded, kept as cases, accepted or criticised by cause
- **Statement:** Oliver lists missed trades in his reviews, often as the day's best opportunity, and keeps them as reference cases ("But this missed trade will become my database"). His tone depends on the cause: "never mind" when he could not have caught it within his rules (FLYW "I playback, i love flyw capitulation long / but i missed / never mind"; SERV "i don't mind if i wont chase"), and harsh criticism when he was absent, lazy or satisfied ("why I missed, because im lazy"; "呢D 行為真係好唔要得", this behaviour is really unacceptable). Missed daily setups were framed as upside: "如果一個月入面, 有5條咁既額外setup 做到已經非常bonus" (if I can catch five such extra setups a month, that is already a big bonus). Some misses are replayed in a simulator at realistic size (ELBM) or turned into tool changes (KR-0238). Of 656 trade records, 95 are `missed`; 45 of those 95 record no cause, and where a cause is recorded, not being at the screen or not watching the stock is the most common (Table 2).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — statements on 8 dates; the cause grouping in Table 2 is the researcher's reading of extracted records, not Oliver's own count.
- **Applies when:** post-session review; **Does not apply / limits:** the acceptance boundary is KR-0805; reviews choose which misses to show, so unreviewed misses are UNKNOWN
- **Evidence:** EV-R-20240909-014-a, EV-R-20250227-019-a, EV-R-20250218-012-a, EV-R-20250506-008-a, EV-R-20241116-001-a, EV-R-20240926-020-a, EV-R-20250131-038-a, EV-R-20251015-028-a
- **Counterexamples / exceptions:** none found of a reviewed miss left without comment; searched missed-trade records for empty lesson and mistake fields with no accompanying remark (the 2025-06-20 and 2025-06-24 lists of missed names carry labels only).
- **Support timing:** decision-time accounts 0, after the fact 8, posted live 0, on 8 dates · **Period:** 2024-09-06 to 2025-10-14
- **Related:** KR-0805, KR-0819, KR-0822, KR-0238

### KR-0720 · After a miss, wait for the next structure on the same stock
- **Statement:** When the first move is missed, the documented answer is the next defined setup on the same stock, not a late chase: "即使missed $2 / 可以上去range 底or breakout range 時long" (even if you missed $2, you can go long at the range bottom or the range breakout, TVGN); "even if you missed 0.95, 1, ... it form another easy flat top 1.05" (WOLF); "I miss the opening drive ... but i keep watching it, over extended, and give you x2 vol bar ... this is what i really want to play long" (RR); after refusing to chase NFE at 2.5 he "一直捕 2.56 breakout long" (kept stalking the 2.56 breakout long), which gave "almost 80% pnl"; on daily over-extended names, wait for the first bounce and short the first lower high (RR, DVLT); "if something still high vol and stay near low, don't give up" (GME).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — six dates (2024-10-23 to 2025-10-07); taken trades on NFE (2025-05-15) and RR (2025-09-24) show the behaviour, but all items were posted after the session; TVGN, WOLF, NFE and GME originals opened.
- **Applies when:** a planned or visible move was missed and the stock is still in play with volume; **Does not apply / limits:** it does not license an entry without a trigger; the stock must keep volume and structure
- **Evidence:** EV-R-20241024-021-a, EV-R-20250522-032-a, EV-R-20250925-004-a, EV-R-20250516-018-a, EV-R-20250516-021-a, EV-R-20250516-026-a, EV-R-20251008-050-a, EV-R-20250613-002-a
- **Counterexamples / exceptions:** EV-R-20251016-014-a (CRML: after the move he chased instead and called it a very bad FOMO trade).
- **Support timing:** decision-time accounts 0, after the fact 8, posted live 0, on 6 dates · **Period:** 2024-10-23 to 2025-10-07
- **Related:** KR-0803, KR-0629, KR-0712

### Table 1 · Documented waits

Each row is a decision to hold off until a named event. Column 4 quotes what Oliver says he was waiting for, which is the information he had at the decision point; most rows come from post-session reviews that describe that point. Column 6 is after-the-fact information (his later words, execution screenshots or chart records) and is not used to grade the decision. Rows were selected from evidence tagged `waiting` and from the trade records; the table is not exhaustive and its tally is not a success rate.

| # | Trading date | Ticker | What he was waiting for (his words; decision-time information) | How it ended | What happened next (after the fact) | Evidence | Trade record |
|---|---|---|---|---|---|---|---|
| 1 | 2024-08-23 | IQ | "I alert 2.50 for Second day Breakdown , Trend continuation" | Not documented (he calls the short easy; the record's status is unclear) | Small bounce at 2.50 at the open, then long red bars to about 2.31 by about 09:46 (chart record) | EV-R-20240826-007-a, EV-R-20240826-009-a, EV-R-20240826-011-a | TRD-20240823-IQ-01 |
| 2 | 2024-08-26 | PDD | "去到呢D 低點, 我無乜興趣再不斷short ... 所以我一直等反彈機會" (at these lows I have little interest in shorting again ... so I kept waiting for a bounce) | Traded on the awaited trigger (long) | Long at a small base on the 10 EMA near about 98, out about 100-101; the day's "main profit", with luck rated at about half | EV-R-20240827-004-a, EV-R-20240827-008-a, EV-R-20240827-009-a | TRD-20240826-PDD-01 |
| 3 | 2024-09-24 | DJT | "actually I wait so long for DJT breakout 13.00" | Not documented | Not stated | EV-R-20240925-015-a | TRD-20240924-DJT-01 |
| 4 | 2024-10-21 | WULF | "等short 佢又唔夠capitulate ... 所以我都係到等同望" (to short it, it was not capitulating enough ... so I just waited and watched) | Traded on a different trigger (very small test short) | A very small short at the top consolidation (about 5.83-5.88), ‘not his usual approach’, out about 5.6 | EV-R-20241022-020-a, EV-R-20241022-030-a, EV-R-20241022-032-a | TRD-20241021-WULF-01 |
| 5 | 2024-11-07 | APPS | "諗住打2 min bar high" (planned to play the 2-minute bar high) after a range of over an hour | Traded on the awaited trigger | He finished at about 2:30 a.m. HKT; APPS result "another 330USD"; he judged trading that late not worth the lost sleep | EV-R-20241108-016-a, EV-R-20241108-019-a | TRD-20241107-APPS-01 |
| 6 | 2024-11-18 | OKLO | "i still wait for breakout 2 min bar high to confirm me back side" | Traded on the awaited trigger (long) | Long on the 18.20 break (average about 18.21), stop at the 1-minute bar low; price later reached about 21.2 after his exits (chart record) | EV-R-20241119-008-a, EV-R-20241119-012-a, EV-R-20241119-014-a | TRD-20241118-OKLO-01 |
| 7 | 2025-01-08 | ARBE | "i wait for the capi long", after finding it already broken down and over-extended | Missed | Bounce to about 3.52 on his chart; not traded | EV-R-20250109-029-a | TRD-20250108-ARBE-01 |
| 8 | 2025-01-29 | ASTS | "when my alert show me like this / no point for me to chase short in over extended trend" | Traded on a different trigger (capitulation long) | "I like this vol capi": long the capitulation, target reached at the falling EMA (about 18.65) | EV-R-20250130-036-a, EV-R-20250130-038-a, EV-R-20250130-041-a | TRD-20250129-ASTS-01 |
| 9 | 2025-02-14 | SERV | "i want it form bouncy ball, hold 2-4 min near 14 / then breakdown 14 I will short" | Missed (accepted) | It broke 14 without the bouncy ball: "i don't mind if i wont chase and the stock keep going". Most of his SERV profit that day came from a long on the 13.30 break | EV-R-20250218-006-a, EV-R-20250218-012-a, EV-R-20250218-018-a | TRD-20250214-SERV-01 |
| 10 | 2025-03-11 | ASAN | "set alert at 11.60 area for bouncy ball opp if it can form bouncy ball a few bar there" | Not documented (re-planned) | Opened to 12.73 and fell back to just above 11.6; he then saw little chance of a real breakdown and looked for a capitulation bounce at the premarket low with daily support | EV-R-20250312-002-a, EV-R-20250312-005-a, EV-R-20250312-006-a | TRD-20250311-ASAN-01 |
| 11 | 2025-04-01 | CORT | "very patient to wait ... because this stock with crazy spread" (a capitulation alert) | Traded on the awaited trigger (long) | Bought the turn after a failed break of the prior 2-minute bar low; "luckily bounce very well" | EV-R-20250402-008-a, EV-R-20250402-018-a | TRD-20250401-CORT-01 |
| 12 | 2025-04-15 | APLD | "the move from 4.90 to 4.25, already super over extended for me / i need it bouncy / so set alert and wait , until it bouncy ball 4.25 breakdown" | Not documented (he calls the second play "simple and easy"; the record's status is unclear) | The break back under 4.25 at about 10:00 was the short; the stock fell to about 3.75 by about 10:22 (chart). An earlier APLD short that day lost | EV-R-20250416-009-a, EV-R-20250416-014-a, EV-R-20250416-016-a | TRD-20250415-APLD-01, TRD-20250415-APLD-02 |
| 13 | 2025-04-25 | SMMT | "smmt is super over extended / but today no gap up / so that i won't mon smmt at open / i just set alert waiting for daily bar turn where is 32.50" | Missed (not watching) | Broke down at about 11:33 to about 25.3; "if i watch this stock, the entry may be 33, 32.5, 30 ... what a miss" | EV-R-20250426-020-a, EV-R-20250426-026-a | TRD-20250425-SMMT-01 |
| 14 | 2025-04-28 | PONY | "if pony open drop, and bouncy ball near day 1 low ... then i will consider short the breakdown" (still "not back side") | Passed (the condition never formed) | Opened, made a higher low and broke premarket resistance and the opening range; ran to about 8.6 (chart record) | EV-R-20250429-004-a, EV-R-20250429-007-a, EV-R-20250429-013-a | TRD-20250428-PONY-01 |
| 15 | 2025-05-07 | PONY | "i still setting alert for pony follow through ... 14.4 is the prior day high" | Traded on the awaited trigger (long) | Bought the 14.40 and 14.80 breaks; a seller held 15.00 and he flipped to short | EV-R-20250508-004-a, EV-R-20250508-008-a, EV-R-20250508-020-a | TRD-20250507-PONY-01 |
| 16 | 2025-05-14 | CTMX | "wait for 3 possible outcome" (opening drive up that fails, opening-range breakdown, opening drive down) | Not documented | Fast opening drive down to about 2.0 (chart record) | EV-R-20250515-004-a, EV-R-20250515-005-a, EV-R-20250515-008-a | TRD-20250514-CTMX-01 |
| 17 | 2025-05-15 | NFE | "我真係唔想再2.5 追short / 所以我一直捕 2.56 breakout long" (I really did not want to chase the short again at 2.5, so I kept stalking the 2.56 breakout long) | Traded on the awaited trigger (long) | Full size, half held into a halt, all sold at 2.72; "almost 80% pnl come from this bounce" | EV-R-20250516-018-a, EV-R-20250516-021-a, EV-R-20250516-024-a, EV-R-20250516-026-a | TRD-20250515-NFE-02 |
| 18 | 2025-06-06 | RXRX | "然後pullback 落返黎, 我就set alert 5.09" (then it pulled back and I set an alert at 5.09) | Traded on the awaited trigger (long) | The alert hit at 10:54; long on the 5.10 break (two buys of 2,400), sold about 5.37-5.42 (his execution table) | EV-R-20250607-008-a, EV-R-20250607-009-a, EV-R-20250607-010-a, EV-R-20250607-012-a | TRD-20250606-RXRX-01 |
| 19 | 2025-06-10 | UNCY | "if it really breakout, then i long" | Traded on the awaited trigger (long) | Took the opening-range breakout and sold on the spike bar; the stock continued to about 0.72-0.73 (chart record) | EV-R-20250611-004-a, EV-R-20250611-007-a, EV-R-20250611-008-a | TRD-20250610-UNCY-01 |
| 20 | 2025-06-24 | WOLF | "and wait to see what happen next" | Traded on the awaited trigger (long) | No price rejection; his largest size on the 0.66 break; run to about 0.72 (chart record) | EV-R-20250625-010-a, EV-R-20250625-012-a, EV-R-20250625-013-a | TRD-20250624-WOLF-01 |
| 21 | 2025-07-15 | CAN | "drop to 0.90, i wait if there is a buyer to hold ... but none, then breakdown" | Traded on a different trigger (dip buy into the stop-run) | Bought heavy size into the stop-run wick below 0.90; about 1.5k, "almost all my profit" | EV-R-20250716-009-a, EV-R-20250716-018-a, EV-R-20250716-020-a | TRD-20250715-CAN-01 |
| 22 | 2025-07-16 | RGTI | "no clear consolidation at high, no chance for me to setup breakout trade (i need bouncy ball breakout long ideally )" | Missed | Three small bars held just above the broken 15.37 day high; his review names a long within that range as the trade | EV-R-20250717-027-a, EV-R-20250717-029-a | TRD-20250716-RGTI-01 |
| 23 | 2025-07-21 | OPEN | "now, i can wait if it can really capitulate, then this would A+ for me / that being said, 2x vol spike, 2x bar spike" | Traded on a different trigger (passed the push short, later short) | Peak about 4.40, then a crush on heavy volume he calls "for me impossible to catch"; he won 2k on a short that day and says it "can be easily 5k or 10k" | EV-R-20250722-012-a, EV-R-20250722-013-a, EV-R-20250722-016-a | TRD-20250721-OPEN-02, TRD-20250721-OPEN-01 |
| 24 | 2025-08-13 | PSKY | "等佢form lower high" (wait for it to form a lower high), after rejecting a capitulation short | Traded on the awaited trigger (plan B: breakdown after the lower high) | He shorted the break of the prior bar low at the EMA10 after the top rather than the lower-high resistance; a stated win ("if second short can hold, that would be 35k") | EV-R-20250814-025-a, EV-R-20250814-026-a, EV-R-20250814-029-a | TRD-20250813-PSKY-03 |
| 25 | 2025-09-24 | ASST, NRGV | "now im waiting asst nrgv to capi / waiting vol bar x2 / then i will find spot to long" (live room, 10:08 ET) | Not documented | No later message shows whether either set up | EV-S-20250924-011-a | TRD-20250924-ASST-01 |
| 26 | 2025-09-24 | RR | "I miss the opening drive ... but i keep watching it, over extended, and give you x2 vol bar ... this is what i really want to play long" | Traded on the awaited trigger (long) | Long on the volume x2 bar with a target near the EMAs; ‘every time a big vol x2 bar prints, price goes back to the EMA’ (summary of his chart notes) | EV-R-20250925-004-a, EV-R-20250925-008-a, EV-R-20250925-011-a | TRD-20250924-RR-01 |
| 27 | 2025-09-25 | CAN | "if today small range bar can close higher ... then day 3 break ... then would be the same case" | Not documented | Not stated | EV-R-20250926-028-a | TRD-20250925-CAN-01 |
| 28 | 2025-09-26 | LAC | "LAC Daily over extended upmove, wait opp to short" | Not documented | Waterfall from about 7.48 to about 6.40 by about 10:58 (chart record); no trade stated | EV-R-20250928-002-a, EV-R-20250928-004-a | TRD-20250926-LAC-01 |
| 29 | 2025-09-29 | BYND | "之後升到1.6 有D over extended, wait pullback, 落返去2min bar low, 而且呢個位係MA ... 岩岩好打個dip buy" (a bit over-extended at 1.6, wait for the pullback to the 2-minute bar low at the MA: just right for a dip buy) | Traded on the awaited trigger (long) | Dip buy, then a long on the day-high break where he ‘chased 1.87’ instead of the "perfect spot" 1.85 and so had less size; the stock ran to about 2.2 (chart record) | EV-R-20250930-012-a, EV-R-20250930-015-a, EV-R-20250930-016-a | TRD-20250929-BYND-01, TRD-20250929-BYND-03 |
| 30 | 2025-10-15 | CRML | "I set alert at 26.5 for later watch (no time to keep watching it if stay above 28) ... this also my style" | Broke the wait (chased the drop) | The alert fired within seconds; he chased near 26 and calls it ‘a very bad FOMO trade’; the record marks a loss | EV-R-20251016-008-a, EV-R-20251016-012-a, EV-R-20251016-014-a | TRD-20251015-CRML-01 |
| 31 | 2025-10-15 | ELBM | "ELBM, waiting for the capi long" | Traded on the awaited trigger (three longs) | The first two longs were small rewards; price made lower lows to about 2.76 before the real turn, which he exited early | EV-R-20251016-051-a, EV-R-20251016-054-a, EV-R-20251016-065-a | TRD-20251015-ELBM-01, TRD-20251015-ELBM-03 |

Tally of the 31 rows: traded on the awaited trigger 13; traded on a different trigger 4; missed 4; passed because the condition never formed 1; broke the wait and chased 1; no documented end 8. Reviews choose what to show, so waits that came to nothing are probably under-represented.

### Table 2 · Why trades were missed

95 of the 656 trade records have status `missed`. The grouping below is the researcher's, based on the cause written in each record and the cited messages; 45 records give no cause, and a record can show more than one cause. Only the ‘not at the screen’ group was counted record by record. Missed trades by setup, with decision-time information and outcomes, are tabled in section 23 of the setup entries: [ANTI](Setups/SET-ANTI.md#23-missed-opportunities), [BOUNCE-SHORT](Setups/SET-BOUNCE-SHORT.md#23-missed-opportunities), [BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md#23-missed-opportunities), [BOUNCY-BALL-LONG](Setups/SET-BOUNCY-BALL-LONG.md#23-missed-opportunities), [BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md#23-missed-opportunities), [CAPITULATION](Setups/SET-CAPITULATION.md#23-missed-opportunities), [CAPITULATION-LONG](Setups/SET-CAPITULATION-LONG.md#23-missed-opportunities), [CAPITULATION-SHORT](Setups/SET-CAPITULATION-SHORT.md#23-missed-opportunities), [DAILY-OVEREXTENDED-TURN](Setups/SET-DAILY-OVEREXTENDED-TURN.md#23-missed-opportunities).

| Cause (researcher grouping) | Examples (trading date, ticker) | Oliver's words | How he treats it | Evidence | Principles |
|---|---|---|---|---|---|
| Not at the screen (switched off or stopped early); 9 records on 8 dates | 2024-08-21 RILY (TRD-20240821-RILY-01); 2024-09-12 PDD (TRD-20240912-PDD-02); 2024-10-01 NIO (TRD-20241001-NIO-01); 2024-10-14 TIGR and DJT (TRD-20241014-TIGR-01, TRD-20241014-DJT-01); 2025-01-30 UPS (TRD-20250130-UPS-03); 2025-05-21 WOLF (TRD-20250521-WOLF-03); 2025-06-12 GME (TRD-20250612-GME-01); 2025-10-07 PLUG (TRD-20251007-PLUG-01) | "呢個trade 我熄左機無炒到" (I had switched the machine off and did not trade this one); "missed because I turn off my computer already" | Criticised; lesson "don't give up" on names still near the low with volume | EV-R-20241002-009-b, EV-R-20241015-002-a, EV-R-20250613-001-a, EV-R-20251008-057-a, EV-R-20250131-038-a | KR-0716, KR-0819; CON-060 |
| Not watching the stock, not on the list, or slow to switch | 2024-10-22 OKLO (TRD-20241022-OKLO-01); 2025-04-25 SMMT (TRD-20250425-SMMT-01); 2025-05-06 PONY (TRD-20250506-PONY-01); 2025-08-28 OTLK (TRD-20250828-OTLK-01); 2025-10-22 BYND (TRD-20251022-BYND-01); 2025-10-23 TNGX (TRD-20251023-TNGX-01) | "my problem is I already give up watching this ticker"; "normally i only focus day 1 or day 2"; "如果我只炒頭一個鐘, 好大機率會miss" (if I only trade the first hour I will very likely miss); "Im still too slow to change stock"; "if I can listen the trade idea early" | Criticised; led to watchlist, alert and scan changes | EV-R-20241023-015-a, EV-R-20250426-026-a, EV-R-20250507-024-a, EV-R-20250507-032-a, EV-R-20250829-004-a, EV-R-20251023-032-a | KR-0238, KR-0227, KR-0719 |
| Waited for a condition that never formed | 2025-01-08 ARBE (TRD-20250108-ARBE-01); 2025-02-14 SERV (TRD-20250214-SERV-01); 2025-07-16 RGTI (TRD-20250716-RGTI-01) | "i missed because it did'nt do any bouncy ball"; "i don't mind if i wont chase and the stock keep going" | Accepted | EV-R-20250109-029-a, EV-R-20250218-012-a, EV-R-20250717-029-a | KR-0712, KR-0713; CON-181 |
| Execution friction: hesitation, fills, display, lag | 2024-11-04 VKTX (TRD-20241104-VKTX-01); 2024-11-13 ZI (TRD-20241113-ZI-02); 2024-12-17 TNYA (TRD-20241217-TNYA-01); 2025-02-21 ABR (TRD-20250221-ABR-01); 2025-07-17 NAK (TRD-20250717-NAK-02) | "睇多兩眼慢左就miss 左" (look twice, too slow, and it is missed); NAK: only a few seconds to buy at 1.00, and hesitation over unknown news | Mixed: preparation lessons (news service, display settings, platform checks) | EV-R-20241105-006-a, EV-R-20241114-029-a, EV-R-20250222-009-a, EV-R-20250718-031-a, EV-R-20250718-043-a | KR-0811, KR-0623 |
| Directional bias or a misjudged EV | 2024-10-23 VRT (TRD-20241023-VRT-01); 2024-11-14 NU (TRD-20241114-NU-01, TRD-20241114-NU-04); 2024-12-04 MVST (TRD-20241204-MVST-01); 2025-10-14 BURU (TRD-20251014-BURU-03) | "I mis think the EV.. i think this thing no way to turn back"; on BURU, they thought long rather than short | Criticised, with a lesson | EV-R-20241024-012-a, EV-R-20241115-013-a, EV-R-20241205-022-a, EV-R-20251015-047-a | KR-0816, KR-0717 |
| Tradability (broker or SSR) | 2024-10-14 TIGR (TRD-20241014-TIGR-01); 2025-07-21 OP (TRD-20250721-OP-01); 2025-09-02 ALTS (TRD-20250902-ALTS-02); 2025-10-08 YYAI | "TD not allow to short"; "i give up because Charles schwab ban"; "impossible to fill due to SSR mode" | Accepted as a constraint; the chart grade is kept | EV-R-20241015-004-a, EV-R-20250722-034-a, EV-R-20250903-009-a, EV-R-20251010-054-a | KR-0706, KR-0209 |
| Outside the playbook at the time | 2024-09-13 ORCL; 2024-10-15 DRUG (TRD-20241015-DRUG-01); 2024-10-22 OKLO; 2025-05-05 CEP, PONY, TSLA daily setups | "I'm fine to miss or lose this one, because I still lack of this skill set"; "good but outside my normal easy money playbook"; five extra daily setups a month would be "非常bonus" (a big bonus) | Accepted | EV-R-20240914-007-a, EV-R-20241016-035-a, EV-R-20241023-011-a, EV-R-20250506-008-a | KR-0805, KR-0718 |
| Satisfaction or distraction | 2024-09-06 APLD (TRD-20240906-APLD-02); 2024-11-15 NU (TRD-20241115-NU-01); 2025-07-09 PLUG (TRD-20250709-PLUG-01) | "Because Im too exited.. then take the short profit, then talk in discord"; stopped because "1.1k 賺夠" (1.1k was enough); "i missed that break while playing tlry" | Criticised | EV-R-20240909-013-b, EV-R-20241116-001-a, EV-R-20250710-030-a | KR-0810, KR-0819 |
| News fear | 2024-09-06 MCRB (TRD-20240906-MCRB-01) | "I scared to trade capitulation with news" | Reversed for next time ("next time I will still do it") | EV-R-20240909-013-b, EV-R-20240909-015-a | KR-0710; CON-120 |
| No cause recorded: 45 of 95 records | e.g. the 2025-06-20 list (GNS, NCNA, OPEN, PCSA, WOLF), the 2025-06-24 list (NKTR, NU), and RGTI and QBTS on 2025-09-17 | labels only, posted as the day's missed opportunities | UNKNOWN | EV-R-20250621-008-a, EV-R-20250625-024-a | KR-0719 |

Reading across the groups: the misses he accepts are those where his own rule said wait, the move required a chase, or the setup was outside his playbook at the time; the misses he criticises are those caused by absence, inattention, satisfaction or bias (the boundary is KR-0805 in Psychology.md). A miss caused by a broker restriction is treated as a constraint, not a mistake.

### Table 3 · Disqualifier quick reference

A compact map of the conditions above to their documented effect. "Veto" means the trade is off; "wait" means the setup may still come; "downgrade" means smaller size, a lower grade or a lower loss cap.

| Condition | Effect on the decision | Setup entries that state it (section 18) | Principles |
|---|---|---|---|
| Thin day: no in-play names, no news, no good daily chart | Downgrade: smaller size, a lower day loss cap, wait for intraday alerts | all setups | KR-0700; KR-0620, KR-0617 |
| Dull period of days or weeks (no news, pre-earnings) | Downgrade or step away; swing focus with a ~200 USD day cap (November 2025) | all setups | KR-0701; KR-0821 |
| Scheduled market-wide event | Downgrade ("be safe"); wait for the news before trading the reaction | - | KR-0702 |
| Strong one-sided regime | Veto for the opposite-direction pattern | [BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md#18-disqualifying-conditions) (short form), [BOUNCE-SHORT](Setups/SET-BOUNCE-SHORT.md#18-disqualifying-conditions), [BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md#18-disqualifying-conditions) | KR-0703 |
| Holiday, half day, macro release, market-wide low volume | UNKNOWN: no documented rule | - | KR-0704 |
| Choppy level or "chok" bars | Veto at that level; small-size range scalps only | [BOUNCY-BALL-LONG](Setups/SET-BOUNCY-BALL-LONG.md#18-disqualifying-conditions), [BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md#18-disqualifying-conditions) | KR-0705 |
| Cannot short, SSR fills, broker ban | Veto (the chart grade is kept) | [BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md#18-disqualifying-conditions), [BOUNCY-BALL-LONG](Setups/SET-BOUNCY-BALL-LONG.md#18-disqualifying-conditions) (sub-$1 ban) | KR-0706; KR-0209 |
| Wide spread, heavy slippage | Wait, small size, no chase; veto under platform lag | - | KR-0707; KR-0602, KR-0623 |
| "No man land", no spot to act on | Wait at alerts or drop the name | - | KR-0708; KR-0203, KR-0801 |
| Wrong side of the daily chart | Veto: the setup is not looked for | [BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md#18-disqualifying-conditions), [BOUNCY-BALL-SHORT](Setups/SET-BOUNCY-BALL-SHORT.md#18-disqualifying-conditions), [BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md#18-disqualifying-conditions), [DAILY-OVEREXTENDED-TURN](Setups/SET-DAILY-OVEREXTENDED-TURN.md#18-disqualifying-conditions), [CAPITULATION](Setups/SET-CAPITULATION.md#18-disqualifying-conditions) | KR-0709 |
| News behind a capitulation; an offering price; fresh bad news on a downtrend | Veto, or cap the target at the offering price | [CAPITULATION](Setups/SET-CAPITULATION.md#18-disqualifying-conditions), [CAPITULATION-LONG](Setups/SET-CAPITULATION-LONG.md#18-disqualifying-conditions), [CAPITULATION-SHORT](Setups/SET-CAPITULATION-SHORT.md#18-disqualifying-conditions) | KR-0710; KR-0212, KR-0216 |
| Not in play | Downgrade to a "grade C scalp" | [BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md#18-disqualifying-conditions) | KR-0711; KR-0203 |
| Too late: after the flush, Day 3, gap to target, no bounce | Veto the chase; wait for the next structure | [BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md#18-disqualifying-conditions), [ANTI](Setups/SET-ANTI.md#18-disqualifying-conditions), [DAILY-OVEREXTENDED-TURN](Setups/SET-DAILY-OVEREXTENDED-TURN.md#18-disqualifying-conditions), [BOUNCE-SHORT](Setups/SET-BOUNCE-SHORT.md#18-disqualifying-conditions) | KR-0712, KR-0720; KR-0803 |
| Too early: no price x2 and volume x2, above VWAP, prior daily bar low intact, steady fall | Wait | [CAPITULATION](Setups/SET-CAPITULATION.md#18-disqualifying-conditions), [CAPITULATION-SHORT](Setups/SET-CAPITULATION-SHORT.md#18-disqualifying-conditions), [CAPITULATION-LONG](Setups/SET-CAPITULATION-LONG.md#18-disqualifying-conditions), [DAILY-OVEREXTENDED-TURN](Setups/SET-DAILY-OVEREXTENDED-TURN.md#18-disqualifying-conditions) | KR-0713 |
| Personal: out all day, tired, at the loss cap | Stop or rest; regretted when the opportunity followed | - | KR-0716; KR-0817, KR-0625 |

## Contradictions

Three contradictions are recorded here. Related ones recorded elsewhere: CON-040 and CON-060 (how long to trade) in [Risk_Management.md](Risk_Management.md) and [Psychology.md](Psychology.md); CON-061 (no chase versus a planned chase) in Psychology.md; CON-101 (breakdowns on gap-down names) in [Market_Context.md](Market_Context.md); CON-120 (capitulation with news) in [Stock_Selection.md](Stock_Selection.md); CON-202 (strict versus relative volume x2) in [SET-CAPITULATION.md](Setups/SET-CAPITULATION.md).

### CON-180 · Thin days: ‘be patient, protect’ versus ‘look around and trade something’
- **Position A:** wait and protect. "size down and wait ... nothing special today" (2024-11-19, EV-R-20241120-010-a); "If nothing news really standout, then we should be patient and wait for another good period" (2025-06-25, EV-R-20250626-007-a); "be patient / monday without news, without good daily, not a day to be aggressive / protect protect protect" (2025-10-27, EV-R-20251028-001-a); "just wait the easy money come to my face" (2025-11-10, EV-R-20251111-017-a).
- **Position B:** search and trade. "I didn't find any good opp. I only keep scalping JD" (2024-08-21, EV-R-20240822-004-a; the next line reads "my work is if I can spot breakeven point. I go for it"); "無野做 玩下咁既意思" (nothing to do, just playing) (2024-11-07, EV-R-20241108-022-a); "周圍搵野炒" (looked around for something to trade) (2024-12-10, EV-R-20241212-002-a); "i just wait for trade idea, keep changing stock to watch" (2025-04-09, EV-R-20250410-003-a).
- **Possible explanation:** evolution and size. Position B clusters in 2024; from late April 2025 he formalised a boring-day loss cap ("max stop C", KR-0617), and in May 2025 called "over trading in boring day and lag day" stupid (KR-0627). B activity is small (test lots, scalps), so the two can coexist: small activity inside a lower loss cap. The disagreement is about attention and trade count more than size.
- **Status:** EXPLAINED (evolution plus size), with a residue: the stock-switching habit continued on dull days (2025-04-09 above; EV-R-20250917-002-a, cited in KR-0224).

### CON-181 · No chase versus regret over one-way moves that never bounce
- **Position A:** wait for a bounce or a bouncy ball and accept the miss. SERV "i don't mind if i wont chase and the stock keep going" (2025-02-14, EV-R-20250218-012-a); NFE "我真係唔想再2.5 追short" (I really did not want to chase the short again at 2.5) (2025-05-15, EV-R-20250516-018-a); ASTS "no point for me to chase short in over extended trend" (2025-01-29, EV-R-20250130-036-a); APLD "don't do stupid thing" after the flush (2025-04-15, EV-R-20250416-009-a).
- **Position B:** the one-way move was the opportunity. NFE "呢隻大單Trend 就咁睇應該要賺好多" (looking at this big one-way trend, it should have made a lot) and "so sad,, so strong down move today, and i can't earn money from it" (2025-05-15, EV-R-20250516-004-a, EV-R-20250516-026-a); ARBE missed "because it did'nt do any bouncy ball" (2025-01-08, EV-R-20250109-029-a); RGTI "so many time i only try to short the top ... and i missed this drop" (2025-01-21, EV-R-20250122-019-a).
- **Possible explanation:** the wait-for-bounce rule has a known blind spot on one-way trend days. He keeps the rule (no later statement drops it) and treats fresh opening-drive breakdowns as the case he will chase (CON-061 in Psychology.md). Nothing in the training evidence tells him, before the fact, whether a fall is a one-way trend or an over-extended flush that will bounce.
- **Status:** OPEN.
- **Later evidence:** leans to one side (A: do not chase the extended leg; wait for a bounce). He keeps to it: no interest after a fast deep bar, wait for the bouncy ball after an over-extended drive, rarely chases. The regret returns too: on IBRX the easiest trade was to short early on the news, which he had not seen. How to tell a one-way move beforehand is still not stated. EV-S-20260131-032-a, EV-R-20260311-006-a, EV-R-20260319-006-a, EV-R-20260325-048-a

### CON-182 · ‘Set an alert and move on’ versus ‘don't give up on it’
- **Position A:** when a stock does not set up, set an alert and leave it. CRML "I set alert at 26.5 for later watch (no time to keep watching it if stay above 28) ... this also my style" (2025-10-15, EV-R-20251016-008-a); SMMT not monitored at the open because "today no gap up" (2025-04-25, EV-R-20250426-020-a); names no longer in play are dropped (KR-0203).
- **Position B:** keep watching. "The lesson is if something still high vol and stay near low, don't give up .." (2025-06-12, EV-R-20250613-002-a); "my problem is I already give up watching this ticker" (OKLO, 2024-10-22, EV-R-20241023-015-a); SMMT broke down at about 11:33 while unmonitored, "what a miss" (EV-R-20250426-026-a).
- **Possible explanation:** the condition he gives for continued attention is volume near the key level ("still high vol and stay near low"). The alert method fails when he is away from the screen or the alert is not at the trigger; the two positions agree when the alert sits at the trigger and he stays online.
- **Status:** EXPLAINED (condition: volume near the level). No rule says how many names he can monitor at once.

## Open questions and evidence gaps

1. **Holidays, half days, FOMC/CPI and market-wide low volume:** no statement found (KR-0704). A targeted read of the sessions next to US holidays could settle whether he trades them.
2. **Zero-trade days:** the session `no_trade` field mixes "no trade", ‘no meaningful trade’ and single passes. Only 2024-09-04 states no trade, and its reason fragment ("唔係香港") is unclear. A cleaner day-level field would allow a count.
3. **One-way trend days:** no rule separates, before the fact, a one-way trend that never bounces from an over-extended flush that will (CON-181).
4. **Missed-trade causes:** 45 of 95 missed records give no cause, and misses he never reviewed are invisible.
5. **Trade counts on thin days:** ‘trade less’ is stated, but trade counts exist only for three journal cards (KR-0627).
6. **The opening minutes:** there is no Oliver rule on the first one or two minutes; the only explicit rule is a student's (EV-S-20250115-010-p).
7. **Day of week:** two remarks ("monday without news"; "星期5無乜選擇", a Friday without much choice) and no rule.
8. **The November 2025 move towards swing trading**, with a day-trading cap of about 200 USD (KR-0701), sits at the end of the training window. It did not last: by March 2026 he had put swings aside (KR-1333).
9. **Chart-dependent outcomes:** the after-the-fact column of Table 1 relies on Oliver's words and on chart records; only the PSKY and OPEN images were inspected for this document. Chart-based outcome readings could go to the advanced-chart-reviewer if a principle comes to depend on them.
10. **Escalations:** ESC-TB-R-2025-02-a-02 and ESC-TB-R-2025-05-a-02 are answered in [escalations.md](../08_Intermediate/Synthesis/P5-NOTRADE/escalations.md); ESC-TB-R-2025-07-a-01 (the CRCL review date) is resolved, the review belongs to 24 June 2025, and does not change the broker-restriction reading in KR-0706.

<!-- later-evidence:start topic -->
## Later evidence (December 2025 to June 2026)

The rules above were frozen on evidence up to 30 November 2025. They were compared with the later months through the 60 master rules ([Holdout_Rule_Check.md](../06_Validation/Holdout_Rule_Check.md)); a rule that is not listed here gained nothing new. New rules: [Later_Evidence.md](Later_Evidence.md), [Support_After_a_Fall.md](Support_After_a_Fall.md).

| Rules here | What the later months add | Source |
|---|---|---|
| KR-0709 | **Contradicted in that part; read it as a preference.** This is about the part that limits the bouncy-ball short to a gap down or a daily over-extended uptrend. NFE (March 2026, his "A+ Trade") had neither, and on DVLT (January 2026) a gap up had faded. The rest of the rule stands. | EV-R-20260319-001-a, EV-R-20260319-004-a, EV-R-20260110-004-a |
| KR-0718 | **Through KR-0020.** A development order: master one easy money setup and add size to it before adding other playbooks. A new style such as swing would have to be traded smaller. | EV-S-20260607-007-a, EV-S-20260607-012-a, EV-S-20260319-066-a, EV-S-20260320-047-a |
| KR-0709 | **Through KR-0024.** A very strong open drive, or a premarket uptrend that breaks its high, can override the bigger-picture bias for the day. | EV-S-20260131-033-a, EV-R-20260305-013-a, EV-S-20260607-003-a, EV-R-20260310-005-a |
| KR-0710 | **Through KR-0028.** News type matters: offerings are judged by price, size and at-the-market terms; capitulation on news is 'hard mode'. For swing longs he now checks gap-up news first. | EV-R-20251209-004-a, EV-S-20251209-007-a, EV-R-20251224-010-a, EV-R-20260317-005-a |
| KR-0714 | **Through KR-0035.** Prepared plans can be two-sided (long above, short below a range). A watchlist sheet also carries a market view and a day-level risk grade. | EV-R-20251205-047-a, EV-R-20260130-008-a, EV-R-20260310-010-a, EV-R-20260310-014-a |
| KR-0708, KR-0705 | **Through KR-0036.** A measured-move area, or sheer extension in a range-bound name, can also locate an entry without a chart level. | EV-R-20260107-011-a, EV-R-20260130-008-a, EV-R-20260306-010-a, EV-R-20260113-032-a |
| KR-0715 | **Through KR-0042.** He describes trading from 9:00 to 2:00 (HKT evening onwards), regrets resting before an 11:52 setup, and reviews many midday and afternoon breakdowns. No 10:30 scan appears. | EV-R-20260130-012-a, EV-R-20260226-004-a, EV-S-20260320-068-a, EV-R-20251223-004-a |
| KR-0713 | **Through KR-0046.** Proper consolidation is judged on time (back to the 10/20 EMA) and tightness. A daily backside needs a real break of the prior daily bar low. | EV-R-20260319-006-a, EV-S-20260319-056-a, EV-R-20260106-002-a, EV-R-20251212-004-a |
| KR-0717, KR-0719 | **Through KR-0087.** Misses also come from no shares to borrow, a platform update, and attention on another name. He calls leaving DCH for another stock a big mistake. | EV-R-20260311-006-a, EV-R-20260319-006-a, EV-R-20251209-003-a, EV-R-20260130-015-a |

Contradictions logged here, by June 2026: CON-181 leans to one side. Each block above has the details.
<!-- later-evidence:end topic -->

## Related documents

- [Risk_Management.md](Risk_Management.md): KR-0602 (liquidity caps size), KR-0617 (graded max stop), KR-0620 (size down on boring days), KR-0621 (size down later in the session), KR-0623 (lag), KR-0625 (conditions for stopping), KR-0627 (overtrading), KR-0629 (chasing); CON-040.
- [Psychology.md](Psychology.md): KR-0801 (no chart, no trade), KR-0802 (breakeven is fine on thin days), KR-0803 (do not chase), KR-0805 (when a miss is acceptable), KR-0810, KR-0811 (hesitation), KR-0812, KR-0813 (if-then plans), KR-0816 (bias), KR-0817 (fatigue), KR-0818, KR-0819 (absence), KR-0820 (after losses), KR-0821 (dull periods), KR-0825; CON-060, CON-061.
- [Market_Context.md](Market_Context.md): KR-0101, KR-0105 (the opportunity set grades the day), KR-0106 (index veto), KR-0109, KR-0110, KR-0111 (back side), KR-0113, KR-0116 (too far, too fast), KR-0121, KR-0123; CON-100, CON-101.
- [Stock_Selection.md](Stock_Selection.md): KR-0203 (no longer in play, "no man land"), KR-0204, KR-0209 (broker constraints), KR-0212, KR-0213, KR-0216 (offerings), KR-0223, KR-0224 (empty premarket), KR-0227, KR-0229, KR-0232, KR-0235 (rejection reasons), KR-0238 (misses feed tools); CON-120.
- Setup entries, sections 18 and 23: [SET-ANTI](Setups/SET-ANTI.md), [SET-BOUNCE-SHORT](Setups/SET-BOUNCE-SHORT.md), [SET-BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md), [SET-BOUNCY-BALL-LONG](Setups/SET-BOUNCY-BALL-LONG.md), [SET-BOUNCY-BALL-SHORT](Setups/SET-BOUNCY-BALL-SHORT.md), [SET-BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md), [SET-CAPITULATION](Setups/SET-CAPITULATION.md), [SET-CAPITULATION-LONG](Setups/SET-CAPITULATION-LONG.md), [SET-CAPITULATION-SHORT](Setups/SET-CAPITULATION-SHORT.md), [SET-DAILY-OVEREXTENDED-TURN](Setups/SET-DAILY-OVEREXTENDED-TURN.md), [SET-DAY-LOW-BREAKDOWN](Setups/SET-DAY-LOW-BREAKDOWN.md), [SET-REVERSAL-PATTERN](Setups/SET-REVERSAL-PATTERN.md).
- Working files: [notes.md](../08_Intermediate/Synthesis/P5-NOTRADE/notes.md), [escalations.md](../08_Intermediate/Synthesis/P5-NOTRADE/escalations.md), candidate knowledge records [records.jsonl](../08_Intermediate/Synthesis/P5-NOTRADE/records.jsonl).
