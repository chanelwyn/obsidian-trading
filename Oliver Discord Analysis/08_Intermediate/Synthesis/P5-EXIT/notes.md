# P5-EXIT working notes (methodology-researcher)

Task: Exit_Logic.md (KR-0400..0499) + Trade_Management.md (KR-0500..0599); CON-160..179.
Started 2026-12-17 (fresh run; P5-EXIT dirs were empty). Helper scripts: /tmp/oliver/P5-EXIT/.

## Step log
1. Read RESEARCH_SCHEMA.md, synthesis_v1.md, setup_sections_exit.md (all 22 setups, sections 13/14/16/17).
2. Pulled overlapping KRs: Risk_Management KR-0609..0616, 0619, 0628, 0630, CON-041, CON-044; Psychology KR-0806, 0807, 0809, 0810, 0815.
   Setup CONs to link: CON-205 (capi quick targets vs hold), CON-226 (BB hold rules vs quick exits), CON-250 (BO hold vs first spike), CON-263 (multi-day swing), CON-254 (late base vs early finish).
3. Families (setup_taxonomy.json): reversal = CAPITULATION(+SHORT,+LONG), DAILY-OVEREXTENDED-TURN, ANTI, BOUNCE-SHORT, REVERSAL-PATTERN;
   continuation_break = BOUNCY-BALL(+SHORT,+LONG), BREAKDOWN-SHORT(+DAY-LOW-BREAKDOWN), BREAKOUT-LONG(+RANGE-AT-TOP-BREAKOUT);
   multi_day = MULTIDAY-BREAKOUT, SECOND-DAY-PLAY; continuation_pullback = PULLBACK-LONG, SUPPORT-LONG;
   opening = OPENING-DRIVE, OPENING-DRIVE-FAILED, OPENING-RANGE-BREAK; range = RANGE-SCALP.
4. topic_exit.tsv: 426 rows (373 Oliver). 170 Oliver rows not cited in setup sections/RM/PSY; 120 not cited anywhere in Setups.

## Scope split (do not repeat)
- Risk_Management owns: initial stop placement (0607-0609), tape stops (0610), trailing mechanics (0611), entry-location affordability (0612), time stop (0613), adds (0614), averaging down (0615), split exits (0616), slippage (0619), early-exit mistake (0628), swing/halt (0630).
- Psychology owns: not holding winners as behaviour (0806), fear/prior loss shortening holds (0807), giving back gains (0809).
- Exit_Logic (mine): WHERE profit is taken (targets), partials as target ladder, trailing exits as exit signal, invalidation exits cross-setup, time-based exits, news/halt exits, family comparison table, first-spike vs hold tension.
- Trade_Management (mine): adds/scaling practice, stops moved in practice, re-entries/flips, SSR/fills, hold into close/overnight, swing vs intraday, mid-trade plan changes, management mistakes.

## Findings (with IDs)
### From uncited topic_exit rows, part 1 (0-85)
- Repeated scalps at a seller until it stops working: PDD "short 97.99 and eat 97.85-97.90 for small size for many time until it won't work anymore" EV-R-20240913-005-a (DURING). JD scalping EV-R-20240822-004-a/-007-a.
- Measured move target: ASML leg 2 = 790-70 = 720 EV-R-20241016-015-a (RETRO).
- Tick exit: CAN "cut when it first drop 0.01 ... at 1.28" EV-R-20241030-029-a.
- Opportunity-cost exit: CLF cut fast "to make me free to trade MQ" EV-R-20241106-034-a (DURING).
- OKLO: expected VWAP as reward at entry (PRE) EV-R-20241119-016-a; second half near day high 19.8x-19.9x EV-R-20241119-020-a; "if follow lance 2min bar ... all out 20.80 area .. big difference" EV-R-20241119-022-a.
- MSTR: "so stupid to have strong longer term target mindset (which I know is my weakness...)" EV-R-20241122-013-a; "fix my EV mindset ... ask every trade, how far it can go by how much prob" EV-R-20241122-022-a. -> CHECK context (target too far = weakness? counter to hold-winners?).
- KSS long bounce: long 14.30 break of two 2-min bar highs, "hold to VWAP" EV-R-20241127-010-a (DURING); "normally I short them, and let it bounce ... but actually can catch the bounce also" EV-R-20241127-027-a.
- QBTS hold ask: pullback not touching 4.10 alerts him; joined 4.20 attack EV-R-20241213-017-a, -021-a.
- SES "1 min bar break then end" (T = take profit at 2.44) EV-R-20250107-024-a.
- QSI exec markers mix open/add/reduce; he won't publish them EV-R-20250107-051-a.
- Bias invalidation: FUBO long bias only on break and hold above 6 EV-R-20250111-012-a (PRE); SNAP/SBUX "unless tape and price action prove me wrong" EV-R-20250501-018-a (PRE).
- KEY: "不過D long 我都係食個快 ... 除非佢地break day high, 再range above day high" EV-R-20250128-014-a (RETRO, HIGH) -> quick profit on longs unless day high breaks and ranges above.
- Index-conditioned hold: NVDA monitored as index; "i want nvda momentum keep dropping" EV-R-20250128-024-a (DURING); IREN/WULF/APLD "suddenly 4k more" EV-R-20250128-029-a.
- UPS cut very fast at 116 EV-R-20250131-019-a.
- TEM longs at 58, 60 breaks; "didn't hold well" EV-R-20250226-031-a.
- ACHR: "realize im fucking wrong, and give up and move on" -1k EV-R-20250301-020-a.
- BEKE long open 21.60 eat 21.90 EV-R-20250321-017-a (C setup, 600usd EV-R-20250321-021-a). AKBA "win 100 100 100" EV-R-20250321-025-a.
- CORT: 10 EMA $4 away "good for me to define good capi target" (PRE) EV-R-20250402-011-a; past 10 EMA depends on remaining strength, "一定會食左先講" EV-R-20250402-017-a; "luckily bounce very well ... don't need to risk $" EV-R-20250402-019-a.
- KEY: "if holding winning position.. you don't need to watch tape for exit" EV-R-20250408-012-b; "can run another 7k profit if i can watch the tape" EV-R-20250408-012-c (tension: tape vs bar stop). DAS lag EV-R-20250408-012-d.
- HIMS full-day chart after exits (hindsight) EV-R-20250221-017-a.
### From uncited topic_exit rows, part 2 (85-170)
- Pre-stated invalidation scenario: SNAP "price break down 7.50 and moment drop 7.45 7.40 7.35 ... to prove me wrong" EV-R-20250501-021-a (PRE); SNAP 2.5-3k EV-R-20250501-062-a.
- Targets = day high: XYZ "my target is simply day high 45.7" EV-R-20250504-029-a; TLRY 0.6200 support long "hold to near day high" EV-R-20250710-026-a (DURING).
- GPUS hypothetical: stop higher low 4.9x "or let the 2min bar move the stop" EV-R-20250506-035-a.
- NFE: early quick profit then kept longing over-extended; down to ~700 EV-R-20250516-005-a (INFERRED/LOW).
- NTLA "bounce back above 7 then cover" (spread, fast) EV-R-20250530-004-a.
- NIO flip: cut 3.90/3.89, "short some back 3.89 and eat 3.84" EV-R-20250605-011-a, -013-a (DURING).
- "just easy fast in fast out" EV-R-20250617-011-a.
- RUN: short seller into daily support "what you want to do if here hold and range" EV-R-20250618-010-a (take profit at daily support).
- WULF "long the 2 min bar high break and target ema" EV-R-20250708-014-a; EV-S-20250708-004-a (sector lag reason).
- ANNX: satisfied, gave up the 2.40 breakout, missed rest EV-R-20250711-016-a.
- OPEN: kept scalping while chatting EV-R-20250714-005-a.
- IXHL range projection 0.91+0.04=0.95 EV-R-20250724-020-a; "long short long ... eat all leg" EV-R-20250724-037-a (flips).
- ABSI "trade management very very bad" EV-R-20250728-011-a; "4.5k ... too under performance" EV-R-20250728-022-a.
- MVST plan "target ema VWAP 2.23,2.32 or prior bar low stop" EV-R-20250813-004-a.
- PSKY: "first short target EMA" EV-R-20250814-032-a; "break prior bar high so that i flat all" EV-R-20250814-033-a; 35k counterfactual EV-R-20250814-036-a.
- OTLK "2 min bar hold, until 1.16" EV-R-20250829-010-a.
- RR "Every time with Big Vol x2 bar, just go back to EMA" EV-R-20250925-011-a; RR fills all MKT EV-S-20250924-003-a, -005-a.
- DFLI: gap went straight to his short target, "no good" EV-R-20251007-020-a (target already reached pre-entry = no trade).
- HUMA: 1.78 target reached after he exited, "what a shame" EV-R-20251008-029-a.
- ELBM: re-buy 3, "3.2 prior bar high no momentum, and then take profit" EV-R-20251016-060-a; "buy 2.76, then take profit prior bar high" -063-a; last one turned and ran, "hurt me last trade" -065-a (DURING) -> prior-bar-high as scalp target for capi longs.
- BYND swing thoughts: "Should I consider swing it next time" EV-R-20251021-003-a vs "2.7 down to 0.5 without any meaningful bounce ... non day trade stuff" EV-R-20251021-006-a.
- NEWS TARGET: CODX offering "price -> 等於目標價" EV-R-20251029-018-a; "news -> make the target price near 0.55" -034-a; cover 0.55-0.57 "等long 機會" -027-a; EV high at 0.7-0.65, settled at 0.55 -035-a. INTS "short bias to 0.8" EV-R-20251101-009-a.
- News risk for shorts after 50-60% gap down: management good news EV-R-20251111-010-a.
- ZONE: exit liquidity; no liq until 0.5150-0.5200 EV-R-20251111-013-a.
- Swing/overnight: "my swing trading style also very short timeframe ... but at least I over night them" EV-R-20251122-002-a; CYPH out all swing short near 2.3x next morning EV-R-20251125-003-a; BIDU short call 160 EV-S-20250923-013-a.
- Unusual hold bid: "hold until reason to sell" EV-S-20250821-003-a; "30 bid drop cut ... if win, we need to hold longer until reason to sell" EV-S-20250821-007-a.
- HOND short top, covers ~15.9-16.0 vs low ~14.5, "didn't expect drop so much" EV-S-20250923-006-a/-b.
- Video note "I don't use price targets ... prior bar high low to let it go" EV-S-20250929-004-a (INFERRED/LOW; presenter unclear -> check).
### Trade-record denominators (01_Data/Trades.jsonl, script /tmp/oliver/P5-EXIT/trades.py)
- 655 trades; 282 taken. Of taken: 117 have >=1 documented exit; 59 have an exit price; 14 have >=2 exits; 24 have >=2 entries; 105 have a management note.
- Taken outcomes: unknown 151, win 97, loss 26, mixed 6, scratch 2.
- Taken trades with any recorded mistake: 86; of these 45 mention early/hold/exit/cut/manage/size (keyword count, approximate).
### SSR / borrow / fills
- TVGN "after I close, TD not allow to short again" EV-R-20241022-033-a (IMG-916be6af9c07); SSR fill problem after broker ban, prefers longs EV-R-20250830-009-a; ALTS 6.10 bouncy ball could not fill in SSR EV-R-20250903-009-a; ATYR short side often no fill/no shares EV-R-20250916-011-a; DVLT A+ long because not SSR-limited EV-R-20251030-015-a; watchlist note "C, if ssr" EV-S-20250930-013-a. ZI could not fill second breakdown EV-R-20241114-029-a.
### Halts / news
- NFE halt plan EV-R-20250516-024-a (PRE), held half into halt EV-R-20250516-021-a; PTIX reopen spike 10.70, out 10.20 EV-R-20250520-014-a; RCKT trying to halt 2.70 out all EV-R-20250528-004-a (DURING). CLSK halt reopen EV-R-20241112-004-a (context).
- ACHR market misread news, he was wrong EV-R-20250301-016-a, -022-a. FUTU strong-news hold with day low EV-R-20241210-022-a.
### Time
- HUMA "after a long time in the 1.70 range ... closed everything ... bad decision" EV-R-20251008-040-a. OPEN afternoon chop scalps ~4k EV-R-20250714-008-a. APPS ranged >1h, finished 2:30 AM HKT EV-R-20241108-016-a; not worth trading to 2 AM EV-R-20241108-019-a. NIO did not move, 260 USD EV-R-20241108-014-a.
### Swing/overnight evolution
- U 2024-12-04 EV-R-20241205-011-a; JOBY 30% swing idea EV-R-20250805-011-a, day-low swing stop -012-a, condition -013-a; SERV daily setup + intraday entry + risk day low EV-R-20250920-007-a; Lance swings = MDSB + daily capi turn held longer EV-R-20250920-009-a; capital efficiency EV-R-20250920-015-a; doesn't know swing yet (BIL) EV-R-20250920-019-a; transitions A-D EV-R-20250926-038-a; SNDK swing short EV-R-20251114-004-a; "Day and swing ... all about EV" EV-R-20251119-002-a; overnight positions screenshot EV-R-20251122-004-a (IMG-f03d0a028641); CYPH cover at open spike "stupid", +1k missed EV-R-20251125-003-a, -004-a (IMG-4f7881b82196).
### Flips / re-entries
- UPS 反手 EV-R-20250201-003-a; PONY flip EV-R-20250508-020-a, re-short lower high 15.00 risk 15.01 -024-a; PSKY re-short EV-R-20250814-034-a; TLRY 2nd break half size EV-R-20250710-023-a; WOLF bought again 0.98 EV-R-20250522-025-a; SES re-long EV-R-20250708-016-a; ELBM re-short only after pullback+bounce EV-R-20251016-076-a; NFE won't chase short again at 2.5 EV-R-20250516-018-a; RR day 3 "should really not have shorted again" EV-R-20250925-039-a; UNCY computer off, could not re-enter EV-R-20250611-010-a, -012-a; AIIO live "but if break, then long" EV-S-20250924-006-a; AIIO "i change my mind, short below 2.5 / long above 2.5" EV-S-20250926-018-b; ORCL two-branch plan EV-R-20240914-010-a; XYZ no shorts near 44.30 after rejection EV-R-20250504-015-a.
### Plan change
- ALTS "change my plan and take proffit" EV-R-20250905-019-a; OTLK too slow to switch EV-R-20250829-004-a, -006-a.

## Draft principle plan
Exit_Logic: 0400 targets named at entry/EV; 0401 MA/VWAP targets for mean-reversion (cross-setup); 0402 next-level targets for continuation; 0403 measured move; 0404 news-defined targets; 0405 speed exits (spike/flush, fast->slow); 0406 longs quick unless day-high break+range; 0407 hold signals; 0408 partial ladder; 0409 trailing exit triggers; 0410 tape vs bar for winners; 0411 invalidation exits (price/time/evidence) + pre-stated prove-me-wrong; 0412 opportunity-cost exit; 0413 time exits (stall not an exit); 0414 halts; 0415 news risk; 0416 family table (in text) ; 0417 first spike vs hold synthesis.
Trade_Management: 0500 adds/probe-then-add; 0501 reduce vs cut distinction; 0502 stops moved by structure; 0503 re-entry conditions; 0504 when to stop re-entering; 0505 flips (pre-planned); 0506 SSR/borrow; 0507 fills at exit; 0508 session end / close; 0509 swing/overnight; 0510 mid-trade EV reassessment; 0511 entry vs management graded separately; 0512 mistakes catalogue; 0513 remedies.
CONs: 160 hold vs first spike (cross-setup); 161 no tape for winners vs tape exits; 162 over-holding (MSTR) vs under-holding; 163 scale-out endorsed vs PONY/OKLO; 164 momentum-loss exit vs let bar stop (HUMA/ELBM).
### Verification batch 1 (show.py originals)
- R-20250128-014/-015/-016 (2025-01-27, DeepSeek/NVDA day): "不過D long 我都係食個快 / 除非佢地break day high, 再range above day high / 如果唔係我個mindset 都係最主要等nvda bouncy ball break day low, 然後short every thing i can" -> CONTEXT: counter-bias longs on a short-bias index day. Not a general long rule. CONTEXT_DEPENDENT.
- R-20250408-012 (full): "because i can't read the tape [DAS lag], i have no choice but to trust the bar low for stop so that i ride the whole trend !! may be this is hint ... if holding winning position.. you don't need to watch tape for exit.. and this bounce so crazy, i can't believe can run another 7k profit if i can watch the tape, may be when i saw pnl reach 3k 5k, then i will spot tape to find a (reason) to close". MY READING: watching the tape would have made him close at 3-5k; lag forced the bar stop and gained ~7k more. EXTRACTION SUMMARY of EV-R-20250408-012-c READS IT THE OTHER WAY (says 7k more if he could watch tape) -> flag as extraction error in doc.
- MSTR R-20241122-013 "im so stupid to have strong longer term target mindset (which I know is my weakness and path to grow)" in context of others "play big and hold ... why can't I" (-020/-021) and "fix my EV mindset / ask every trade, how far it can go by how much prob" (-022/-023). Ambiguous; context suggests weakness = lacking long targets. Do NOT build a CON on it.
- CORT R-20250402-015..019 verified: 10 EMA nearest target, then 20 EMA/VWAP; hold past 10 EMA depends on remaining strength; "我一定會食左先講".
- ELBM R-20251016-066..069 verified: "I try to catch the bottom and bounce with first momentum, if momentum gone, then i take profit / this reward me for the first 2 trade" + last one turned and ran.
### Verification batch 2-3 (all checked in originals)
- CODX R-20251029-032..036 verified ("可以講呢條係breaking news trade"; news -> target near 0.55; EV high at 0.7/0.65; settled at 0.55).
- S-20250821-005..008 verified (posted RTH 10:23 ET, student room): hold until reason to sell; big buyer may indicate bigger move; "30 bid drop cut ... if win, we need to hold longer until reason to sell".
- NFE R-20250516-023..026 verified: "full size, and hold half into halt / halt open, my plan: if go up immediately, then hold, and stop at halt open price if go down immediately, then cut it / that why i out all 2.72 / almost 80% pnl come from this bounce".
- PONY R-20250426-011..015 verified: target daily prior bar high 7.7; short 1800; "every run down i cut size, finally eat all near 8.00 / i management so badly".
- OKLO R-20241119-020..023 verified. RUN R-20250618-008..012 verified (teaching: 3 factors; short seller at daily support). CYPH R-20251125-003..006 verified ("so stupid... if hold, this is another 1k profit"). SSR R-20250830-008..010 verified ("long no limit, that make the EV much higher for me").
- INDO R-20250617-009: "try to long breakout 4 for capitulation bounce to EMA 4.30 but failed and eat near 4.13 area" -> eat = take profit (4.13 > 4 entry), target missed. Other eat uses: RUN "cut down to 3.6k and eat 7.05", BULL "eat 20ema and stop all out prior bar low break" (eat vs stop distinguished). -> ESC-TB-R-2025-06-a-01 RESOLVED (MEDIUM).
- NFE R-20250516-004..008: "呢隻大單Trend ... 一開段都幾快賺 / 但之後開始覺得佢over extended / 係9咁long / 輸到差唔多得返700" + EV-R-20250516-018-a (4.3 to 2.5 no bounce; won't chase short again). Reading: early profit with the down trend; judged drop over-extended; blind longs ("係9咁long") gave back profit until ~700 left; later 2.56 breakout long into halt = 80% of P&L. -> ESC-TB-R-2025-05-a-01 RESOLVED (MEDIUM).
- LICY R-20250116-039..043: "stop when break $1" / weak pullback range near $1 / "$1 break I long huge size 20k" -> still ambiguous; ESC-TB-R-2025-01-a-04 UNRESOLVED.
- ASTS R-20240820-009..012: "i can still make money / [img] / before this stop loss 33.00 / I already eat 2-3 times short".
- RR R-20250925-037..040 posted RTH 11:56 ET: "今日既問題係day 3 再gap down / 其實好唔應該再short" (DURING).
- NVDA R-20250128-022..025: "this break I really crush everything i can in different AI stocks / I keep monitoring nvda as index / i want nvda momentum keep dropping".
- SNAP R-20250501-019..023 verified (review-time account of pre-trade plan).
- ZONE R-20251111-011..015: "chart is ok short, but with the news, i think not good ... no liq for me to exit until 0.5150-0.5200 / not a very big regret trade".
- CLF R-20241106-032..035: capitulation long 6k at bar bottom; cut fast to trade MQ.

## Completion record (2026-12-17)
- Written: 02_Methodology/Exit_Logic.md (KR-0400..0416, CON-160..162; 155 EV, 7 IMG) and 02_Methodology/Trade_Management.md (KR-0500..0514, CON-163..164; 153 EV, 6 IMG). Both pass check_methodology.py with the assigned ranges (no errors, no warnings); check_links.py 81 links, 0 broken.
- Support timing and period lines were computed by /tmp/oliver/P5-EXIT/fill_timing.py from the temporal_class and trading_date of the EV IDs on each block's Evidence line.
- Escalation verdicts: 08_Intermediate/Synthesis/P5-EXIT/escalations.md (3 RESOLVED: ESC-TB-R-2025-06-a-01, ESC-TB-R-2025-05-a-01, ESC-TB-R-2024-08-a-01; 1 UNRESOLVED: ESC-TB-R-2025-01-a-04).
- For the coordinator: EV-R-20250408-012-c summary reverses the TAL/XPEV message meaning (tape watching would have cut the trade at 3-5k; the bar stop earned ~7k more). Suggest correcting the evidence record.
- Dropped idea: no CON on MSTR "longer term target mindset" (wording ambiguous; context suggests he lacks long targets).
