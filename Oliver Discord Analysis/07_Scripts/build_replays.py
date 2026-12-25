#!/usr/bin/env python3
"""Build the replay exercises and drills, and their answer keys.

Reads
  06_Validation/Blind_Test/   Packet/CASES.md (what the blind readers saw), Answer_Key.json, Scores.json, Answers/
  08_Intermediate/Drills/     P8-KEYS-1/2.jsonl (teaching notes), P8-DRILL-1.jsonl (24 charts), P8-DRILL-2.jsonl (12 pairs)
Writes
  04_Manual_Mastery/Replay_Exercises/   README.md, Set_1 to Set_4, two drills
  04_Manual_Mastery/Answer_Keys/        one key per set and drill

An exercise page never shows the stock, a date, an evidence ID or a setup name. The script stops if one does.

Usage: python3 build_replays.py [--check]     --check writes nothing; exit code 1 if a page is out of date.
"""
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import quote

from check_links import slug
from check_quotes import honest_marks
from common import ASSISTANT, DATA, INTERMEDIATE, MASTERY, METHOD, OUTPUT_DIR, RELEASE

BLIND = OUTPUT_DIR / "06_Validation" / "Blind_Test"
DRILLS = INTERMEDIATE / "Drills"
EXERCISES = MASTERY / "Replay_Exercises"
KEYS = MASTERY / "Answer_Keys"

SETS = [
    (1, "Before_the_Open", "before the open", ["C04", "C08", "C12", "C14", "C17", "C25", "C26", "C30"],
     "You are still before the first bar of the day. ‘Act’ means that you enter on the opening print. "
     "If you want to see anything first, even only the open itself, the answer is ‘wait’ and you name the event. "
     "The skill is a plan with a side, a level and a named trigger."),
    (2, "First_Minutes", "first minutes", ["C01", "C05", "C09", "C11", "C16", "C23", "C27", "C32", "C34"],
     "The market has just opened. You have one to nineteen minutes of regular trading on the screen. "
     "The skill is to separate a drive you can join from one you must wait for."),
    (3, "To_Ten_Past_Ten", "to ten past ten", ["C03", "C06", "C10", "C20", "C28", "C31", "C33"],
     "The first moves are over. Now you see second legs, failed moves and turns. "
     "The skill is to name the setup before you name the trade."),
    (4, "Later_in_the_Day", "later in the day", ["C02", "C07", "C13", "C15", "C18", "C19", "C21", "C22", "C24", "C29"],
     "The day has a structure by now. Volume is often lower and the best move may be gone. "
     "The skill is to say what is left, and to pass when little is."),
]
# Notes shown with a case. They must not hint at the answer.
CASE_NOTES = {
    "C18": "A chart in Set 1 shows this stock on a later day. If you remember it, mark this case ‘seen’.",
    "C29": "A chart in Set 1 shows this stock on a later day. If you remember it, mark this case ‘seen’.",
    "C26": "Correction made after the test: the last bar of chart 2 is the day **before** yesterday. "
           "Yesterday was a small pullback day. Its bar is missing.",
}
# Setups that the learner may also name. They were defined after the blind test.
DEFINED_LATER = {"C17": ["SET-TRAPPED-GAP"], "C30": ["SET-TRAPPED-GAP"]}
# Chat screenshots with member names: never linked.
NO_LINK = {"IMG-f56f8f46bf9b"}

FAMILY = {"reversal": "reversal", "continuation_break": "continuation break", "multi_day": "multi-day",
          "continuation_pullback": "continuation pullback", "opening": "opening", "range": "range"}
ACTION = {"act": "act", "wait": "wait", "wait_or_avoid": "wait or pass", "pass": "pass"}
IMG_RX = re.compile(r"\bIMG-[0-9a-f]{12}\b")
ID_RX = re.compile(r"\b(?:IMG-[0-9a-f]{12}|(?:EV-)?[RS]-\d{8}-\d{3}|TRD-\d{8}|SET-[A-Z]|KR-\d{4}|CON-\d{3})")
ROUNDS = {1: "Round 1: clear shapes", 2: "Round 2: ordinary cases", 3: "Round 3: hard cases"}


def jsonl(path):
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]


def up(path):
    """Relative link from a page in 04_Manual_Mastery/<folder>/ to a path inside the output folder."""
    return "../../" + quote(str(path.relative_to(OUTPUT_DIR)).replace("\\", "/"), safe="/")


def tidy(text):
    """House style: ‘single marks’ for wording that is not a quotation, no trailing blanks."""
    text = re.sub(r"(?<![\w’])'([^'\n]{1,90}?)'(?!\w)", r"‘\1’", str(text))
    return re.sub(r"\s+", " ", text).strip()


def stop(text):
    text = tidy(text)
    return text if not text or text[-1] in ".!?’" else text + "."


def cap(text):
    return text[:1].upper() + text[1:]


def day(trade_id):
    _, d, ticker, _ = trade_id.split("-", 3)
    when = date(int(d[:4]), int(d[4:6]), int(d[6:]))
    return ticker, f"{when.day} {when:%B %Y}"


class Reference:
    """Links to setups, rules, contradictions and source charts."""

    def __init__(self):
        taxonomy = json.loads((METHOD / "setup_taxonomy.json").read_text(encoding="utf-8"))
        self.setups = {s["setup_id"]: s for s in taxonomy["setups"]}
        self.titles = {}
        for r in jsonl(ASSISTANT / "Knowledge_Base.jsonl"):
            if r["id"].startswith(("KR-", "CON-")):
                self.titles[r["id"]] = (r["title"], r["source_document"])
        self.images = {}
        for name in ("Chart_Records.jsonl", "Chart_Records_Holdout.jsonl"):
            for r in jsonl(DATA / name):
                self.images[r["img_id"]] = r["path"]
        self.headings = {}

    def setup(self, sid, family=False):
        s = self.setups[sid]
        name = re.sub(r"\s*\(.*\)$", "", s["name"])
        link = f"[{name}]({up(METHOD / 'Setups' / f'{sid}.md')})"
        return f"{link} ({FAMILY[s['family']]})" if family else link

    def rule(self, rid):
        """Link with the title of the rule, to its own heading."""
        if rid.startswith("SET-"):
            return self.setup(rid)
        title, doc = self.titles[rid]
        if doc not in self.headings:
            found = {}
            for line in (OUTPUT_DIR / doc).read_text(encoding="utf-8").splitlines():
                m = re.match(r"#{2,4}\s+((?:KR-\d{4}|CON-\d{3})\b.*)", line)
                if m:
                    found.setdefault(m[1].split()[0], slug(m[1]))
            self.headings[doc] = found
        anchor = self.headings[doc].get(rid)
        return f"[{rid}]({up(OUTPUT_DIR / doc)}{'#' + anchor if anchor else ''}) {tidy(title)}"

    def image(self, iid):
        if iid in NO_LINK:
            return iid
        return f"[{iid}](../../../{quote(self.images[iid], safe='/')})"

    def text(self, value):
        """Prose with its chart IDs turned into links."""
        return IMG_RX.sub(lambda m: self.image(m[0]), stop(value))


def front(title, extra=""):
    return (f"---\ntitle: \"{title}\"\ntype: exercise\nstatus: final\nversion: {RELEASE}\nphase: 8\n"
            f"generated_by: 07_Scripts/build_replays.py\nholdout_status: includes_holdout\n{extra}"
            f"tags: [oliver-research, mastery]\n---\n# {title}\n\n")


def cases():
    """What the blind readers saw, case by case, word for word."""
    out, text = {}, (BLIND / "Packet" / "CASES.md").read_text(encoding="utf-8")
    for block in re.split(r"^## (?=C\d\d$)", text, flags=re.M)[1:]:
        lines = [x[2:].strip() for x in block.splitlines()[1:] if x.startswith("- ")]
        case = {"time": None, "charts": [], "facts": []}
        for line in lines:
            m = re.match(r"Chart \d: `charts/(\S+)` \((.*)\)$", line)
            if m:
                case["charts"].append((m[1], m[2]))
            elif line.startswith("Time now:"):
                case["time"] = line.split(":", 1)[1].strip()
            else:
                case["facts"].append(line)
        out[block[:3]] = case
    return out


def exercise_set(number, name, ids, intro, packet):
    title = f"Set {number}: {name}"
    times = sorted(packet[c]["time"][:5] for c in ids)
    t = front(title)
    t += (f"{intro}\n\n- **Cases:** {len(ids)}, from {times[0]} to {times[-1]} New York time.\n"
          "- **Before you start:** copy the [scoring sheet](../Self_Assessment.md#scoring-sheet-for-one-replay) once per case.\n"
          "- **On every case:** write side, action now (act, wait or pass), setup, level, trigger or awaited event, stop, "
          "reasons, what is missing, and your confidence. Two to five minutes are enough.\n"
          f"- **After the last case:** open [the key](../Answer_Keys/Set_{number}_Key.md), not before.\n\n"
          "How to read the charts is in [the overview](README.md#how-to-read-the-charts).\n")
    for n, c in enumerate(ids, 1):
        case = packet[c]
        t += f"\n## Case {n} ({c})\n\n- **Time now:** {case['time']}\n"
        t += "".join(f"- {tidy(f)}\n" for f in case["facts"])
        if c in CASE_NOTES:
            t += f"- **Note:** {CASE_NOTES[c]}\n"
        for i, (file, what) in enumerate(case["charts"], 1):
            t += (f"\n**Chart {i}:** {what}\n\n![Case {c}, chart {i}: {what}]"
                  f"({up(BLIND / 'Packet' / 'charts' / file)})\n")
    t += (f"\n## Done\n\nCheck that every sheet has a side or ‘none’, an action and a reason. "
          f"Then open [the key](../Answer_Keys/Set_{number}_Key.md).\n")
    return t


def reader_line(label, r, ref):
    setup = (r.get("setup") or "").strip()
    setup = ref.setup(setup) if setup in ref.setups else (f"‘{tidy(setup)}’" if setup else "no setup named")
    tick = {True: "✓", False: "✗", None: "–"}
    return (f"{label}: {r['side'] or 'none'} {tick[r['side_ok']]}, {r['action'] or 'none'} {tick[r['action_ok']]}, {setup}")


def key_set(number, slug_name, name, ids, ref, notes, answers, scores, readers):
    title = f"Set {number}: key"
    page = f"../Replay_Exercises/Set_{number}_{slug_name}.md"
    t = front(title)
    t += (f"Answers to [Set {number}, {name}]({page}). Open this page only when all {len(ids)} sheets are written.\n\n"
          "- **One case at a time.** In Obsidian, fold all headings first. On GitHub, use the outline.\n"
          "- **Mark before you read on.** Fill the marks from the table. Then read the explanation. "
          "‘What happened’ comes last, because the result says little about the decision (KR-0086).\n"
          "- **What the marks mean** is in the [scoring sheet](../Self_Assessment.md#scoring-sheet-for-one-replay). "
          "A setup of the same family gets the mark too.\n"
          "- **What the key is.** It is Oliver’s documented choice, or the nearest thing to it. "
          "It is not proof that the choice was good. Where the source is weak, the caution says so.\n")
    for n, c in enumerate(ids, 1):
        k, a = notes[c], answers[c]
        ticker, when = day(a["decision"])
        accepted = [s for s in a["setups_accepted"] if s != a["setup_primary"]] + DEFINED_LATER.get(c, [])
        t += (f"\n## Case {n} ({c})\n\n[Back to the case]({page}#case-{n}-{c.lower()})\n\n"
              "| Field | Key |\n|---|---|\n")
        side = {"both": "either side, as long as you wait for its break", None: "none"}.get(a["side"], a["side"])
        t += f"| Side /1 | {side} |\n| Action /1 | {ACTION[a['expected_action']]} |\n"
        t += f"| Setup /1 | {ref.setup(a['setup_primary'], family=True)}"
        if accepted:
            t += "; also " + ", ".join(ref.setup(s) for s in accepted)
        if c in DEFINED_LATER:
            t += " (the last one was defined after the test)"
        t += " |\n"
        if a["waiting_for"]:
            t += f"| Awaited event /2 | {stop(cap(a['waiting_for']))} Trigger: {stop(a['trigger'])} |\n"
        else:
            t += f"| Trigger /2 | {stop(cap(a['trigger']))} |\n"
        t += f"| Stop /2 | {stop(cap(a['stop'])) if a['stop'] else 'He gives none. Leave this field out; the case is out of 9.'} |\n"
        t += f"| Reasons /3 | {cap('; '.join(tidy(r) for r in a['reasons']))}. |\n"
        t += f"| Missing /1 | Anything that matters and is not on the chart. Reader 1 wrote: {stop(readers['E1'][c]['missing'])} |\n"
        if a["grade"]:
            t += f"| Grade | He gave it {a['grade']}. Do not score this. |\n"
        t += "\n**What the screen showed**\n\n" + "".join(f"- {ref.text(x)}\n" for x in k["read"])
        for head, field in (("What decided it", "decided"), ("What spoke against it", "against"),
                            ("A common wrong answer", "wrong"), ("Lesson", "lesson")):
            t += f"\n**{head}.** {ref.text(k[field])}\n"
        t += "\n**Rules behind it**\n\n" + "".join(f"- {ref.rule(r)}\n" for r in k["rules"])
        t += f"\n### What happened ({c})\n\n- **Stock and date:** {ticker}, {when}\n"
        t += f"- **What he did:** {ref.text(k['he_did'])}\n- **What followed:** {ref.text(k['followed'])}\n"
        for q in k["his_words"]:
            tr = f" (‘{q['translation'].strip()}’)" if q.get("translation") else ""
            t += f"- **His words:** \"{q['quote']}\"{tr}, {q['id']}\n"
        s = scores[c]
        t += ("- **Blind readers:** " + "; ".join(reader_line(label, s[e], ref) for e, label in
              (("E1", "1, with the method"), ("E2", "2, with the method"), ("E3", "3, without it"))) + "\n")
        t += f"- **Caution:** {ref.text(k['caution'])}\n"
        links = [ref.image(i) for i in k["chart_ids"] if i not in NO_LINK]
        t += f"- **Charts:** {', '.join(links)}\n" if links else ""
        t += f"- **Evidence:** {a['decision']}; {', '.join(k['evidence_ids'])}\n"
    t += ("\n## After this set\n\n"
          "1. Add up the marks per field, not only the total. The weakest field is your next drill.\n"
          "2. Take each zero to the [diagnosis table](../Self_Assessment.md#diagnosis-table).\n"
          "3. Go on in the [roadmap](../Learning_Roadmap.md).\n")
    return t


def picture(item, ident):
    return f"![{ident}: {tidy(item['shown'])}](charts/{ident}.png)\n"


def when_line(item):
    return f"- **Time now:** {item['time_now']}\n" if item["time_now"] else "- **Time now:** just before the open; you see the daily chart only\n"


def drill_identify(cards):
    t = front("Drill: which setup is it?")
    t += ("24 charts, all from before December 2025. For each one, write the setup, the side, the action (act, wait or pass) "
          "and what must happen next. Give yourself one minute per chart.\n\n"
          "- Work through one round at a time. Repeat a round until you get every setup or its family right.\n"
          "- ‘Pass’ is an answer. Some charts show a trade that should not be taken.\n"
          "- Names and later bars are hidden. The key is [here](../Answer_Keys/Drill_Setup_Identification_Key.md).\n")
    for level, title in ROUNDS.items():
        t += f"\n## {title}\n"
        for d in (x for x in cards if x["difficulty"] == level):
            t += f"\n### {d['id']}\n\n{when_line(d)}" + "".join(f"- {stop(f)}\n" for f in d["facts"]) + "\n" + picture(d, d["id"])
    return t


def verdict(item, ref):
    act = item["action"]
    if act == "act" and item["time_now"] and item["time_now"] < "09:30":
        act = "act at the open, if the trigger prints"
    side = item["side"] if item["side"] and item["side"] != "none" else "no side"
    return f"{side}, {act}", (ref.setup(item["setup"], family=True) if item["setup"] else "none yet")


def key_identify(cards, ref):
    t = front("Drill key: which setup is it?")
    t += ("Answers to the [identification drill](../Replay_Exercises/Drill_Setup_Identification.md). "
          "One mark for the setup, half a mark for another setup of the same family, one mark for side and action together.\n")
    for level, title in ROUNDS.items():
        t += f"\n## {title}\n"
        for d in (x for x in cards if x["difficulty"] == level):
            ticker, when = day(d["trade_id"])
            decision, setup = verdict(d, ref)
            also = "; also " + ", ".join(ref.setup(s) for s in d["also_accepted"]) if d["also_accepted"] else ""
            t += (f"\n### {d['id']}\n\n- **Answer:** {setup}{also}. {cap(decision)}.\n"
                  f"- **What must happen:** {ref.text(d['must_happen'])}\n"
                  f"- **Look for:** {'; '.join(tidy(x) for x in d['look_for'])}.\n- **Why:** {ref.text(d['why'])}\n"
                  f"- **Not this one:** {ruled_out(d['ruled_out'], ref)}\n"
                  f"- **His words:** {d['his_words']}\n- **What happened:** {ref.text(d['result'])} "
                  f"({ticker}, {when}, {ref.image(d['img_id'])})\n- **Caution:** {ref.text(d['caution'])}\n"
                  f"- **Evidence:** {d['trade_id']}; {', '.join(d['evidence_ids'])}\n")
    return t


def ruled_out(text, ref):
    return re.sub(r"\bSET-[A-Z-]+[A-Z]\b", lambda m: ref.setup(m[0]) if m[0] in ref.setups else m[0], ref.text(text))


def drill_pairs(pairs):
    t = front("Drill: look-alikes")
    t += ("12 pairs. The two charts of a pair look alike, but Oliver treated them differently. "
          "For each chart write side and action. Then write **one** sentence: what separates the two?\n\n"
          "- The sentence is the point of this drill. A right action with a wrong reason counts as wrong.\n"
          "- The time given is the start of the last bar shown. That bar is complete.\n"
          "- Names and later bars are hidden. The key is [here](../Answer_Keys/Drill_Look_Alikes_Key.md).\n")
    for p in pairs:
        t += f"\n## {p['pair']}: {cap(tidy(p['theme']))}\n"
        for s in "ab":
            x = p[s]
            t += f"\n**{x['id']}**\n\n{when_line(x)}" + "".join(f"- {stop(f)}\n" for f in x["facts"]) + "\n" + picture(x, x["id"])
    return t


def key_pairs(pairs, ref, compared):
    t = front("Drill key: look-alikes")
    t += ("Answers to the [look-alike drill](../Replay_Exercises/Drill_Look_Alikes.md). "
          "One mark per pair if your sentence names the difference below. Side and action are for your own check.\n\n"
          "Some charts stop before the open and the key says ‘act at the open’. "
          "There, ‘act’ and ‘wait for the open’ both count, if you named the same trigger.\n")
    for p in pairs:
        t += f"\n## {p['pair']}: {cap(tidy(p['theme']))}\n\n"
        for s in "ab":
            decision, setup = verdict(p[s], ref)
            t += f"- **{p[s]['id']}:** {decision}. Setup: {setup}.\n"
        t += (f"- **The difference:** {ref.text(p['difference'])}\n- **Where to see it:** {ref.text(p['where_to_see_it'])}\n"
              f"- **Rule:** {'; '.join(ref.rule(r) for r in p['rule'])}\n- **His words:** {p['his_words']}\n"
              f"- **What happened:** {ref.text(p['results'])}\n")
        names = "; ".join(f"{s}: {', '.join(day(p[s]['trade_id']))}, {ref.image(p[s]['img_id'])}" for s in "ab")
        t += f"- **Stocks and charts:** {names}\n"
        if p.get("compared_pair"):
            t += f"- **Full comparison:** {compared[p['compared_pair']]}\n"
        t += (f"- **Caution:** {ref.text(p['caution'])}\n"
              f"- **Evidence:** {p['a']['trade_id']}, {p['b']['trade_id']}; {', '.join(p['evidence_ids'])}\n")
    return t


def compared_links():
    """CC-ID -> link to the compared pair in the visual library."""
    out = {}
    folder = OUTPUT_DIR / "03_Visual_Library" / "Comparative_Cases"
    for path in sorted(folder.glob("*.md")):
        for line in path.read_text(encoding="utf-8").splitlines():
            m = re.match(r"#{2,4}\s+((CC-\d{3})\b.*)", line)
            if m and path.name != "README.md":
                out[m[2]] = f"[{m[2]}]({up(path)}#{slug(m[1])})"
    return out


def overview(packet, cards, pairs):
    t = front("Replay exercises: overview")
    t += ("Practise the decision, not the forecast. Every chart stops at the moment of the decision. "
          "What came later is only in the answer keys.\n\n"
          "## What to do, in order\n\n"
          "| Step | Exercise | Size | Key |\n|---|---|---|---|\n"
          "| Stage 2 of the roadmap | [Set 1, before the open](Set_1_Before_the_Open.md) | 8 cases | [key](../Answer_Keys/Set_1_Key.md) |\n"
          "| Stage 3 | [Look-alikes](Drill_Look_Alikes.md) | 12 pairs | [key](../Answer_Keys/Drill_Look_Alikes_Key.md) |\n"
          "| Stage 3 | [Set 2, first minutes](Set_2_First_Minutes.md) | 9 cases | [key](../Answer_Keys/Set_2_Key.md) |\n"
          "| Stage 4 | [Which setup is it?](Drill_Setup_Identification.md) | 24 charts | [key](../Answer_Keys/Drill_Setup_Identification_Key.md) |\n"
          "| Stage 4 | [Set 3, to ten past ten](Set_3_To_Ten_Past_Ten.md) | 7 cases | [key](../Answer_Keys/Set_3_Key.md) |\n"
          "| Stage 5 | [Set 4, later in the day](Set_4_Later_in_the_Day.md) | 10 cases | [key](../Answer_Keys/Set_4_Key.md) |\n\n"
          "- **Sets** are your test. Do each one once, with the [scoring sheet](../Self_Assessment.md#scoring-sheet-for-one-replay). "
          "They hold 34 decisions from December 2025 to April 2026, the same cases that three blind readers solved.\n"
          "- **Drills** are training. Repeat them as often as you like. Their charts are from before December 2025.\n\n"
          "## What the three actions mean\n\n"
          "The blind readers got the same three words.\n\n"
          "- **Act:** you enter right now, on the last bar shown.\n"
          "- **Wait:** you are interested, but something is missing. Name it.\n"
          "- **Pass:** you do not want this trade, even if the missing thing comes.\n\n"
          "## How to read the charts\n\n"
          "- Times are New York time. The regular session opens at 09:30.\n"
          "- A chart ends at the moment shown. Its last bar is complete.\n"
          "- Grey background is before 09:30 or after 16:00. Green bars closed up, red bars closed down.\n"
          "- Thin lines are moving averages, where the source chart had them.\n"
          "- The lower panel is volume, without a scale. Compare the bars with each other.\n"
          "- A daily chart ends the day before, unless a note says otherwise.\n"
          "- The facts listed are all you get. If something you need is missing, write it under ‘Missing’.\n\n"
          "## What these exercises cannot do\n\n"
          "- There is no tape, no news feed and no pressure of time or money.\n"
          "- The cases are trades that Oliver chose to post after the close. Quiet days and dull charts are rare here, "
          "so you will see more good moments than in real life.\n"
          "- The keys rest on his written reviews. Some cases stop a bar late or rest on thin facts. The key says where.\n"
          "- A good score means that you decide as he documents it. It does not mean that you will make money.\n\n"
          "## Make your own\n\n"
          "After Set 4 there is no unseen material left here. Then replay a day in your own charting platform: stop at 09:28, "
          "09:35, 10:00 and 10:30, fill in the sheet each time, and only then go on. "
          "The [post-market review](../PostMarket_Review.md) has the form for it.\n\n"
          "## Where the pictures come from\n\n"
          "They are crops of Oliver’s own chart screenshots. The stock name, his drawings and everything after the decision are covered. "
          "Each key links the untouched source chart. How the cases were drawn is in the "
          "[holdout evaluation](../../06_Validation/Holdout_Evaluation.md); **read that page only after Set 4**.\n")
    total = sum(len(s[3]) for s in SETS)
    assert total == len(packet) == 34 and len(cards) == 24 and len(pairs) == 12
    return t


def spoilers(name, text, tickers):
    body = text.split("---\n", 2)[2]
    body = re.sub(r"\]\([^)]*\)", "]", body)
    found = {m[0] for m in ID_RX.finditer(body)}
    found |= {t for t in tickers if re.search(rf"\b{re.escape(t)}\b", body)}
    if found:
        sys.exit(f"{name}: an exercise page gives something away: {sorted(found)}")


def build():
    ref, packet = Reference(), cases()
    notes = {x["id"]: x for f in ("P8-KEYS-1.jsonl", "P8-KEYS-2.jsonl") for x in jsonl(DRILLS / f)}
    answers = json.loads((BLIND / "Answer_Key.json").read_text(encoding="utf-8"))["cases"]
    scores = json.loads((BLIND / "Scores.json").read_text(encoding="utf-8"))["per_case"]
    readers = {e: {x["case"]: x for x in jsonl(BLIND / "Answers" / f"{e}.jsonl")} for e in ("E1", "E2", "E3")}
    cards, pairs = jsonl(DRILLS / "P8-DRILL-1.jsonl"), jsonl(DRILLS / "P8-DRILL-2.jsonl")
    if sorted(c for s in SETS for c in s[3]) != sorted(packet) or set(notes) != set(packet):
        sys.exit("the sets, the packet and the teaching notes do not hold the same cases")
    tickers = {day(a["decision"])[0] for a in answers.values()} | {day(d["trade_id"])[0] for d in cards}
    tickers |= {day(p[s]["trade_id"])[0] for p in pairs for s in "ab"}
    pages = {EXERCISES / "README.md": overview(packet, cards, pairs),
             EXERCISES / "Drill_Setup_Identification.md": drill_identify(cards),
             EXERCISES / "Drill_Look_Alikes.md": drill_pairs(pairs)}
    for number, slug_name, name, ids, intro in SETS:
        pages[EXERCISES / f"Set_{number}_{slug_name}.md"] = exercise_set(number, name, ids, intro, packet)
    for path, text in pages.items():
        spoilers(path.name, text, tickers)
    for number, slug_name, name, ids, _ in SETS:
        pages[KEYS / f"Set_{number}_Key.md"] = key_set(number, slug_name, name, ids, ref, notes, answers, scores, readers)
    pages[KEYS / "Drill_Setup_Identification_Key.md"] = key_identify(cards, ref)
    pages[KEYS / "Drill_Look_Alikes_Key.md"] = key_pairs(pairs, ref, compared_links())
    return {path: honest_marks(text) for path, text in pages.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    stale = []
    for path, text in build().items():
        if a.check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(path.name)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        print(f"{path.relative_to(OUTPUT_DIR)}: {len(text):,} characters")
    if a.check:
        print("out of date: " + ", ".join(stale) if stale else "replay pages are current")
        sys.exit(1 if stale else 0)


if __name__ == "__main__":
    main()
