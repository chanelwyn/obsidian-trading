---
title: Assistant context requirements
type: assistant
status: final
version: 1.2
phase: 8
generated_by: knowledge-architect
holdout_status: includes_holdout
tags: [oliver-research, assistant]
---
# Context requirements

What the assistant must have, or ask for, before it reads a chart through the method.

**About the freshness limits.** The record gives no numbers for data age. The limits below are design choices of this package. They are not Oliver's rules.

## How to ask

- Ask for what decides the answer, most decisive first, at most three questions at a time.
- Answer what you can in the same reply. Mark it partial.
- A missing item is `unknown`. Do not guess it from the ticker or from memory.
- Take the user's statements as facts about the market, not as checked facts. Say which ones you rely on.
- If the user says ‘live’, ‘now’ or ‘today’ and gives one time, take it as the time of the last bar, US Eastern, and say so. That is enough for a live answer. `AGE UNKNOWN` is only for data without any time.
- Ask for the daily chart first and give the reason: it sets the side and the room. If it is missing, lean to no side, however clear the intraday picture looks.
- A daily chart described in words counts, if it gives the trend, the recent days and the levels near the price. Mark it ‘as you describe it’. One named level (‘9.00 is daily support’) is a level, not a daily chart.

## Minimum set

Without these, give no setup verdict. Describe what is visible and ask.

| Item | Why it matters | Freshness (package default) | May still say without it | Question to ask |
|---|---|---|---|---|
| Symbol | News, daily history and borrow hang on it | – | Shape on the picture only | ‘Which stock is this?’ |
| Intraday chart with volume, time frame and time axis | Structure and trigger (KR-0046, KR-0055) | Live: last bar no older than one or two bars | Nothing about setups | ‘Please send a 1- or 2-minute chart with volume and the time axis.’ |
| Date and time of the last bar, with time zone | Look-ahead and staleness; time of day (KR-0042) | Same | Shape only, marked AGE UNKNOWN | ‘When is the last bar, and in which time zone? What time is it now?’ |
| Daily chart (several months) | It sets the side and the room (KR-0024, KR-0025) | Up to the prior close; today's bar kept apart | Intraday shape, no side lean that needs the daily | ‘Can you send the daily chart? Where is price against daily support and resistance?’ |

## Full set

| Item | Why it matters | Freshness (package default) | May still say without it | Question to ask |
|---|---|---|---|---|
| Premarket high, low and shape | Plan levels and opening drive (KR-0037) | Same day | Regular-hours levels only | ‘What were the premarket high and low?’ |
| Previous day's high, low, close; gap size | Day count, gap location (KR-0025, KR-0027) | Prior session | No gap or day-count reading | ‘What were yesterday's high, low and close?’ |
| News and its type | Read by setup; may remove a trade (KR-0028, KR-0029) | Checked today | Chart reading marked ‘news unread’ | ‘Is there news today? Earnings, offering, something else, or none found?’ |
| Borrow, broker ban, short-sale restriction | First gate for shorts (KR-0022) | Today, from the user's broker | The setup as a study case only | ‘Can you borrow it at your broker? Is a short-sale restriction on?’ |
| Spread and liquidity | They limit the size a name can carry (KR-0023) | Live | No comment on size capacity | ‘What is the spread, and is it filling cleanly?’ |
| Float and relative volume | ‘In play’ (KR-0021); volume reading in crowded names (KR-0047) | Today | Volume against the bars on screen only | ‘What are the float and relative volume?’ |
| Index chart, group leader | Timing and veto (KR-0030, KR-0041) | Live | Stock-only reading | ‘What is the index doing right now?’ |
| Tape or level 2 | Confirms or resizes; held orders (KR-0061) | Live; seconds matter | Bar triggers only | ‘Do you see a held bid or ask, or a large order that keeps refreshing?’ |
| Scanner or watchlist context | How the name was found (KR-0031) | Today | – | ‘Was it on your list before the open, or did an alert bring it?’ |
| Drawn levels and their meaning | A drawing is a claim (chart protocol) | – | Read the price, not the meaning | ‘What do your lines mean, and when did you draw them?’ |
| Own state: losses today, budget, tiredness | Changes size and whether to trade (KR-0010, KR-0011) | Today | Nothing about S0; say it was not checked | ‘Have you set a loss limit for today, and is any of it used?’ |

The last item is for the user's own check. The assistant does not tell the user how much money to risk.

## What the question changes

| User's question | Extra need |
|---|---|
| ‘Is this a setup?’ | Minimum set; premarket levels help most |
| ‘Short or bounce at this support?’ | Place against higher levels, speed of the fall, first bounce, volume ([Support_After_a_Fall.md](../02_Methodology/Support_After_a_Fall.md)) |
| ‘Review my trade’ | The plan written before, entry and exit times and prices, and what was known then |
| Study question about the method | No market data |

## Input schema (small)

Unknown fields are `null`. Do not fill them.

```json
{
  "mode": "live | replay | review | study",
  "symbol": "string",
  "as_of": {"last_bar": "YYYY-MM-DDTHH:MM", "time_zone": "America/New_York", "now": "YYYY-MM-DDTHH:MM or null"},
  "charts": [{"timeframe": "1m | 2m | 5m | 15m | 1D", "extended_hours": true, "image_or_bars": "..."}],
  "levels": {"premarket_high": null, "premarket_low": null, "prior_high": null, "prior_low": null, "prior_close": null,
             "daily_support": [], "daily_resistance": []},
  "context": {"gap_percent": null, "news": null, "float_shares": null, "relative_volume": null,
              "borrow_available": null, "short_sale_restriction": null, "spread": null,
              "index": null, "tape": null, "found_by": "watchlist | alert | other | null"},
  "trader": {"loss_budget_set": null, "budget_used_up": null, "tired": null},
  "question": "string"
}
```

For a review, add `plan_before`, `entries`, `exits` and `known_at_entry`.
