---
title: Psychology and Discipline
type: methodology
status: final
version: 1.0
phase: 5
task_id: P5-PSY
generated_by: risk-psychology-analyst
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, methodology, psychology, discipline]
---
# Psychology and Discipline

## Purpose and scope

This document reconstructs how Oliver describes and manages his own behaviour: overtrading, chasing and FOMO, emotional execution, discipline, adaptation after losses and wins, the psychological conditions under which he trades less or stops, and how he reviews and frames his mistakes. It ends with a catalogue of recurring execution and psychological mistakes.

- Training material only (US Eastern trading date before 2025-12-01). The existing rulebook and the monthly knowledge base were not opened. What came later is added in the parts marked ‘Later evidence’.
- The mechanics of risk (maximum daily loss, the "max stop" A/C scale, size reduction rules and stops) belong to `Risk_Management.md`. This document covers only the psychological side and links to that file.
- Almost all of the evidence is **retrospective**. Of 545 psychology, discipline and mistake records, 398 are RETROSPECTIVE, 88 POST_OUTCOME, 45 DURING_EXECUTION and 14 PRE_DECISION. Most of it is Oliver describing himself after the session. Where a principle has decision-time accounts or live posts behind it, its support timing line says so.
- Motives: this document reports only the reasons Oliver gives himself. Where he gives none, it describes the behaviour and does not guess at a motive.
- Lessons Oliver teaches students, lessons about his own trading, and student self-reports are kept apart (see KR-0827 to KR-0829 and ‘Student self-reports’ below).
- Counting units: "dates" means distinct US trading dates on which Oliver documents the item, out of **217 trading dates with Oliver review-channel evidence** (2024-08-19 to 2025-11-24). "Trades" means trade records with status `taken`: there are **288**, and **86** of them carry a recorded mistake. Counts come from the merged extraction (`01_Data/Trades.jsonl`, `01_Data/Evidence.jsonl`). They are lower bounds, because many reviews say ‘many mistakes’ without itemising them.
- Working notes, the list of messages verified and the counting method: `../08_Intermediate/Synthesis/P5-PSY/notes.md`.

## Summary

- **Not holding winners** ("can't hold", "入場點令, 但坐唔到" = ‘entry is right but I can't sit’) is the execution weakness Oliver names most often about himself. It appears on 32 of the 86 taken trades with a recorded mistake, across 29 dates from 2024-10-01 to 2025-11-24. It was still open at the end of the training period (KR-0806).
- **Overtrading** is named in his own words on 4 separate occasions and described as "out of control" on another. He ties it to trading outside his playbook, to non-easy stocks, to watching the tape without a chart setup, and to boring or laggy days (KR-0800, KR-0801).
- **Chasing over-extended moves** is a disqualifier he states before trades (2025-01-02, 2025-04-15) and during them (2025-01-29). When he chases anyway, he labels it an "old problem" or "fomo" and explains it with a daily bias or a move he had just missed (KR-0803, KR-0804; CON-061).
- **Process over P&L** is his stated measure of a day: "follow plan= successful day" and "money is not important". He qualifies it: it applies only to losses within a share of the account and assumes a real edge (KR-0812).
- **After losses**, the documented responses are smaller size, test lots, scalping easy chop, process-only premarket self-talk, rest and deeper review. He also criticises himself when a previous loss makes him size down or exit early on an A-grade setup (KR-0807, KR-0820; CON-062).
- **Stopping and fatigue**: he links tiredness to "trading out of control" and says rest is the fix. He limits trading hours on poor days. He criticises quitting early on good-opportunity days, and he missed trades after switching off on 9 dates (KR-0816, KR-0817; CON-060).
- **Self-review practice**: written daily reviews that include missed trades, letter grades (idea vs management), deeper reviews after losing days, behaviour redesign instead of reminders, and sim replays of missed trades. He names mistakes bluntly but treats them as information: "this lost actually is good for me" (KR-0822 to KR-0824).
- **Revenge trading** is not named anywhere in his training-period text. Two episodes come close: a chase right after missing a move, and continuing to trade after an early loss (KR-0808).
- Student self-reports of FOMO, "gambling" and panic exits exist in the student channel. Oliver does not confirm or correct them, so they are not evidence of his method.

## Principles

### A. Overtrading and selectivity

### KR-0800 · Overtrading is a named recurring error, tied to trading outside the playbook
- **Statement:** Oliver names "over trading" as one of his own recurring problems. He links it to taking trades outside his playbook on stocks that are not "easy" or in play, and he treats fixing it as the day's goal in place of making money.
- **Type:** disqualifier (self-diagnosis used as a constraint)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated in his own words on 4 separate dates (2024-10-09, 2025-04-02, 2025-05-16, 2025-11-12). All statements are retrospective and the individual overtrades are rarely itemised.
- **Applies when:** sessions with few A-grade opportunities; non-playbook names (e.g. Chinese names with "no down trend and bouncy" during 8-9 Oct 2024). **Does not apply / limits:** no trade counts are given, so "overtrading" is his judgement, not a measured threshold.
- **Evidence:** EV-R-20241010-001-d ("this is outside my playbook ... so that I clearly over trading !"), EV-R-20241010-001-e ("1 Not focus on easy stock , 2 Over trading ... I don't need to make money, today mission only fix these two thing"), EV-R-20250403-001-a ("Classic over trading day"), EV-R-20250403-003-a, EV-R-20250517-005-a ("over trading in boring day and lag day is stupid"), EV-R-20251113-002-c ("later again still many over trading and mistake"), EV-R-20251114-015-a
- **Counterexamples / exceptions:** 2025-07-11: he says he ‘unconsciously’ scalped while chatting until about 3 pm and made money (EV-R-20250714-009-a). This is many small trades that he did not call overtrading. Searched: over-?trad|out of control|random trade|force.
- **Support timing:** decision-time accounts 0, after the fact 7, posted live 0, on 5 dates · **Period:** 2024-10-09 to 2025-11-13

### KR-0801 · Watching the tape without a chart setup makes him overtrade: "no chart, no trade"
- **Statement:** Every trade starts from a chart setup. Without one he does not want to watch the tape closely, because "the tape just make me easily over trading".
- **Type:** disqualifier
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — direct answer to a student (2025-09-25), consistent with his own diagnosis of 2025-04-02 ("watch too much tape again"). Two dates, both retrospective.
- **Applies when:** scalping decisions driven by Level 2 signals alone. **Does not apply / limits:** tape reading is used inside a chart setup for confirmation (covered by other methodology files).
- **Evidence:** EV-S-20250925-016-a, EV-S-20250925-019-a (messages S-20250925-019/020), EV-R-20250403-003-a
- **Counterexamples / exceptions:** PDD (2024-09-12): he shorted 97.99 against a "stupid seller at 98" in small size "for many time", a tape-led scalp against his own bullish chart read (EV-R-20240913-005-a; R-20240913-007, R-20240913-010).
- **Support timing:** decision-time accounts 0, after the fact 3, posted live 0, on 2 dates · **Period:** 2025-04-02 to 2025-09-25

### KR-0802 · On low-opportunity days the aim is to lose little: breakeven is a good result
- **Statement:** Oliver says one or two good opportunities are enough. On days without them the worst case should be roughly breakeven, and "無乜機會既日子, 打和或贏少少已經好好" (‘on days with few opportunities, breaking even or winning a little is already good’). A good day "don't need to have many opps, just one opp, and you need to size in".
- **Type:** preference (expectation-setting that limits overtrading)
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on 5 separate dates (2024-09-13, 2025-07-08, 2025-10-27, 2025-11-10, 2025-11-13), directly and in consistent terms.
- **Applies when:** boring, laggy or news-less sessions. **Does not apply / limits:** on A-grade days he wants the opposite, aggression and size (KR-0815). The mechanical loss caps are in `Risk_Management.md`.
- **Evidence:** EV-R-20240916-003-a, EV-R-20250709-011-a, EV-R-20250709-012-a, EV-R-20250709-013-a, EV-R-20251028-001-a ("be patient ... not a day to be aggressive"), EV-R-20251111-017-a ("just wait the easy money come to my face"), EV-R-20251114-015-a
- **Counterexamples / exceptions:** 2025-06 losing streak: on day 1 he was down 400 by 10:30 and "再炒到11:30 輸1000" (traded on to 11:30 and lost 1000), the opposite behaviour (EV-R-20250614-004-a).
- **Support timing:** decision-time accounts 0, after the fact 7, posted live 0, on 5 dates · **Period:** 2024-09-13 to 2025-11-13

### B. FOMO and chasing

### KR-0803 · Do not chase an over-extended move; wait for the bounce or the next structure
- **Statement:** When a move is already over-extended into a level, Oliver declines to chase it and waits for a bounce, a pullback or a fresh break. He says he would rather miss the move: "i don't mind if i wont chase and the stock keep going". His own estimate for chasing an over-extended run into support or resistance is "90% lose".
- **Type:** disqualifier
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated before the decision (2025-01-02 premarket plan; 2025-04-15) and during execution (2025-01-29), and repeated in reviews (2025-02-14, 2025-05-15, 2025-10-15, 2025-10-29).
- **Applies when:** the move has run without a bounce (e.g. 4.90 to 4.25 "already super over extended for me"), or after a volume-x2 capitulation flush when the short side has no EV left. **Does not apply / limits:** a fresh opening-drive breakdown or a break of premarket and daily resistance, which he calls "chase short fast" / "chase long" as a planned play (CON-061). The "90%" figure is his estimate and is not measured.
- **Evidence:** EV-R-20250106-010-a, EV-R-20250130-036-a, EV-R-20250416-009-a, EV-R-20250218-012-a, EV-R-20250516-018-a, EV-R-20251016-030-a, EV-R-20251016-072-a, EV-R-20251030-008-a, EV-R-20250506-027-a, EV-R-20241022-016-a · **Charts:** IMG-dba5f6a356a1, IMG-17ce22a7e756, IMG-4b393cc7d3c4
- **Counterexamples / exceptions:** his own chases on 4 dates (KR-0804). EV-R-20251029-024-a explains why one ‘would still chase the short’ on CODX at the 2-minute zoom.
- **Support timing:** decision-time accounts 3, after the fact 7, posted live 0, on 9 dates · **Period:** 2024-10-21 to 2025-10-29

### KR-0804 · When he does chase, he calls it an "old problem" or "fomo" and gives a trigger: daily bias or a just-missed move
- **Statement:** Oliver documents chasing in his own trading on 4 dates and labels it each time. VSAT 2025-02-11: "today mistake are old mistake ... I chase over extended short". ALLY 2025-04-04: "because i missed hood ... so that I chase ALLY". RR 2025-09-25: chased the Day-3 short. CRML and BITF 2025-10-15: "我做左個好差既fomo" (‘I made a very bad FOMO trade’). He names the triggers himself: "my overal bias affect my intraday decision make me fomo", and "唔想miss 個big picture opp" (‘didn't want to miss the big-picture opportunity’).
- **Type:** practice (self-diagnosis of a known failure mode)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — the label and trigger come from Oliver on 4 dates. Loss sizes are his own statements (VSAT about -1000, BITF -700) and only partly visible in images.
- **Applies when:** a strong daily directional bias meets an intraday move that has already happened; or immediately after missing a related move. **Does not apply / limits:** only 5 trades of 86 with a recorded mistake. That is not evidence of high frequency, and many chases may not be reviewed.
- **Evidence:** EV-R-20250212-002-a, EV-R-20250212-004-a, EV-R-20250405-026-a, EV-R-20250926-019-a, EV-R-20250925-039-a, EV-R-20251016-014-a, EV-R-20251016-017-a, EV-R-20251016-020-a, EV-R-20251016-033-a · **Charts:** IMG-4a9bf0860a9b, IMG-d6efbf8a7953, IMG-e305b7a1a0bc, IMG-1627a1814520
- **Counterexamples / exceptions:** EV-R-20250122-036-a (entering RGTI at spots 2 and 3 after the leg had extended; not labelled "chase"). ESC-VB-R-2025-10-e-01 (the CRML chart marks and alert level) is RESOLVED and does not change the FOMO reading, which rests on text.
- **Support timing:** decision-time accounts 3, after the fact 6, posted live 2, on 4 dates · **Period:** 2025-02-11 to 2025-10-15

### KR-0805 · Missed trades: accepted when outside the playbook or requiring a chase, criticised when an easy in-playbook setup was missed through inattention
- **Statement:** Oliver accepts misses explicitly in two cases: setups outside his playbook ("I'm fine to miss or lose this one, because I still lack of this skill set"; "I don't mind miss this opp") and moves he would have had to chase. When he misses an easy setup he recognises, because he was lazy, had switched off or stopped early, he calls it unacceptable.
- **Type:** context-dependent
- **Classification:** CONTEXT_DEPENDENT · **Confidence:** MEDIUM — both sides are stated on several dates. The distinction is the researcher's synthesis of the two sets of statements; Oliver never states it as one rule.
- **Applies when:** reviewing missed opportunities. 95 of the 656 trade records are status `missed`. **Does not apply / limits:** the boundary between ‘outside playbook’ and ‘should have caught’ moves over time as he adds setups (e.g. long-side breakouts in 2025).
- **Evidence:** accepted: EV-R-20240914-007-a, EV-R-20241016-035-a, EV-R-20250218-012-a; criticised: EV-R-20240926-020-a, EV-R-20241116-001-a ("呢D 行為真係好唔要得" = ‘this behaviour is really unacceptable’), EV-R-20250131-038-a, EV-R-20250613-001-a
- **Counterexamples / exceptions:** EV-R-20240909-013-b: he skipped MCRB because news made him "scared to trade capitulation with news", yet says he will take such trades next time (EV-R-20240909-015-a).
- **Support timing:** decision-time accounts 0, after the fact 7, posted live 0, on 7 dates · **Period:** 2024-09-13 to 2025-06-12

### C. Emotional execution

### KR-0806 · Not holding winners is his most frequently self-identified execution weakness
- **Statement:** Oliver repeatedly says that his entries are right but he exits winners too early or cuts size too fast. Examples: "I short 18, but can't hold / this is my main problem" (2024-10-01); "呢個大教訓係我一直都有既問題 入場點令, 但坐唔到" (‘this big lesson is a problem I have always had: the entry is right but I can't sit’, 2025-07-14); "i still have problem in trading management holding winning size longer" (2025-07-25).
- **Type:** practice (known weakness with designed remedies)
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on many separate dates. Of the 86 taken trades with a recorded mistake, 32 (on 29 of 217 review dates) record an early exit, a too-fast size cut or a failure to hold. One account is tagged DURING_EXECUTION (EV-R-20241002-003-a).
- **Applies when:** winning positions in strong-trend or A-grade setups. **Does not apply / limits:** some early exits were defensible at the time and are judged only with hindsight from charts that show the later move (POST_OUTCOME). Counterfactual profit figures (‘would have been 35k’, "turn 10k into 2k") are his own and unverified.
- **Remedies he documents:** trail the 2-minute bar low (EV-R-20241018-012-a, EV-R-20250522-043-a ‘hold winning position, copy Lance, trust the bar low stop’); check volume after entry as a habit (EV-R-20250715-009-a, EV-R-20250715-012-a); switch to "killer mode" on A+ opportunities (EV-R-20250307-022-a); leave the last piece to the bar stop (EV-R-20251008-040-a).
- **Evidence:** EV-R-20241002-003-a, EV-R-20241002-004-a, EV-R-20241004-023-a, EV-R-20241023-005-a, EV-R-20241122-018-a, EV-R-20250208-017-a (‘this is my weakness’), EV-R-20250208-021-a, EV-R-20250221-014-a, EV-R-20250426-015-a, EV-R-20250715-008-a, EV-R-20250728-015-a, EV-R-20250728-020-a, EV-R-20250917-033-a, EV-R-20251125-004-a · **Charts:** IMG-5bbad3ff091f, IMG-f1a1efb00445, IMG-21be84580a2a, IMG-4f7881b82196
- **Counterexamples / exceptions:** documented good holds: CAN 2025-07-15 (‘held it very well’, EV-R-20250716-020-a) and SNAP 2025-04-30 (held full size, EV-R-20250501-060-a). Over the period the problem is described as persisting, not solved.
- **Support timing:** decision-time accounts 3, after the fact 11, posted live 0, on 11 dates · **Period:** 2024-10-01 to 2025-11-24

### KR-0807 · Earlier losses, fear and size discomfort shorten holds and shrink size, in his own explanation
- **Statement:** On several dates Oliver himself gives an emotional or prior-loss reason for an under-sized or shortened trade. IONQ 2024-11-12: "if i didn't lose so many before this turn, I will hold longer (I think...)". NFE 2025-05-15: "我怕左" (‘I got scared’). IXHL 2025-07-23: "because of yesterday i size down a lot". PSKY 2025-08-13: the second short was "太大" (too big) and profit came "太快" (too fast), "而走得太快" (‘so I got out too fast’). GPUS 2025-10-09: first leg only 20k shares because he was still shaken by the earlier flush. He treats each as a mistake on an A-grade setup.
- **Type:** practice (self-identified bias)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — Oliver's own causal explanations on 5 dates. All are retrospective, and he hedges at least one ("I think...").
- **Applies when:** good setups that come after a loss earlier in the day or the day before, or when the size feels large. **Does not apply / limits:** reducing size on poor-opportunity days is endorsed, not criticised (KR-0820; CON-062).
- **Evidence:** EV-R-20241113-005-a, EV-R-20250516-011-a, EV-R-20250724-040-a, EV-R-20250814-037-a, EV-R-20251010-040-a, EV-R-20250131-021-a ("this is so scary for me, to have a bad entry price") · **Charts:** IMG-d7f34d2ed606
- **Counterexamples / exceptions:** none in which he endorses carrying a prior loss into an A-grade setup. Searched: size down|scared|怕|驚|shaken|because of yesterday.
- **Support timing:** decision-time accounts 1, after the fact 5, posted live 0, on 6 dates · **Period:** 2024-11-12 to 2025-10-09

### KR-0808 · No ‘revenge trading’ in his vocabulary; after an early loss his documented responses are breakeven-seeking or small-size scalping
- **Statement:** The term "revenge" (or 翻本, ‘win it back’) does not appear in Oliver's training-period text. The documented responses to an early loss are: aiming for breakeven and taking profit fast ("my goal is just come back to breakeven ... I take my profit so fast to cover my lost", 2025-02-21), which he later grades "A" for being "patient and clam"; and switching to "scalp some easy chop with small size" (2025-03-04).
- **Type:** practice (observed response pattern)
- **Classification:** OBSERVED · **Confidence:** MEDIUM — two clear dates with his own description. The absence of the revenge concept is a search result, not a statement.
- **Applies when:** a large loss at the open from lag, slippage or oversize. **Does not apply / limits:** two episodes look closer to reactive trading, and he does not label either as revenge: chasing ALLY right after missing HOOD (2025-04-04) and trading on from -400 to -1000 on a June 2025 losing day.
- **Evidence:** EV-R-20250222-006-a, EV-R-20250222-021-a, EV-R-20250305-025-a · counter: EV-R-20250405-026-a, EV-R-20250614-004-a
- **Counterexamples / exceptions:** see ‘Does not apply’. Searched: revenge|tilt|翻本|報仇|chase back.
- **Support timing:** decision-time accounts 0, after the fact 5, posted live 0, on 4 dates · **Period:** 2025-02-21 to 2025-06-13

### KR-0809 · Giving back an early gain is a recurring pattern; his response is to cap the drawdown and review the process, not to regret
- **Statement:** On 4 documented dates Oliver made an early profit and then lost much or all of it: PLRX 2025-02-10 ("lose back most of plrx profit"), SOUN 2025-02-14 ("keep losing it from scalping"), 2025-06-18 ("lose almost all day") and PSNY 2025-11-12 (from about 1.5k down to 500 through "over trading and mistake"). On 2025-11-12 he shut down early ‘to control my drawdown’. He then said the right question is why the 1k was lost and whether the process was wrong, not regret about failing to stop at 1.5k.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — 4 dates, all retrospective. The explicit remedy appears only once (2025-11-12).
- **Applies when:** intraday drawdown after an early win. **Does not apply / limits:** he gives no intraday give-back threshold. Any mechanical rule belongs in `Risk_Management.md`.
- **Evidence:** EV-R-20250211-011-a, EV-R-20250218-030-a, EV-R-20250619-010-a, EV-R-20251113-002-c, EV-R-20251113-002-d, EV-R-20251113-009-a · **Charts:** IMG-55781d61384f
- **Counterexamples / exceptions:** 2025-02-21 he recovered a 1.2k opening loss and counts that as a win (EV-R-20250222-021-a). That is the reverse sequence, not a counterexample.
- **Support timing:** decision-time accounts 0, after the fact 6, posted live 0, on 4 dates · **Period:** 2025-02-10 to 2025-11-12

### KR-0810 · Satisfaction after a modest profit is treated as a failure of ambition
- **Statement:** On 2024-11-15 he stopped after 1.1k "因為我唔想炒, 又覺得1.1k 賺夠" (‘because I didn't want to trade and felt 1.1k was enough’). He called this ‘really unacceptable’, noted "琴日戰意完全無" (‘yesterday I had no fighting spirit at all’) with only 600 shares on two good plays, and drew a general lesson: "通常D 咩人會走入平原期, 就係自我滿足既人" (‘the people who plateau are the self-satisfied ones’). On 2025-01-30 he said "my problem is : Im too lazy ! if i stay in the game.. actually may be 7k 8k day".
- **Type:** practice (self-standard)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — two dates, retrospective. The "3-5k" and "7-8k" potentials are his own hindsight estimates.
- **Applies when:** good-opportunity days. **Does not apply / limits:** on poor days a small result is endorsed (KR-0802). See CON-063 for the tension with "money is not important".
- **Evidence:** EV-R-20241116-001-a, EV-R-20241116-019-a, EV-R-20241116-023-a, EV-R-20241116-026-a, EV-R-20250131-038-a, EV-R-20241226-011-a (the size he "主觀認為夠大, 唔敢再加" = ‘subjectively thinks is big enough and dares not add to’ vs what the market offered)
- **Counterexamples / exceptions:** none found. Searched: 賺夠|enough|戰意|lazy.
- **Support timing:** decision-time accounts 0, after the fact 6, posted live 0, on 3 dates · **Period:** 2024-11-15 to 2025-01-30

### KR-0811 · Hesitation from missing information is fixed by preparation, not willpower
- **Statement:** When Oliver hesitated at a capitulation low because he could not find the news and "有少少驚佢破產news" (‘was a little afraid of bankruptcy news’), he said "搞到猶豫左" (‘it made me hesitate’). His remedy was practical: knowing the news gives "心入面有個底" (‘a baseline in mind’), and he planned to upgrade his news service. In another case he shorted without checking the news and called the trade a mistake.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** LOW — the hesitation is stated on one date. News-checking as a remedy is stated on 2 dates (2025-07-17, 2025-11-10).
- **Applies when:** capitulation and gap trades where news decides whether a bounce is plausible. **Does not apply / limits:** narrow evidence base.
- **Evidence:** EV-R-20250718-043-a, EV-R-20251111-007-a, EV-R-20251111-011-a, EV-R-20240909-013-b · **Charts:** IMG-ef85ab3fe032
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 1, after the fact 3, posted live 0, on 3 dates · **Period:** 2024-09-06 to 2025-11-10

### D. Discipline: following the plan, waiting, playing the easy game

### KR-0812 · A day is judged by whether the process was followed, not by P&L
- **Statement:** Oliver measures success by execution of his system: "I don't need to make money, this is not my job / need/ requirement ... follow plan= successful day" (premarket self-talk after two losing days, 2025-03-06); "money is not important... I just really need to manage the trade well, then the result just let the market decide" (2024-10-17); on 2024-10-09 fixing overtrading "mean successful day". In November 2025 he adopted a remark from another trader: a few hundred dollars "完全唔值一回事" (‘doesn't matter at all’); "重點係今日我做既事岩唔岩, 同有無進步" (‘what matters is whether what I did today was right and whether I improved’).
- **Type:** practice (evaluation stance)
- **Classification:** EXPLICIT · **Confidence:** HIGH — direct statements on 5 separate dates (2024-10-09, 2024-10-17, 2025-02-21, 2025-03-06, 2025-11-12). One is premarket self-talk reported in the review (tagged PRE_DECISION).
- **Applies when:** evaluating days and trades, especially after losses. **Does not apply / limits:** he limits it himself. The loss "唔可以超出某個身家既%" (‘cannot exceed a certain % of net worth’), and the mindset assumes a real edge and consistent profitability; it is not a way to console oneself after a huge loss (EV-R-20251113-014-a). He still benchmarks P&L against the opportunity set (CON-063).
- **Evidence:** EV-R-20241010-001-e, EV-R-20241018-014-a, EV-R-20250222-021-a, EV-R-20250307-004-a, EV-R-20251113-007-a, EV-R-20251113-018-a, EV-R-20251113-014-a
- **Counterexamples / exceptions:** EV-R-20241116-019-a and EV-R-20241116-023-a (P&L-against-opportunity self-criticism; see CON-063).
- **Support timing:** decision-time accounts 1, after the fact 6, posted live 0, on 5 dates · **Period:** 2024-10-09 to 2025-11-12

### KR-0813 · Plan in ‘if X, then Y’ scenarios and know which situation you are waiting for
- **Statement:** Oliver writes plans as conditional scenarios: "just if xxx, then xxx / happen, then play" and "you should know what situation is the best you are waiting for". In premarket he sketches several scenarios with rough probabilities rather than one prediction ("this is trader mind").
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — conditional planning is stated on 2025-06-23 and shown in premarket charts (2025-01-02, 2025-01-06). Few explicit statements of the principle itself.
- **Applies when:** premarket preparation and alerts. **Does not apply / limits:** he does not say how strictly he refuses trades that fall outside the written scenarios. Conditional plans can still fail (e.g. the planned add on QSI did not trigger, EV-R-20250107-041-a).
- **Evidence:** EV-R-20250624-025-a, EV-R-20250624-027-a, EV-R-20250107-036-a, EV-R-20250106-010-a · **Charts:** IMG-fc18ac7c6143, IMG-dba5f6a356a1
- **Counterexamples / exceptions:** EV-R-20250128-012-a ("SMR 雙底我無諗, 沖左入去" = ‘at the SMR double bottom I didn't think, I just rushed in’).
- **Support timing:** decision-time accounts 2, after the fact 2, posted live 0, on 3 dates · **Period:** 2025-01-02 to 2025-06-23

### KR-0814 · Play the "easy mode": stick to your own easy-money setups and in-play stocks
- **Statement:** Oliver's rule 1 is to "Find Easy and In play stock to trade". He tells himself and readers "trading can be easy... don't play the hard mode", and asks whether you want to make money or to prove you are smart. When he loses outside his strengths he goes back to "focus more on what I m good at" (e.g. the "goose play" is still "black magic" for him).
- **Type:** preference
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on 5 separate dates (2024-09-20, 2024-10-09, 2024-12-19, 2025-06-25, 2025-07-08).
- **Applies when:** choosing which trades to take. **Does not apply / limits:** he also deliberately builds new playbooks (daily over-extended, home-run trades, long-side breakouts) and accepts small losses while learning (KR-0805). "Easy" grows as his skills grow.
- **Evidence:** EV-R-20241010-001-a, EV-R-20240922-014-a, EV-R-20241220-044-a, EV-R-20250626-002-a, EV-R-20250709-011-a
- **Counterexamples / exceptions:** EV-R-20241226-009-a (goal to become a "home run trader" as well as an "easy money trader"); EV-R-20250506-002-a (wants a more varied playbook). Both widen the playbook rather than contradict the principle.
- **Support timing:** decision-time accounts 0, after the fact 5, posted live 0, on 5 dates · **Period:** 2024-09-20 to 2025-07-08

### KR-0815 · On A+ opportunities discipline means aggression: "killer mode", size and holding
- **Statement:** For Oliver, discipline is not only restraint. When an A+ opportunity appears he says he must switch to "killer mode" (high alertness, larger size, hold longer). He also says ‘to have a good day ... just one opp, and you need to size in and 把握 (seize it)’. After two oversize losses he added that he must define "what I really want to see in order to get huge size".
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated on 2025-02-19, 2025-03-06 and 2025-11-13, plus the 2024-12-26 goal of a home-run playbook. All retrospective.
- **Applies when:** setups he grades A+. **Does not apply / limits:** low-opportunity days (KR-0802). Sizing mechanics are in `Risk_Management.md`.
- **Evidence:** EV-R-20250307-022-a, EV-R-20251114-015-a, EV-R-20250220-017-a, EV-R-20241226-009-a, EV-R-20241220-044-a
- **Counterexamples / exceptions:** under-sizing on good setups on 8 dates (catalogue row 6); EV-R-20250724-040-a.
- **Support timing:** decision-time accounts 0, after the fact 5, posted live 0, on 5 dates · **Period:** 2024-12-19 to 2025-11-13

### KR-0816 · Stubbornness about direction is a named psychological error; adapt the bias to the market
- **Statement:** Oliver diagnoses his own short bias ("我先發覺我是如此short bias" = ‘only then did I realise how short-biased I am’, 2024-10-23). He calls failure to switch "仲未轉到切mindset" (‘I still haven't switched my mindset’) and says he felt "ashamed" (2024-11-08). He warns "don't be too stubborn / bull and bear can earn" (2025-02-07), says he must "change mindset find more long side breakout" (2025-05-27), and diagnoses that "my overal bias affect my intraday decision make me fomo" (2025-10-15). In general: "actively adapt the market is key to consistent profitable".
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated about himself on 6 separate dates, and as a general warning to readers on 2025-07-09.
- **Applies when:** a market regime shifts (strong bull phases in Oct-Nov 2024, Feb 2025 and May-July 2025). **Does not apply / limits:** he does not intend a full method change; he aims for something like 60/40 rather than 80/20 short/long (EV-R-20241024-025-a). Regime reading itself belongs to the market-context methodology.
- **Evidence:** EV-R-20241024-001-a, EV-R-20241024-003-a, EV-R-20241024-007-a, EV-R-20241024-025-a, EV-R-20241111-033-a, EV-R-20250208-024-a, EV-R-20250208-028-a, EV-R-20250528-022-a, EV-R-20250710-016-a, EV-R-20251016-033-a, EV-R-20241031-017-a, EV-R-20241029-021-a
- **Counterexamples / exceptions:** none found in which he endorses holding a bias against the tape. Searched: bias|stubborn|mindset|心態.
- **Support timing:** decision-time accounts 0, after the fact 12, posted live 0, on 8 dates · **Period:** 2024-10-23 to 2025-10-15

### E. Fatigue, stopping and trading hours

### KR-0817 · Fatigue and poor mental state lead to uncontrolled trading; the stated fix is rest or not trading
- **Statement:** Oliver links tiredness directly to loss of control: "today so fucking tired ... i just trading out of control, what i need to improve, is to really take a rest" (2025-05-20). Self-control "要靠精神力" (‘depends on mental energy’), and in the moment "要好高既自我控制力" (‘you need very high self-control’). Citing a course video on sleep, he says avoiding trading on very tired days saves a lot of money. On other low-state days he traded little or not at all (2024-10-07 for personal reasons, 2025-01-30, 2025-10-22). After illness, tiredness or travel he needs extra days to regain focus, reaction speed and breadth of attention (2025-11-12).
- **Type:** context-dependent (condition for reducing or stopping)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated on 3 dates (2025-05-20, 2025-11-12, plus 2024-11-07 on late-night trading costing sleep). Behaviour on low-state days is reported on 3 more. All retrospective.
- **Applies when:** sleep loss, illness, personal commitments, travel. **Does not apply / limits:** not trading on a low-state day also cost him missed trades (2024-10-07: "be professional 真係唔要得" = ‘really not good enough at being professional’; "I missed a lot"). He wants to be professional on those days, not simply absent.
- **Evidence:** EV-R-20250521-001-a, EV-R-20250521-002-a, EV-R-20250521-004-a, EV-R-20250521-008-a, EV-R-20250521-010-a, EV-R-20251113-004-a, EV-R-20241108-019-a, EV-R-20241008-001-a, EV-R-20241008-002-a, EV-R-20250131-030-a, EV-R-20251023-002-a, EV-R-20251018-001-a · **Charts:** IMG-412b88cd1361
- **Counterexamples / exceptions:** EV-R-20250522-027-a (tired, shut down and missed the best trade of 2025-05-21). This is consistent with the principle but shows its cost.
- **Support timing:** decision-time accounts 0, after the fact 12, posted live 0, on 7 dates · **Period:** 2024-10-07 to 2025-11-12

### KR-0818 · When to stop for the day depends on the opportunity set: leave early on poor days, stay on good days
- **Statement:** Oliver criticises his own habit of trading to 11:30-12:00 on poor days and finishing early on good days: "唔好炒就炒到US time 11:30 -12:00 / 好炒就勁快收工... 呢個做法超差的" (‘when it's poor I trade until 11:30-12:00 US time, when it's good I finish super early... this practice is terrible’, 2024-11-15). By mid-2025 he describes a normal self-limit of about 10:30 and leaving at 10:30 when nothing is there. He also shut down early to cap an intraday drawdown (2025-11-12).
- **Type:** context-dependent
- **Classification:** CONTEXT_DEPENDENT · **Confidence:** MEDIUM — stated on 2024-11-15 and implied by practice reported on 2025-06-13, 2025-07-11 and 2025-11-12. The hour limits changed over time (CON-060).
- **Applies when:** deciding whether to continue after the first hour. **Does not apply / limits:** strong names still showing volume near their lows. He says "don't give up" on them (EV-R-20250613-002-a) and should "keep watching" stocks that show strength (EV-R-20250708-010-a).
- **Evidence:** EV-R-20241116-004-a, EV-R-20250614-004-a, EV-R-20250714-012-a, EV-R-20251113-002-d, EV-R-20240822-001-a, EV-R-20240822-008-a, EV-R-20250131-038-a
- **Counterexamples / exceptions:** EV-R-20250714-009-a (scalped profitably until about 3 pm while chatting, beyond his normal limit); in July 2025 he lists "trade more time" among the things he is adding (EV-R-20250714-012-a, EV-R-20250714-016-a; see KR-1119).
- **Support timing:** decision-time accounts 0, after the fact 7, posted live 0, on 6 dates · **Period:** 2024-08-21 to 2025-11-12

### KR-0819 · Absence, laziness and distraction cause most of the misses he regrets
- **Statement:** Oliver attributes many missed easy trades to not being at the screen or not paying attention. He switched the computer off before the move on 9 dates (e.g. "I missed it because ... I already turn off my computer"). He was "lazy" or "too slow to change stock" on 6 dates (e.g. "why I missed, because im lazy", "too lazy too slow"). He was distracted on 3 dates ("too exited.. then take the short profit, then talk in discord"; exiting CLF because his attention was on MQ; missing PLUG while trading TLRY).
- **Type:** practice (self-diagnosed failure mode)
- **Classification:** EXPLICIT · **Confidence:** HIGH — his own statements on 15+ separate dates.
- **Applies when:** reviewing missed in-playbook trades. **Does not apply / limits:** the share of misses is not measured: 45 of the 95 missed-trade records give no cause, so "most" in the title is not shown. Remedies are sparse. They are: start earlier than 9:15 because "not enough time for prep", keep watching strong or high-volume names, set alerts (an alert did not help when the computer was off, 2025-10-07).
- **Evidence:** EV-R-20240822-001-a, EV-R-20240913-009-a, EV-R-20241015-002-a, EV-R-20250522-027-a, EV-R-20250611-010-a, EV-R-20250613-001-a, EV-R-20251008-057-a, EV-R-20240926-020-a, EV-R-20241008-042-a, EV-R-20241023-015-a, EV-R-20250829-004-a, EV-R-20250829-015-a, EV-R-20240909-013-a, EV-R-20241106-038-a · **Charts:** IMG-c0e587b05cd1, IMG-0e6611066d48, IMG-8e0f6a140f06
- **Counterexamples / exceptions:** chatting in Discord kept him at the screen and let him catch a trade (EV-R-20250522-023-a), and chatting while scalping was profitable (EV-R-20250714-009-a). Chat is not uniformly harmful.
- **Support timing:** decision-time accounts 1, after the fact 13, posted live 0, on 13 dates · **Period:** 2024-08-21 to 2025-10-07

### F. Adaptation after losses and wins

### KR-0820 · After losses: smaller size, easy trades only, process-only goals, rest and deeper review
- **Statement:** The documented responses to losses are: sizing down to 500 shares or 400-600 "test lot" on a "defense day" (2024-10-21, 2024-11-11); scalping "easy chop with small size" after a large opening loss (2025-03-04); premarket self-talk that "I don't need to make money" after two losing days (2025-03-06); "just take a rest and realize the problem, and need to be more careful today" (2025-01-13); a video review in more depth because the day lost money (2024-09-13); a separate write-up of ‘my routine and practice after big lost’ (2025-02-06, posted in a channel not in the archive); and "focus back on my process to come back" (2025-11-12).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — consistent responses described on 8 separate dates.
- **Applies when:** after a large single loss or a losing streak. **Does not apply / limits:** he criticises carrying the previous day's loss into an A-grade setup (KR-0807; CON-062). The 2025-02-06 routine itself is not in the archive (evidence gap). Mechanical loss limits are in `Risk_Management.md`.
- **Evidence:** EV-R-20241022-002-a, EV-R-20241112-013-a, EV-R-20250305-025-a, EV-R-20250307-004-a, EV-R-20250114-010-a, EV-R-20240914-001-a, EV-R-20250207-001-a, EV-R-20251113-003-a, EV-R-20250329-026-a (written reviews paused while "lost so many days")
- **Counterexamples / exceptions:** EV-R-20250614-004-a (traded on after -400 and lost 1000 on a streak day).
- **Support timing:** decision-time accounts 1, after the fact 8, posted live 0, on 9 dates · **Period:** 2024-09-13 to 2025-11-12

### KR-0821 · Knowing when the strategy does not work protects the mindset; in dull periods trade smaller or step away
- **Statement:** After three losing days in June 2025 Oliver said a trader must know in detail when the strategy works and when it does not. Without that, "你會諗: 係唔係我技術問題?? 心理問題??? 開始驚之後仲有無能力賺錢" (‘you will think: is it my technique? my psychology? and start fearing whether you can still make money’). With it, losing 200-300 on a bad day "傷害性不大" (‘does little harm’). In dull pre-earnings periods he would rather step away and "好好享受人生" ("enjoy life"), and "If nothing news really standout, then we should be patient and wait".
- **Type:** context-dependent (condition for reducing exposure)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated on 2025-06-13 and 2025-06-25, with consistent remarks on 2025-10-27 and 2025-11-10. All retrospective.
- **Applies when:** news-less, low-volatility periods. **Does not apply / limits:** the dollar figures are his own examples. The mechanical "max stop C" rule for boring days is in `Risk_Management.md` (EV-R-20250429-019-a, EV-R-20250501-006-a).
- **Evidence:** EV-R-20250614-005-a, EV-R-20250614-006-a, EV-R-20250614-008-a, EV-R-20250614-009-a, EV-R-20250626-007-a, EV-R-20251028-001-a, EV-R-20251111-019-a · **Charts:** IMG-b07c81557104
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 0, after the fact 7, posted live 0, on 4 dates · **Period:** 2025-06-13 to 2025-11-10

### G. Self-review practice and the framing of mistakes

### KR-0822 · Written review after every session, including missed trades, letter grades and deeper review after losing days
- **Statement:** Oliver reviews about two thirds of sessions in writing: the review channel has evidence for 217 of the 322 US sessions from 2024-08-19 to 2025-11-28 (67%). Thin months are December 2024 (9 of 21), March 2025 (7 of 21), April 2025 (10 of 21), August 2025 (7 of 21) and November 2025 (6 of 19). Reviews list missed trades as well as taken ones and keep them as a reference database of cases. He grades separately: "idea A+, trade management C"; a timed self-grading table for 9:30-10:30 with columns "Easy Stock only", "Selectivity by EV (Daily>Intraday)" and ‘Conscious bar Vol/Stop’; an "A grade" for staying patient after a loss. Losing days get deeper review, for example by video.
- **Type:** practice
- **Classification:** OBSERVED · **Confidence:** HIGH — the review practice itself is directly observable across the archive; grading appears on several dates.
- **Applies when:** after every session. **Does not apply / limits:** reviews are written after the outcome and focus on lessons, so they over-represent mistakes and hindsight-best trades. Some review content lives in Patreon posts or another channel that is not in the archive (EV-R-20241009-001-a "如何有效地控制Bad Day" = ‘how to control a bad day effectively’, EV-R-20250207-001-a).
- **Evidence:** EV-R-20241114-002-a, EV-R-20250226-029-a, EV-R-20250222-021-a, EV-R-20240914-001-a, EV-R-20240909-014-a, EV-R-20241218-022-a (missed trade reviewed by replaying the session in the trading sim) · **Charts:** IMG-a503f8522b82
- **Counterexamples / exceptions:** gaps in reviews during losing streaks (EV-R-20250329-026-a) and "Today no review" days (EV-R-20250626-001-a).
- **Support timing:** decision-time accounts 0, after the fact 6, posted live 0, on 6 dates · **Period:** 2024-09-06 to 2025-02-25

### KR-0823 · Fix behaviour with designed habits and deliberate practice, not reminders
- **Statement:** Oliver says reminding himself does not work: "無論我自己幾想多提自己要計/諗EV ... 最後都係無做到" (‘however much I remind myself to calculate EV ... in the end I don't do it’). Reminders "唔撚適合人性" (‘don't suit human nature’), so he designs concrete habits instead, such as asking during chart analysis what percentage chance each path has. If a fix has no effect after one or two weeks he re-analyses it. He calls this deliberate practice and says it fixes "好多人性問題" (‘many human-nature problems’) over a year or two. Later examples: a habit of checking volume after entry (2025-07-14); deliberate practice in waiting for the best leg and controlling volume (2025-07-21, 2025-07-23); selectivity practice credited with raising his win rate (2025-09-27); replaying missed trades in the trading sim at real size to "feel the big vol and big profit" (2025-10-14).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on 7 separate dates from 2024-11-13 to 2025-10-14.
- **Applies when:** any recurring mistake. **Does not apply / limits:** effectiveness is self-reported. The win-rate change is his own journal-app figure (KR-0826).
- **Evidence:** EV-R-20241114-002-a, EV-R-20241114-006-a, EV-R-20241114-013-a, EV-R-20241226-001-a, EV-R-20250715-009-a, EV-R-20250715-012-a, EV-R-20250722-047-a, EV-R-20250724-035-a, EV-S-20250927-012-a, EV-R-20251015-030-a · **Charts:** IMG-a503f8522b82
- **Counterexamples / exceptions:** the holding problem persisted despite "practice 1000 time" (EV-R-20250728-020-a).
- **Support timing:** decision-time accounts 0, after the fact 10, posted live 0, on 7 dates · **Period:** 2024-11-13 to 2025-10-14

### KR-0824 · How he frames mistakes: name them bluntly, take the lesson, reset immediately
- **Statement:** Oliver names his own errors in harsh slang ("on9" / "on99" = stupid, "so stupid", "old mistake", "好廢" = useless) but treats them as information. "this lost actually is good for me -> prove im wrong -> i can find where I missed out -> improve my skill". He accepts being stopped as "just part of the game", and accepts platform failures because "when trading for enough long time.. everything can happen". In October 2025 he used an NBA analogy: every player turns the ball over; the professional skill is "要立即發現原來岩岩有失誤 / 從而叫timeout" (‘to notice at once that you just made an error, and so call a timeout’). He contrasts this with beginners: "新手經常->失控->想追->失控->懷疑人生" (‘beginners often go out of control, want to chase, go out of control again, and doubt their whole life’).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated on 5+ separate dates (2025-01-21, 2025-02-21, 2025-02-28, 2025-08-13, 2025-10-15, 2025-11-12).
- **Applies when:** after any mistake. **Does not apply / limits:** the "timeout" idea is not tied to a concrete intraday stop rule in the text.
- **Evidence:** EV-R-20250301-025-a, EV-R-20250122-015-a, EV-R-20250222-017-a, EV-R-20251016-035-a, EV-R-20251016-039-a, EV-R-20251113-009-a, EV-R-20250814-037-a, EV-R-20240924-009-a · **Charts:** IMG-a7b90b5c5e56, IMG-817078095005
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 0, after the fact 8, posted live 0, on 7 dates · **Period:** 2024-09-23 to 2025-11-12

### KR-0825 · Separate skill from luck, and judge results against what the market allowed
- **Statement:** Oliver rates whether a win came from skill or luck ("I won't say 100% from luck, may be 5050 ... normally, I know my win almost 90% from skill"). He wants "the result mostly come from the skill (80%)" when sizing up, and accepts that results do not always match quality ("this is life"). He benchmarks performance against the environment: a small month is not necessarily poor work if opportunity shrank, and a large one may still be under-performance ("有時你賺得少, 唔代表你做得差 / 賺得多又唔代表你做得好" = ‘sometimes earning little doesn't mean you did badly; earning a lot doesn't mean you did well’).
- **Type:** practice (evaluation stance)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — skill/luck attribution on 4 dates (2024-08-26, 2024-11-18, 2024-12-11, 2025-11-10), environment benchmarking on 2 (2024-11-15, 2025-11-24). The percentages are his own estimates.
- **Applies when:** reviewing wins and monthly results. **Does not apply / limits:** no measured skill/luck split exists.
- **Evidence:** EV-R-20240827-011-a, EV-R-20240827-014-a, EV-R-20241119-035-a, EV-R-20241212-038-a, EV-R-20251125-018-a, EV-R-20251125-020-a, EV-R-20251125-022-a, EV-R-20241116-023-a
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 0, after the fact 8, posted live 0, on 5 dates · **Period:** 2024-08-26 to 2025-11-24

### KR-0826 · Win rate is de-emphasised; holding winners and reward-to-risk matter more
- **Statement:** Oliver says he "不嬲都好少理同check" (‘has always rarely cared about or checked’) his win rate. In May 2025 he put it at ‘30-something percent’, saying win or loss matters less than holding winners for reward-to-risk. In September 2025 he found journal-app figures of 43-45% and credited selectivity practice.
- **Type:** preference
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — two dates. The win-rate figures are his own journal screenshots (3-month tab 45%, 1-month 43%) and the counting basis is not shown, so they are UNVERIFIED as statistics.
- **Applies when:** self-evaluation. **Does not apply / limits:** no independent trade-level win rate can be computed from the archive. Of 288 taken trades, 154 have an unknown result.
- **Evidence:** EV-R-20250507-045-a, EV-S-20250927-005-a, EV-S-20250927-008-a, EV-S-20250927-010-a, EV-S-20250927-012-a · **Charts:** IMG-4c33babaa8ee, IMG-6b340e648cbf
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 0, after the fact 5, posted live 0, on 2 dates · **Period:** 2025-05-06 to 2025-09-27

### H. Teaching: what Oliver tells students about psychology

### KR-0827 · Lessons for students: start with the easiest setup, define your own easy money, no chart no trade
- **Statement:** These lessons are addressed to students or readers, not only to himself. "I suggest beginner only stick to what easy breakout first"; "please define what is yours easy money, and stick with it / and size up" (‘my easy is not yours’ in substance); "no chart, no trade" in reply to a student's question about scalping on Level 2; "if you trade capi and keep losing, please study your past chart capitulation play" and count how many you missed. He warns that beginners lose control and chase (KR-0824).
- **Type:** practice (teaching)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — 4 dates, in both channels.
- **Applies when:** advice to less experienced traders. **Does not apply / limits:** these are teaching statements. They match his own practice (KR-0814) but are not evidence of how he trades.
- **Evidence:** EV-R-20240925-023-a, EV-R-20241220-044-a, EV-S-20250925-016-a, EV-R-20250725-011-a, EV-R-20251016-035-a
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 0, after the fact 5, posted live 0, on 5 dates · **Period:** 2024-09-24 to 2025-10-15

### KR-0828 · Coaching stance: reflective questions instead of verdicts; the student's own sense of coherence comes first
- **Statement:** When a student asked him to judge a strategy by its returns, Oliver declined: "我唔係judge 或比答案你" (‘I'm not judging or giving you the answer’). He listed questions to reflect on instead (which regime it suits, whether a few months of data overfit, backtest history, size of risk and maximum loss). He added that judging by return alone often reflects a novice's limited understanding. When a student said "有感覺了" ("I've got the feel"), he approved ("掂") and said what matters most is that the approach makes sense to the student.
- **Type:** practice (teaching)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — two dates (2025-02-13, 2025-11-03).
- **Applies when:** student questions about results or methods. **Does not apply / limits:** teaching stance, not a trading rule.
- **Evidence:** EV-S-20251103-001-a, EV-S-20251103-004-a, EV-S-20250213-002-a, EV-S-20250212-002-a
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 0, after the fact 4, posted live 0, on 3 dates · **Period:** 2025-02-12 to 2025-11-03

### KR-0829 · Oliver protects his own energy in teaching to avoid burnout
- **Statement:** Oliver stopped answering questions one by one because "時間有限 ... 確保自己唔好burn out/overwhelming by question" (‘time is limited ... to make sure I don't burn out or get overwhelmed by questions’). He reserves detailed replies for the monthly live meeting.
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — stated directly on 2 separate dates (2025-01-06, 2025-01-15).
- **Applies when:** the teaching workload in the student channel. **Does not apply / limits:** this concerns his teaching role. It links to trading only through his stated view that mental energy limits self-control (KR-0817).
- **Evidence:** EV-S-20250106-004-a, EV-S-20250115-005-a
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 2, after the fact 0, posted live 0, on 2 dates · **Period:** 2025-01-06 to 2025-01-15

## Student self-reports (not evidence of Oliver's method)

Students describe their own psychology in playbook documents and chat: a first trade that "was really just gambling, HOPING it will drop" (EV-S-20250115-010-g); a peer with the same habit of shorting the first candle on a daily bias (EV-S-20250115-012-a); an entry admitted as "FOMOed" (EV-S-20250214-001-h); a "panic closed" exit (EV-S-20250304-001-k); and accepting responsibility despite hindsight (EV-S-20250130-001-c). No Oliver reply in the archive confirms or corrects these specific self-diagnoses. His only responses are general encouragement (EV-S-20250212-002-a, EV-S-20250213-002-a). They are classified UNVERIFIED and are not used to support any principle above.

## Catalogue of recurring execution and psychological mistakes

Denominators: **trades** = taken trades with a recorded mistake (86 of 288 taken trades); **dates** = trading dates on which Oliver documents the mistake (out of 217 trading dates with review-channel evidence, 2024-08-19 to 2025-11-24). Categories overlap: one trade can appear in several rows. Counts are lower bounds, because Oliver often writes ‘many mistakes’ without itemising. Where a row has no trade count, the mistake is described at day level without identifiable trades. All support is retrospective unless noted.

| # | Mistake | Oliver's wording (original; gloss) | Documented occurrences | Documented remedy | Evidence IDs |
|---|---|---|---|---|---|
| 1 | Not holding winners; exiting or cutting size too early | "I short 18, but can't hold / this is my main problem"; "入場點令, 但坐唔到" (entry right, but I can't sit); "i cut my size very quick to underperformance" | 32 of 86 trades; 29 of 217 dates; 2024-10-01 to 2025-11-24 (e.g. 2024-10-01, 2024-10-03, 2024-10-22, 2025-02-07, 2025-02-20, 2025-07-14, 2025-07-25, 2025-08-13, 2025-10-07, 2025-11-24) | Trail the 2-minute bar low; check volume after entry; "killer mode" on A+; leave the last piece to the bar stop | EV-R-20241002-003-a, EV-R-20241002-004-a, EV-R-20250208-017-a, EV-R-20250715-008-a, EV-R-20250715-009-a, EV-R-20250728-015-a, EV-R-20250728-020-a, EV-R-20251008-040-a, EV-R-20250522-043-a |
| 2 | Counter-trend or premature entries, repeated against strength (shorting the front side, early capitulation attempts, shorting a resistance that keeps holding) | "I keep shorting front side lost a lot"; "I lost so many before the real turn"; "i keep shorting the pre market resistance" | 13 of 86 trades; 13 dates; 2024-09-30 to 2025-10-21 (2024-09-30, 2024-11-05, 2024-11-06, 2024-11-12, 2024-11-14, 2025-01-16, 2025-01-22, 2025-02-10, 2025-02-28, 2025-05-07, 2025-07-17, 2025-10-09, 2025-10-21) | Wait for the trend to turn; require price x2 and volume x2 before calling capitulation; a strong premarket bounce or a break of the premarket key level means "don't even think short" | EV-R-20241001-014-a, EV-R-20241113-005-a, EV-R-20250117-001-b, EV-R-20250211-011-a, EV-R-20250301-012-a, EV-R-20250301-022-a, EV-R-20250718-024-a, EV-R-20251022-005-a |
| 3 | Chasing an over-extended move / FOMO | "I chase over extended short at VSAT"; "so that I chase ALLY"; "我做左個好差既fomo" (I made a very bad FOMO trade); "my overal bias affect my intraday decision make me fomo" | 5 of 86 trades; 4 dates (2025-02-11, 2025-04-04, 2025-09-25, 2025-10-15) | "其實只要唔好追.. 就無事" (just don't chase and nothing happens); "any over extended run into S/R level, don't chase"; call a timeout and reset | EV-R-20250212-002-a, EV-R-20250212-004-a, EV-R-20250405-026-a, EV-R-20250926-019-a, EV-R-20251016-014-a, EV-R-20251016-020-a, EV-R-20251016-030-a, EV-R-20251016-033-a |
| 4 | Overtrading / trading out of control | "so that I clearly over trading !"; "Classic over trading day"; "over trading in boring day and lag day is stupid"; "i just trading out of control" | not itemised at trade level; 5 episodes on 6 of 217 dates (2024-10-08/09, 2025-04-02, 2025-05-16, 2025-05-20, 2025-11-12) | Trade only easy in-play stocks; make the fix the day's mission instead of P&L; no tape without a chart setup; rest; risk cap on boring days (`Risk_Management.md`) | EV-R-20241010-001-d, EV-R-20241010-001-e, EV-R-20250403-001-a, EV-R-20250403-003-a, EV-R-20250517-005-a, EV-R-20250521-002-a, EV-R-20251113-002-c, EV-S-20250925-019-a |
| 5 | Giving back an early gain | "lose back most of plrx profit"; "I keep losing it from scalping"; "lose almost all day"; "make my pnl drop to 500" | 4 dates (2025-02-10, 2025-02-14, 2025-06-18, 2025-11-12) | Shut down to control the drawdown; ask whether the process was wrong instead of regretting (2025-11-12 only) | EV-R-20250211-011-a, EV-R-20250218-030-a, EV-R-20250619-010-a, EV-R-20251113-002-c, EV-R-20251113-002-d, EV-R-20251113-009-a |
| 6 | Under-sizing good setups / lack of aggression | "So sad , both play I only play 600 share"; "琴日戰意完全無" (no fighting spirit yesterday); "because of yesterday i size down a lot" | 7 of 86 trades; 8 dates (2024-11-15, 2025-05-15, 2025-05-22, 2025-07-23, 2025-09-11, 2025-09-16, 2025-09-29, 2025-10-20) | "killer mode"; compare subjective "big enough" size with what the market offered (deliberate practice); define what must be seen for huge size | EV-R-20241116-019-a, EV-R-20250724-040-a, EV-R-20250912-026-a, EV-R-20250930-016-a, EV-R-20250307-022-a, EV-R-20241226-011-a |
| 7 | Fear, hesitation or a prior loss shaping the trade | "我怕左" (I got scared); "搞到猶豫左" (it made me hesitate); "if i didn't lose so many before this turn, I will hold longer"; "I scared to trade capitulation with news" | 7 dates (2024-09-06, 2024-11-12, 2025-05-15, 2025-07-17, 2025-07-23, 2025-08-13, 2025-10-09); overlaps rows 1 and 6 | Know the news beforehand; upgrade the news service; treat the setup's grade, not the previous loss, as the sizing input (inferred from his criticism) | EV-R-20240909-013-b, EV-R-20241113-005-a, EV-R-20250516-011-a, EV-R-20250718-043-a, EV-R-20250724-040-a, EV-R-20250814-037-a, EV-R-20251010-040-a |
| 8 | Stopping early or switching off, then missing the move | "I missed so many good opp after I end my day so earily"; "I already turn off my computer" | 9 dates (2024-08-21, 2024-09-12, 2024-10-14, 2024-11-15, 2025-01-30, 2025-05-21, 2025-06-10, 2025-06-12, 2025-10-07) | Build the habit of trading to 12:00 (2024-08); stay on good-stock days; "if something still high vol and stay near low, don't give up" | EV-R-20240822-001-a, EV-R-20240822-008-a, EV-R-20240913-009-a, EV-R-20241015-002-a, EV-R-20241116-004-a, EV-R-20250613-001-a, EV-R-20250613-002-a, EV-R-20251008-057-a |
| 9 | Laziness, thin preparation, slow to switch or giving up on a name | "why I missed , because im lazy"; "Im too lazy yesterday"; "too lazy too slow" | 6 dates (2024-09-25, 2024-10-07, 2024-10-22, 2025-01-30, 2025-07-07, 2025-08-28) | More prep than a 9:15 start allows; find more opportunities when the market is slow; keep watching a stock that shows strength | EV-R-20240926-020-a, EV-R-20241008-042-a, EV-R-20241023-015-a, EV-R-20250131-038-a, EV-R-20250708-010-a, EV-R-20250829-004-a, EV-R-20250829-015-a |
| 10 | Distraction (chat, another ticker) | "Im too exited.. then take the short profit, then talk in discord"; CLF exit ‘very stupid’ (attention on MQ) | 3 dates (2024-09-06, 2024-11-05, 2025-07-09); counter-cases on 2 dates where chat helped | none stated | EV-R-20240909-013-a, EV-R-20241106-038-a, EV-R-20250710-034-a; counter EV-R-20250522-023-a, EV-R-20250714-009-a |
| 11 | Directional bias not updated to the market | "我先發覺我是如此short bias" (only then did I realise how short-biased I am); "don't be too stubborn"; "have to change mindset" | 6 dates (2024-10-23, 2024-11-08, 2024-11-14, 2025-02-07, 2025-05-27, 2025-10-15) | Remind himself of long-bias possibilities (aim 60/40); read the market mood; learn more styles | EV-R-20241024-003-a, EV-R-20241024-007-a, EV-R-20241024-025-a, EV-R-20241111-033-a, EV-R-20241115-013-a, EV-R-20250208-028-a, EV-R-20250528-022-a, EV-R-20251016-033-a |
| 12 | Trading tired or in a poor state | "mental state so bad ... 完全唔想炒" (didn't want to trade at all); "so fucking tired ... trading out of control" | 6 dates (2024-10-07, 2024-11-07, 2025-01-30, 2025-05-20, 2025-05-21, 2025-10-22) | Rest; avoid trading very tired days; allow extra days to regain focus after illness or travel | EV-R-20241008-001-a, EV-R-20241108-019-a, EV-R-20250521-002-a, EV-R-20250521-008-a, EV-R-20250521-010-a, EV-R-20251023-002-a, EV-R-20251113-004-a |
| 13 | Oversizing relative to liquidity, or huge size without a defined standard | "this just only because i take too much size"; "i have to think more about what I really want to see in order to get huge size" | 9 of 86 trades; 9 dates (2024-11-06, 2024-11-14, 2024-12-09, 2024-12-11, 2025-01-27, 2025-02-19, 2025-04-02, 2025-05-22, 2025-11-10) | Check liquidity before sizing up; define the standard for huge size (mechanics: `Risk_Management.md`) | EV-R-20241107-015-a, EV-R-20250220-008-a, EV-R-20250220-017-a, EV-R-20250305-002-a, EV-R-20250128-036-a, EV-R-20250523-003-a |
| 14 | Rushing in without checking context (daily chart, news, premarket signals) | "SMR 雙底我無諗, 沖左入去" (didn't think, rushed in); ‘lack the big picture’; ZONE short without checking the news | 5 of 86 trades; 5 dates (2024-11-05, 2025-01-27, 2025-02-28, 2025-09-25, 2025-11-10) | Check the daily chart and news first; consider the big picture (daily, 15-minute) | EV-R-20241106-025-a, EV-R-20250128-012-a, EV-R-20250301-022-a, EV-R-20250925-057-a, EV-R-20251111-007-a, EV-R-20251111-011-a |
| 15 | Operational errors (lag, wrong ticker) and his reaction to them | "on99"; "But i started to easily accept what happened to me now"; ‘losing 1k is great luck amid bad luck’ (paraphrase) | 5 of 86 trades; 4 dates (2024-11-01, 2025-01-27, 2025-04-15, 2025-05-22) | Check platform version when lag appears; avoid wide-spread stocks when lagging; acceptance | EV-R-20250128-036-a, EV-R-20250222-017-a, EV-R-20250523-003-a, EV-R-20250523-007-a |

## Contradictions

### CON-060 · Trading hours: ‘trade longer’ vs ‘stop at 10:30’
- **Position A:** stopping early costs him trades. "I missed so many good opp after I end my day so earily ... I start to build new habit, hoping can trade until 12:00" (2024-08-21; EV-R-20240822-001-a, EV-R-20240822-008-a). Finishing early on good days is "超差" (terrible) (2024-11-15; EV-R-20241116-004-a). Misses after switching off appear on 9 dates (catalogue row 8).
- **Position B:** "平時係我炒到1030 都限制自己" (‘normally I limit myself to trading until 10:30’, 2025-07-11; EV-R-20250714-012-a). On a 2025-06 losing day, trading on from 10:30 to 11:30 turned -400 into -1000, and on another he left at 10:30 (EV-R-20250614-004-a). He shut down early to cap a drawdown (2025-11-12; EV-R-20251113-002-d).
- **Possible explanation:** conditional on the opportunity set, as he states himself on 2024-11-15: trade longer on good-stock days, stop early on poor ones. The default hours also changed over time, and in 2025-07 he said he would try trading to 1:30 while chatting with others (R-20250714-013).
- **Status:** EXPLAINED (condition-dependent and evolving). The current default at the end of the training period is not stated.

### CON-061 · "Don't chase" vs "chase short fast" as a planned high-EV play
- **Position A:** "any over extended run into S/R level, don't chase / 90% lose" (2025-10-15; EV-R-20251016-030-a); "i don't mind if i wont chase" (2025-02-14; EV-R-20250218-012-a); premarket refusal to chase a weak open (2025-01-02; EV-R-20250106-010-a).
- **Position B:** plan 3 for UPS: "opening drive breakdown pre market low chase short fast / these are my high EV play" (2025-01-30; EV-R-20250131-008-a); "break pre market and daily resistance chase long" (JOBY, 2025-08-04; EV-R-20250805-010-a); a chased short that earned "1.7k" (GPUS, 2025-10-09; EV-R-20251010-012-a).
- **Possible explanation:** "chase" covers two different things: (1) a fast entry on a fresh break of a key level at the start of a move, which is a planned setup, and (2) entering after the move has already extended into a level, which is the disqualified behaviour. A setup difference, not a change of view. **Charts:** IMG-21b47209825b, IMG-06c7a45bff1c, IMG-d403378c0fef.
- **Status:** EXPLAINED.

### CON-062 · Sizing down after losses: endorsed vs criticised
- **Position A (endorsed):** sizing down to 500 shares and test lots on low-opportunity days (2024-10-21, 2024-11-11; EV-R-20241022-002-a, EV-R-20241112-013-a); scalping small after a big opening loss (2025-03-04; EV-R-20250305-025-a); "無機會時咪收細D" (‘when there is no opportunity, just go smaller’, 2025-06-13; EV-R-20250614-008-a).
- **Position B (criticised):** "because of yesterday i size down a lot in ixhl ... can be 20k day" (2025-07-23; EV-R-20250724-040-a); holding shorter because of earlier losses (2024-11-12; EV-R-20241113-005-a); a smaller first leg because he was shaken (2025-10-09; EV-R-20251010-040-a).
- **Possible explanation:** reducing size because conditions are poor is endorsed; reducing size on an A-grade setup because of an earlier loss is criticised. Oliver does not state this distinction himself, and in the moment the two may be hard to tell apart.
- **Status:** OPEN (no explicit rule for separating the two).
- **Later evidence:** no new evidence. No later evidence on reducing size after a loss.

### CON-063 · "Money is not important" vs criticism of P&L shortfall
- **Position A:** "money is not important" (2024-10-17; EV-R-20241018-014-a); "follow plan= successful day" (2025-03-06; EV-R-20250307-004-a); a few hundred dollars "完全唔值一回事" (‘doesn't matter at all’, 2025-11-12; EV-R-20251113-007-a).
- **Position B:** "Super under performance yesterday by opportunity set ... 3k-5k should be easy to reach" (2024-11-15; EV-R-20241116-019-a, EV-R-20241116-023-a); "if i stay in the game.. actually may be 7k 8k day" (2025-01-30; EV-R-20250131-038-a).
- **Possible explanation:** the shortfall is measured against what the opportunity set allowed, which makes it a measure of execution rather than an absolute P&L target. This is consistent with his environment benchmarking (KR-0825). The tension is in wording, not in substance.
- **Status:** EXPLAINED.

## Open questions and evidence gaps

- **Retrospective bias.** About 89% of the psychology evidence (486 of 545 records) is RETROSPECTIVE or POST_OUTCOME. Decision-time accounts of his emotional state during execution are rare (45 DURING_EXECUTION, 14 PRE_DECISION records, many of them reported later in reviews).
- **Missing documents.** "如何有效地控制Bad Day" (how to control a bad day effectively; Patreon, EV-R-20241009-001-a) and the 2025-02-06 ‘routine and practice after big lost’ (another channel, EV-R-20250207-001-a) are not in the archive. Both are likely central to loss adaptation.
- **Revenge trading.** The concept is not named. It is unclear whether reactive re-entries (e.g. ALLY 2025-04-04) are rare or simply not labelled.
- **No intraday give-back or consecutive-loss stop rule** is stated in psychological terms. The 2025-11-12 shutdown was ad hoc. Mechanical limits, if any, are in `Risk_Management.md`.
- **Whether the holding problem improved** cannot be measured. Exit-quality data are hindsight-based and P&L figures are self-reported.
- **Win-rate and P&L figures** are Oliver's own (journal-app screenshots, round numbers in text) and cannot be verified against executions.
- **Overtrading frequency** cannot be counted at trade level, because the overtrades are not itemised.
- ESC-VB-R-2025-10-e-01 (CRML chart marks, alert level 26.2 or 26.5) is RESOLVED: the alert was 26.5, as he states, and the line he drew marks the low near 26.2. It does not affect KR-0804, which rests on text.

<!-- later-evidence:start topic -->
## Later evidence (December 2025 to June 2026)

The rules above were frozen on evidence up to 30 November 2025. They were compared with the later months through the 60 master rules ([Holdout_Rule_Check.md](../06_Validation/Holdout_Rule_Check.md)); a rule that is not listed here gained nothing new. New rules: [Later_Evidence.md](Later_Evidence.md), [Support_After_a_Fall.md](Support_After_a_Fall.md).

| Rules here | What the later months add | Source |
|---|---|---|
| KR-0818 | **Through KR-0012.** A choppy range can end his day after a productive morning; yet a name without a smooth move can also be scalped all day in small slices. | EV-R-20251217-031-a, EV-R-20251217-033-a, EV-R-20260113-003-a, EV-S-20260320-068-a |
| KR-0814, KR-0800, KR-0827 | **Through KR-0020.** A development order: master one easy money setup and add size to it before adding other playbooks. A new style such as swing would have to be traded smaller. | EV-S-20260607-007-a, EV-S-20260607-012-a, EV-S-20260319-066-a, EV-S-20260320-047-a |
| KR-0813 | **Through KR-0035.** Prepared plans can be two-sided (long above, short below a range). A watchlist sheet also carries a market view and a day-level risk grade. | EV-R-20251205-047-a, EV-R-20260130-008-a, EV-R-20260310-010-a, EV-R-20260310-014-a |
| KR-0806 | **Through KR-0073.** A further reconciliation: set the potential reward before entry, then keep the bar stop while far from it and tighten near it. He calls a 1-minute stop too tight on big movers. | EV-R-20260227-012-a, EV-R-20260313-005-a, EV-R-20260410-006-a, EV-R-20260214-008-a |
| KR-0822 | **Through KR-0085.** Reviews lapsed around April 2026: he says he was too lazy about journalling and trading. In June he says he is inclined to drop the weekend review. | EV-R-20260109-002-a, EV-R-20251216-003-a, EV-R-20260410-010-a, EV-R-20260421-012-a |
| KR-0805, KR-0819 | **Through KR-0087.** Misses also come from no shares to borrow, a platform update, and attention on another name. He calls leaving DCH for another stock a big mistake. | EV-R-20260311-006-a, EV-R-20260319-006-a, EV-R-20251209-003-a, EV-R-20260130-015-a |
| KR-0806, KR-0800, KR-0804, KR-0816 | **Through KR-0089.** Named errors also include a stop too tight for the reward (TTD, HUMA) and dropping a working name after one leg (DCH). | EV-R-20260107-013-a, EV-R-20260313-005-a, EV-R-20260325-036-a, EV-R-20260227-009-a |

Contradictions logged here, by June 2026: CON-062 no new evidence. Each block above has the details.
<!-- later-evidence:end topic -->

## Related documents

- [Risk_Management.md](Risk_Management.md) — mechanics of size, stops, the max-stop A/C scale and daily loss limits (written by a separate Phase 5 task).
- [P5-PSY working notes](../08_Intermediate/Synthesis/P5-PSY/notes.md) — counting method, verified messages, extraction corrections.
- [Research schema](../00_Control/RESEARCH_SCHEMA.md) — classification and confidence definitions.
