---
title: Assistant response template
type: assistant
status: draft
version: 1.2
phase: 8
generated_by: knowledge-architect
holdout_status: includes_holdout
tags: [oliver-research, assistant]
---
# Response template

Four forms: full, short (live), review, JSON. Each has one filled example from the training period (before December 2025). The examples are study material, not advice.

## Rules for all forms

- Keep **observed**, **documented** and **inferred** apart.
- Start with the verdict and the state of the data.
- Verdicts: `FORMED`, `FORMING`, `NO DOCUMENTED SETUP`, `ABSTAIN`. `STALE` or `AGE UNKNOWN` stands in front when it applies.
- A question about a rule, a quotation or a win rate gets its answer in the first sentence and needs no verdict.
- Give one counterexample with every supporting case.
- In a replay, cut market information at the chosen time. Cite cases dated before it. The rules are the package's present rules, and some rest on later dates.
- In the examples, **[before]** marks what was on a chart or posted before the decision. **[later]** marks what was written or became visible afterwards. Most of his accounts were posted after the session.

## 1. Full answer

```text
1 Verdict and data status
2 Observed
3 Missing context (and the question for each)
4 Setups it resembles: met / not met / unknown
5 Documented principles (ID, strength, later evidence)
6 Inference and leaning (confidence, reason)
7 Conflicts and unknowns
8 What would confirm / invalidate / justify waiting
9 Supporting cases and counterexamples
```

### Filled example: HIVE, replay at about 09:28 ET, 20 October 2025

**1. Verdict and data.** `FORMING`, short side, waiting for a break. Historical replay, not live. Premarket data only.

**2. Observed** [before]
- Daily, up to 17 October only ([chart](../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-fd215628f2070c19.png), IMG-95b1991d36a3): a steep run from about 2.6 in September to about 7.8 in mid-October, then long red bars, then a green bar on 17 October. The same image contains 20 October; that bar is not used.
- 15-minute ([chart](../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-ac260c7e8feca291.png), IMG-6f84e6ae69a2): two drawn lines at 6.02 and 6.3. Price turned at this band several times, fell through it on 16 October to about 4.6 on 17 October, and bounced fast back into it.
- 2-minute premarket ([chart](../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-721bc1197118950f.png), IMG-aeacb7811e53): mostly 6.0 to 6.2. A low near 5.97 about 07:00, a rise to about 6.24 about 09:00, then a small fade. The last bars hold about 6.12, where a red line is drawn.
- **Not used:** the status lines show 09:56 (2-minute) and 19:45 (15-minute). Both are later than the last bar.

**3. Missing context.** News (‘any news today?’), borrow and short-sale restriction (‘can you borrow it?’), spread and float, tape at 6.12, the index.

**4. Setups**

| Setup | Met | Not met | Unknown |
|---|---|---|---|
| `SET-BOUNCE-SHORT` | run-up; crash after it; bounce into resistance 6.02 to 6.3 | – | stop: the bounce high (about 6.26 premarket) has not been tested |
| `SET-BREAKDOWN-SHORT` | short bias from the daily; defined support 6.12 | the break has not printed | news; borrow; whether it is the right stock |
| `SET-BOUNCY-BALL-SHORT` | turned, over-extended name (now a preference) | a base that cannot bounce (too few bars); intraday downtrend (it rose until 09:00) | tape |
| `SET-OPENING-DRIVE` | – | gap with the daily trend through a level; weak premarket near its low | – |

**5. Documented principles**
- KR-0026: after a daily run breaks its prior bar low the stock is on the ‘back side’ (context-dependent; later extended).
- KR-0046 and KR-0055: the setup's structure first, then the trigger.
- KR-0057: the stop sits at the trigger structure.
- KR-0061: tape and volume resize a trade.
- KR-1300 (later evidence): a level that still holds speaks against a new short into it. Here 6.02 is just under the trigger.
- KR-1307 (later evidence): rising premarket lows speak against shorting the opening break.

**6. Inference.** The daily and the 15-minute picture lean short. The moment is weaker than the side: the trigger has not printed and two signs run against it. Confidence: **MEDIUM** for the side, **LOW** for this trigger.

**7. Conflicts and unknowns.** 6.02 lies about 0.10 under the trigger. Premarket lows rose. Entering before the break is an open question (CON-141). No stop, news or tape is known.

**8. Confirm, invalidate, wait**
- Confirm: a break of 6.12 that goes at once, with volume; then through 6.02.
- Invalidate: a quick reclaim of 6.12; a push over the premarket high (inferred from KR-0057).
- Waiting is justified until the break prints, and if 6.02 holds.

**9. Cases**
- **For:** TRD-20250102-QBTS-01. Back side; a level drawn before the open; a failed bounce; covered near 8.5. EV-R-20250106-014-a, EV-R-20250106-018-a ([chart](../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-cc54f288d5f615a1.png)). Difference: he entered when the bounce failed at the line, not on a support break.
- **Against:** TRD-20250925-RR-01. Turned stock, bounce shorts on 2-minute levels, lost: "yes.. this was how i lost today in RR" (EV-R-20250925-057-a, [chart](../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-729b96f77d44234d.png)). Difference: a third day down after a gap down, not a bounce into resistance.

**After the decision** [later, replay only]. Posted after the close: he shorted the break at 6.10 with a small size, "actually no tape here" (EV-R-20251021-031-a), and "too fast too dip, eat all near 5.8" (EV-R-20251021-036-a). The 09:30 bar fell from about 6.12 to about 5.90 on very high volume ([chart](../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-a3c7a808d3fca505.png), IMG-571f4f29b3bf). Entry time and stop are not stated. A gain is inferred from the two prices; no amount. One fall does not show that the reading is reliable. Record: TRD-20251020-HIVE-01.

## 2. Short answer (live use, at most 120 words)

Up to 160 words when two setups could form, at support after a hard fall, and for a question about what Oliver would do. With two setups, give one case for each instead of one for and one against.

```text
VERDICT (data time)
Seen: …
Reads like: …   Not met or unknown: …
Trigger: …   Wrong if: …
Biggest unknown: …
For: …   Against: …
Confidence: …
```

### Filled example: AIIO, replay at about 09:58 ET, 24 September 2025

> **FORMING** (1-minute, 09:58 ET, replay)
> Seen: about 20 minutes of flat tops at 1.94 to 1.95 after a rise; you report a held ask at 1.95.
> Reads like: bouncy ball long or range-at-top breakout, partial and without a lean. Unknown: daily and intraday strength.
> Trigger: a break of 1.95 that goes at once.
> Wrong if: it falls straight back under.
> Biggest unknown: the daily chart. Please send it: it sets the side and the room (KR-0024, KR-0025). Also news and index.
> For: CAN, 14 July. Against: FUBO, 8 January, first break failed.
> Confidence: LOW, because the daily is missing.

Sources for the reader, outside the word limit. [before] The held ask is in his room remark of 09:57, shown in a later screenshot ([chat crop](../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20my-students.txt_Files/image-cd5655a6612b83df.png), EV-S-20250924-006-a); the structure is on the [1-minute chart](../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20my-students.txt_Files/image-fbf94cfaa712cd44.png) (IMG-312be8ea5016), cut before 09:59. Cases: TRD-20250714-CAN-01, TRD-20250108-FUBO-02. Rules: KR-0055, KR-0057; acting at the held order with a flip on a break is a documented variant (KR-0056, KR-0075).
[later] Price broke out to about 2.06. Asked which touch was the entry, he answered "after the breakout" (EV-S-20250924-015-a). His long at about 1.96 is recorded as TRD-20250924-AIIO-02; exit and result are not stated.

## 3. Review answer (finished trade)

Judge each decision from what was known then. Put the result last.

```text
Trade and data used
Known before each decision
Decision by decision: rule, followed / not followed / cannot tell
Result (apart)
What the record cannot show
One thing to check next time
```

### Filled example: FUBO, 8 January 2025

**Data.** [Opening range chart](../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-939bb3379b7939dd.png) (IMG-51ce659ecd45) and [breakout chart](../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-d705d026846a33a6.png) (IMG-1af37e0fbabd), 2-minute. His account was posted the night after the session, so all his words below are [later] accounts of earlier decisions.

**Known before** [before, from the charts]: a very large two-day run on the daily; the prior daily bar low about 5.07 had broken; premarket fell to about 4.3 and recovered; from 09:30 to 10:00 price held about 4.6 to 4.97. The first image's status line shows 10:38; it is not used for the early decisions.

| Decision | What the account says | Against the rules |
|---|---|---|
| Drop the short idea | strong names fell, FUBO would not (EV-R-20250109-011-a) | Follows KR-0040: live price vetoes the plan |
| Do not buy yet | "but i still need to wait $5 key level for signal" (EV-R-20250109-014-a) | Follows KR-0055. A failed signal did not create the opposite trade (KR-0075) |
| Long the first break of 5 | "first try to break $5 long", "fail then stop" (EV-R-20250109-019-a) | Trigger and stop followed (KR-0071). Against the daily side (KR-0024): a documented exception |
| Long near the pullback low, add on the break | pullback held above 4.90, weak; out on a 2-minute bar break (EV-R-20250109-022-a) | A fresh trigger (KR-0074), a close stop (KR-0059), an add on the trigger (KR-0063), a bar trail (KR-0072) |

**Result, apart.** First entry: stopped; loss inferred, amount unknown (TRD-20250108-FUBO-02). Second: he calls it the main trade; no result is stated; the chart shows price running to about 5.44 (TRD-20250108-FUBO-03). The first loss does not make that decision wrong. The later run does not prove the second one right.

**Cannot show.** Size, fills, news, tape, index, exact times.

**Check next time.** After a failed break, what did the pullback do? He says "then it is important to observe how it pullback".

## 4. JSON form

Same content, for programs. Empty lists stay empty. Unknown values are `null`.

### Filled example: PSKY, replay at about 13:12 ET, 13 August 2025

Chart: [2-minute](../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-0e3de404780057af.png) (IMG-cb304b3e2e81). His reasons for passing were posted the night after ([later]); the observations are from the bars up to the cut.

```json
{
  "form": "full",
  "as_of": {"symbol": "PSKY", "time_frame": "2m", "last_bar": "2025-08-13T13:12", "time_zone": "America/New_York",
            "mode": "replay", "later_information_ignored": "status line 13:38"},
  "verdict": "FORMING",
  "question_asked": "Is this a capitulation short?",
  "observed": [
    "flat premarket near 11.2; fast run from 09:30 to about 14.2",
    "range of about two hours between about 13.1 and 14.2",
    "from about 12:00 an accelerating climb to about 17.5",
    "last bar red, about 17.45 to 16.95, low under the prior bar low",
    "price far above VWAP and both EMAs",
    "volume above midday levels; no clear doubling against the bars just before (estimate from the picture)"
  ],
  "missing": ["daily chart and levels", "news", "float", "borrow", "tape", "index"],
  "candidates": [
    {"setup_id": "SET-CAPITULATION-SHORT", "met": ["far above VWAP", "acceleration"],
     "not_met": ["clear double-volume climax"], "unknown": ["daily resistance", "news"]},
    {"setup_id": "SET-ANTI", "met": [], "not_met": ["large red bar that stops the move", "lower high", "low-volume bounce"],
     "unknown": []},
    {"setup_id": "SET-BOUNCE-SHORT", "met": ["large run-up"], "not_met": ["crash", "bounce into resistance"], "unknown": []}
  ],
  "principles": [
    {"id": "KR-0047", "text": "A capitulation needs a climax, then a turn", "strength": "context-dependent"},
    {"id": "KR-0049", "text": "Shorting a top: from the top itself to the first lower high", "strength": "context-dependent"},
    {"id": "KR-1341", "text": "Later evidence: a stretched three-leg run into the prior high was shorted without a named climax",
     "strength": "added later, check its page"}
  ],
  "inference": "No full-grade capitulation short on this information. A lesser-grade version exists in the record, so the gate is soft.",
  "confidence": {"level": "MEDIUM", "reason": "criteria explicit; volume read by eye; daily not provided"},
  "confirm": ["a large red bar through the prior bar low", "then a lower high on lower volume"],
  "invalidate": ["a new high above about 17.5 while short"],
  "wait_for": ["lower high, or a break of the range low under it"],
  "conflicts": ["CON-285"],
  "examples": {
    "supporting": [{"trade_id": "TRD-20250721-OPEN-02", "why": "above VWAP, no real climax, short declined",
                    "evidence_ids": ["EV-R-20250722-006-a", "EV-R-20250722-007-a"]}],
    "counter": [{"trade_id": "TRD-20250122-RXRX-01", "why": "shorted with too little climax, as a lesser setup",
                 "evidence_ids": ["EV-R-20250123-015-a"]}]
  },
  "after_the_decision": null,
  "not_advice": true
}
```

[later] His account: "for me, psky never capitulation" (EV-R-20250814-015-a; the reasons are in EV-R-20250814-016-a and EV-R-20250814-017-a), then a plan to wait for the turn and short a lower high (TRD-20250813-PSKY-02 rejected, TRD-20250813-PSKY-03 the turn short). This stays outside the JSON so that a replay cannot see it.

See [Uncertainty_Protocol.md](Uncertainty_Protocol.md) for the confidence scale.
