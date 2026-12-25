#!/usr/bin/env python3
"""Build the visual library in 03_Visual_Library/ (all but Comparative_Cases, which build_comparative_cases.py makes).

Reads
  08_Intermediate/Visual_Library/   P8-LIB-*_picks.jsonl (chosen charts), P8-LIB-*_guide.md (notes per setup), guide_frame.md
  01_Data/                          chart records and trades of both periods, sessions through the trade records
  05_AI_Assistant/Historical_Examples.jsonl      setup IDs of each trade
Writes
  Chart_Index.md, By_Stock.md, Charts_by_Month/*.md      every chart of the archive, by setup, stock and day
  Pattern_Recognition_Guide.md                           what each setup looks like
  Successful_Setups/, Failed_Setups/, Rejected_Opportunities/, Missed_Opportunities/, Look_Alikes.md
  Later_Cases.md                                         the same for charts from December 2025 on: some of them are
                                                         the answers to the blind replays, so they stand apart

The pages show the source images by relative link. Nothing is copied, except a crop of three charts whose bottom strip
shows an account number (03_Visual_Library/charts/, needs Pillow the first time).

Usage: python3 build_chart_library.py [--check]     --check writes nothing; exit code 1 if a page is out of date.
"""
import argparse
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import quote

from check_links import slug
from check_quotes import honest_marks
from common import ASSISTANT, DATA, INTERMEDIATE, METHOD, OUTPUT_DIR, RELEASE, REPO_ROOT, VALIDATION, VISUAL
from build_replays import cap, compared_links, day, jsonl, stop, tidy

LIB = INTERMEDIATE / "Visual_Library"
LATER_FROM = "20251201"
CHARTS = {"daily_chart": "daily", "intraday_chart": "intraday", "multi_timeframe": "several time frames", "weekly_or_longer": "weekly or longer"}
CROPPED = {"IMG-6573ac7bf267": 0.945, "IMG-1e166b12cc45": 0.945, "IMG-d75ac0d09e2d": 0.945}  # part of the height that is kept
NO_LINK = {"IMG-f56f8f46bf9b"}  # chat screenshot with member names
FAMILIES = [("reversal", "Reversal", "Reversals"), ("continuation_break", "Continuation_Break", "Continuation breaks"),
            ("continuation_pullback", "Pullback_and_Support", "Pullbacks and supports"), ("opening", "Opening", "Opening setups"),
            ("multi_day", "Multi_Day", "Multi-day setups"), ("range", "Range", "Range trades")]
FOLDER = {"clear_example": "Successful_Setups", "second_example": "Successful_Setups", "failed": "Failed_Setups",
          "rejected": "Rejected_Opportunities", "missed": "Missed_Opportunities", "look_alike": "Look_Alikes"}
INTRO = {
    "Successful_Setups": "The setup formed, and price then moved as he describes. A few charts stop before the move. "
                         "‘Successful’ speaks about the chart. Whether money was made is under ‘Record’, and often it is not stated.",
    "Failed_Setups": "The setup, or something close to it, formed and did not work. He traded most of them; ‘Why here’ says where not. "
                     "Study these longer than the winners: before the last bars, several of them look the same.",
    "Rejected_Opportunities": "He looked at the chart and passed, his plan never triggered, or he told a student why it was no trade. "
                              "The reason matters more than what price did next.",
    "Missed_Opportunities": "The setup was there and he did not take it, came too late or saw it only afterwards. "
                            "Most were marked after the session, so the entry looks easier than it was.",
    "Look_Alikes": "Charts that remind you of a setup but lack the one feature that matters. Read ‘Notice’ first, then look.",
}
TITLE = {"Failed_Setups": "Failed setups", "Rejected_Opportunities": "Rejected opportunities",
         "Missed_Opportunities": "Missed opportunities", "Look_Alikes": "Look-alikes"}
STATUS = {"taken": "he traded it", "missed": "he did not get in", "rejected": "he passed", "watched": "he only watched",
          "hypothetical": "his example, not a trade", "unclear": "the record does not say whether he traded it",
          "student_trade": "a student's trade or idea"}
MONTHS = "January February March April May June July August September October November December".split()
SENTENCE = re.compile(r"(?<=[.!?])\s+(?=[A-Z‘\"I])")
REF_RX = re.compile(r"\b(?:IMG-[0-9a-f]{12}|CC-\d{3}|SET-[A-Z]+(?:-[A-Z]+)*|CON-\d{3})\b")


def rel(target, page):
    """Relative link from a page to a file."""
    return quote(os.path.relpath(target, page.parent).replace("\\", "/"), safe="/.")


def front(title, later=False, kind="visual_library"):
    return (f"---\ntitle: \"{title}\"\ntype: {kind}\nstatus: final\nversion: {RELEASE}\nphase: 8\n"
            f"generated_by: education-designer (notes); 07_Scripts/build_chart_library.py (pages)\n"
            f"holdout_status: {'includes_holdout' if later else 'pre_freeze'}\n"
            f"tags: [oliver-research, visual-library]\n---\n# {title}\n\n")


class Library:
    def __init__(self):
        self.charts = {}
        for name in ("Chart_Records.jsonl", "Chart_Records_Holdout.jsonl"):
            for r in jsonl(DATA / name):
                r["later"] = name.endswith("_Holdout.jsonl")
                self.charts[r["img_id"]] = r
        self.trades = {r["trade_id"]: r for n in ("Trades.jsonl", "Trades_Holdout.jsonl") for r in jsonl(DATA / n)}
        self.examples = {r["trade_id"]: r for r in jsonl(ASSISTANT / "Historical_Examples.jsonl")}
        self.setups = {s["setup_id"]: s for s in json.loads((METHOD / "setup_taxonomy.json").read_text(encoding="utf-8"))["setups"]}
        self.of_chart = defaultdict(list)
        for r in self.examples.values():
            for i in r["chart_ids"]:
                self.of_chart[i].append(r)
        self.compared = compared_links()
        self.picks = [p for f in sorted(LIB.glob("P8-LIB-*_picks.jsonl")) for p in jsonl(f)]
        for p in self.picks:
            p["later"] = self.charts[p["img_id"]]["later"] or (p["trade_id"] or "TRD-0")[4:12] >= LATER_FROM
            p["head"], p["page"] = self.heading(p), self.page_of(p)
        same = Counter((p["page"], p["head"]) for p in self.picks)
        for p in self.picks:  # one chart can stand for two setups on the same page
            if same[p["page"], p["head"]] > 1:
                p["head"] += f", as {self.name(p['setup_id']).lower()}"
        self.place = {}  # (setup, image) and image -> where the chart is shown
        for p in self.picks:
            self.place.setdefault((p["setup_id"], p["img_id"]), p)
            self.place.setdefault(p["img_id"], p)
        odd = [f"{p['img_id']} {p['setup_id']} {p['kind']}" for p in self.picks if not (p.get("why_here") or self.fits_record(p))]
        if odd:
            sys.exit("these entries do not fit their trade record; correct them or explain them in why_here: " + "; ".join(odd))

    def fits_record(self, p):
        """Do the kind and the setup of an entry agree with the record of its trade? (A look-alike differs on purpose.)"""
        if not p["trade_id"] or p["kind"] == "look_alike":
            return True
        t, x = self.trades[p["trade_id"]], self.examples[p["trade_id"]]
        status, result = t["status"], (t.get("outcome") or {}).get("result")
        good = status != "rejected" and result != "loss"
        kind = {"clear_example": good, "second_example": good, "missed": status == "missed", "rejected": status == "rejected",
                "failed": status in ("taken", "unclear", "student_trade") and result != "win"}[p["kind"]]
        family = {p["setup_id"], self.setups[p["setup_id"]]["parent"]}
        family |= {s for s, v in self.setups.items() if v["parent"] == p["setup_id"]}
        return kind and bool(family & {*x["setup_ids"], *x["setup_ids_by_side"]})

    # -------------------------------------------------- names and places

    def name(self, sid):
        return re.sub(r"\s*\(.*\)$", "", self.setups[sid]["name"])

    def heading(self, p):
        if p["trade_id"]:
            return f"{', '.join(day(p['trade_id']))} · {p['img_id']}"
        r = self.charts[p["img_id"]]
        ticker, when = (r["ticker"] or {}).get("value") or "Stock not named", (r["chart_date"] or {}).get("value")
        m = re.fullmatch(r"(\d{4})-(\d\d)-(\d\d)", str(when))
        when = f", {int(m[3])} {MONTHS[int(m[2]) - 1]} {m[1]}" if m else ""
        return f"{ticker}{when} · {p['img_id']}"

    def page_of(self, p):
        if p["later"]:
            return VISUAL / "Later_Cases.md"
        folder = FOLDER[p["kind"]]
        if folder == "Look_Alikes":
            return VISUAL / "Look_Alikes.md"
        if folder == "Successful_Setups":
            return VISUAL / folder / f"{next(f for k, f, _ in FAMILIES if k == self.setups[p['setup_id']]['family'])}.md"
        return VISUAL / folder / f"{folder}.md"

    def source(self, iid):
        """The picture to show: the source image, or the crop without the account number."""
        return VISUAL / "charts" / f"{iid}.png" if iid in CROPPED else REPO_ROOT / self.charts[iid]["path"]

    def refs(self, text, page, sid=None):
        """Turn the IDs of a text into links."""
        def one(m):
            i = m[0]
            if i.startswith("IMG-"):
                if i in NO_LINK:
                    return i
                p = self.place.get((sid, i)) or self.place.get(i)
                if p and p["page"] != page:
                    return f"[{i}]({rel(p['page'], page)}#{slug(p['head'])})"
                return f"[{i}](#{slug(p['head'])})" if p else f"[{i}]({rel(self.source(i), page)})"
            if i.startswith("CC-"):
                return re.sub(r"\]\(\.\./\.\./([^)#]*)", lambda k: f"]({rel(OUTPUT_DIR / k[1], page)}", self.compared[i])
            if i in self.setups:
                return f"[{self.name(i)}]({rel(METHOD / 'Setups' / f'{i}.md', page)})"
            return i
        return REF_RX.sub(one, text)

    # -------------------------------------------------- the chosen charts

    def record_line(self, p):
        if not p["trade_id"]:
            return "no trade record; " + ", ".join(p["evidence_ids"])
        t = self.trades[p["trade_id"]]
        out = t.get("outcome") or {}
        result = out.get("result") or "unknown"
        basis = {"stated": "stated by him", "chart": "read from the chart", "inferred": "inferred"}.get(out.get("basis"), "basis not given")
        result = "result not stated" if result == "unknown" else f"result: {result}, {basis}"
        if t["status"] not in ("taken", "student_trade", "unclear"):
            result = "no result to report"
        return f"{p['trade_id']}: {STATUS[t['status']]}; {result}. {', '.join(p['evidence_ids'])}"

    def entry(self, p, page, level="###"):
        shown = p["shown_later"].strip()
        lines = [f"{level} {p['head']}", "",
                 f"![{p['head'].split(' · ')[0]}, {p['timeframe']} chart]({rel(self.source(p['img_id']), page)})", "",
                 f"- **Decision point:** {self.refs(cap(stop(p['decision_point'])), page, p['setup_id'])}",
                 f"- **Visible then:** {self.refs(stop(p['visible_then']), page, p['setup_id'])}",
                 f"- **Afterwards:** {self.refs(stop(shown), page, p['setup_id'])}",
                 f"- **Notice:** {self.refs(stop(p['notice']), page, p['setup_id'])}",
                 f"- **Caution:** {self.refs(stop(p['caution']), page, p['setup_id'])}",
                 f"- **Record:** {self.record_line(p)}"]
        if p.get("why_here"):
            lines.append(f"- **Why here:** {self.refs(stop(p['why_here']), page, p['setup_id'])}")
        return "\n".join(lines) + "\n"

    def gallery(self, page, title, intro, picks, later=False):
        order = {s: n for n, s in enumerate(self.setups)}
        rank = {"clear_example": 0, "second_example": 1}
        picks = sorted(picks, key=lambda p: (order[p["setup_id"]], rank.get(p["kind"], 2), p["trade_id"] or ""))
        t = front(title, later) + intro + "\n\n"
        t += ("- Cover the right side of the picture. Read ‘Decision point’ and ‘Visible then’, and decide. Only then read on.\n"
              "- Lines, circles and arrows are Oliver’s and were mostly added afterwards. Times are US Eastern.\n"
              f"- What each setup looks like is in the [guide]({rel(VISUAL / 'Pattern_Recognition_Guide.md', page)}).\n")
        for sid in dict.fromkeys(p["setup_id"] for p in picks):
            mine = [p for p in picks if p["setup_id"] == sid]
            t += f"\n## {self.name(sid)}\n\nThe setup: [{sid}]({rel(METHOD / 'Setups' / f'{sid}.md', page)}). Charts here: {len(mine)}.\n"
            for p in mine:
                label = "" if not later else f"\n**{cap(p['kind'].replace('_', ' '))}**\n"
                t += "\n" + self.entry(p, page).replace("\n\n", f"\n{label}\n", 1)
        heads = re.findall(r"(?m)^### (.*)$", t)
        twice = [h for h, n in Counter(heads).items() if n > 1]
        if twice:
            sys.exit(f"{page.name}: the same heading twice: {twice}")
        return t

    # -------------------------------------------------- the guide

    def notes(self):
        """Setup ID -> (title, [(label, text)]) from the guide drafts."""
        out = {}
        for f in sorted(LIB.glob("P8-LIB-*_guide.md")):
            for block in re.split(r"(?m)^## (?=SET-)", f.read_text(encoding="utf-8"))[1:]:
                block = re.split(r"(?m)^## ", block)[0]
                head, body = block.split("\n", 1)
                look = re.search(r"\*\*In one look:\*\*\s*(.*)", body)[1]
                items = re.findall(r"(?m)^- \*\*([^*]+):\*\*\s*(.*)$", body)
                between = " ".join(x for x in body.split("\n") if x.strip() and not x.startswith(("- ", "**In one look")))
                out[head.split(" · ")[0].strip()] = (look, items, between)
        return out

    def is_later(self, sentence):
        return any(self.charts[i]["later"] for i in re.findall(r"IMG-[0-9a-f]{12}", sentence)) or \
            any(t[4:12] >= LATER_FROM for t in re.findall(r"TRD-\d{8}", sentence)) or \
            any(e[5:13] > LATER_FROM for e in re.findall(r"EV-[RS]-\d{8}", sentence))

    def without_later(self, s):
        """The sentence without its later charts, or None if it speaks about one of them."""
        for i in re.findall(r"IMG-[0-9a-f]{12}", s):
            if not self.charts[i]["later"]:
                continue
            ticker = (self.charts[i]["ticker"] or {}).get("value") or "?"
            for rx in (rf"(?:, )?{i} \([^()]*\)(?=[,.])", rf" \({i}\)", rf"(?<=\(){i}[;,] ", rf"[;,]? (?:and )?{i}(?=[;,)])"):
                new, n = re.subn(rx, "", s, count=1)
                if n:
                    s = re.sub(r"^, ", "", new)
                    break
            else:
                return None
            if re.search(rf"\b{re.escape(ticker)}\b", s):
                return None
        return None if self.is_later(s) or not re.search(r"\w{3}", s) else s

    def split(self, text):
        """The sentences of a note, apart: from before December 2025, and from later charts."""
        parts = SENTENCE.split(text)
        early = [e for e in (self.without_later(s) if self.is_later(s) else s for s in parts) if e]
        return " ".join(early), " ".join(s for s in parts if self.is_later(s))

    def guide(self):
        page, later_page = VISUAL / "Pattern_Recognition_Guide.md", VISUAL / "Later_Cases.md"
        frame, after = (LIB / "guide_frame.md").read_text(encoding="utf-8").replace("](../../", "](../").split("=====AFTER=====")
        table = re.compile(r"(?m)^\|.*$")
        frame = table.sub(lambda m: self.refs(m[0], page), frame)
        t = front("Pattern recognition guide")
        t += ("What each setup looks like, what separates it from its look-alikes and which charts to study. "
              "The rules of each setup are on its own page in the [encyclopedia](../02_Methodology/Setup_Encyclopedia.md).\n\n")
        t += frame.strip() + "\n\n## The setups\n"
        notes, later = self.notes(), {}
        if set(notes) != set(self.setups):
            sys.exit(f"guide notes and taxonomy differ: {set(notes) ^ set(self.setups)}")
        for key, _, family in FAMILIES:
            t += f"\n### {family}\n"
            for sid, s in self.setups.items():
                if s["family"] != key:
                    continue
                look, items, between = notes[sid]
                t += f"\n#### {self.name(sid)}\n\n"
                own = [p for p in self.picks if p["setup_id"] == sid and not p["later"]]
                rest = [p for p in self.picks if p["setup_id"] == sid and p["later"]]
                if not own:
                    later[sid] = ([(k, v) for k, v in items], look, between)
                    t += (f"**In one look:** {tidy(look)}\n\nIt is known from {len({p['trade_id'] for p in rest})} later trades only. "
                          f"Finish the four replay sets, then read [later cases]({later_page.name}#{slug(self.name(sid))}). "
                          f"Rules: [{sid}]({rel(METHOD / 'Setups' / f'{sid}.md', page)}).\n")
                    continue
                t += f"**In one look:** {tidy(look)}\n\n"
                moved = []
                for label, text in items:
                    early, late = self.split(text)
                    if late:
                        moved.append((label, late))
                    if early:
                        t += f"- **{label}:** {self.refs(tidy(early), page, sid)}\n"
                if moved:
                    later[sid] = (moved, None, None)
                where = defaultdict(list)
                for p in own:
                    where[p["page"]].append(p)
                links = [f"[{'successful' if q.parent.name == 'Successful_Setups' else TITLE[q.stem].split()[0].lower()}]"
                         f"({rel(q, page)}#{slug(self.name(sid))}) ({len(v)})" for q, v in where.items()]
                t += f"- **Charts:** {', '.join(links)}. Rules: [{sid}]({rel(METHOD / 'Setups' / f'{sid}.md', page)}).\n"
        return t + "\n" + after.strip() + "\n", later

    def later_cases(self, notes):
        page = VISUAL / "Later_Cases.md"
        key = json.loads((VALIDATION / "Blind_Test" / "Answer_Key.json").read_text(encoding="utf-8"))["cases"]
        blind = {c["decision"] for c in key.values()}
        warn = ("**Open this page only after the four [replay sets](../04_Manual_Mastery/Replay_Exercises/README.md).** "
                f"{sum(p['trade_id'] in blind for p in self.picks)} of the charts below belong to "
                f"{len({p['trade_id'] for p in self.picks} & blind)} replay cases and give their answers away.\n\n"
                "These charts are from December 2025 to April 2026, after the method was written down and frozen. "
                "They show where the later months confirm it, extend it or contradict it. "
                "The rules that came out of them are in [Later evidence](../02_Methodology/Later_Evidence.md).")
        t = self.gallery(page, "Later cases", warn, [p for p in self.picks if p["later"]], later=True)
        t += "\n## What they add to the guide\n"
        for sid, (items, look, between) in notes.items():
            t += f"\n### To the notes on {self.name(sid)}\n\n"
            if between:
                t += self.refs(tidy(between), page, sid) + "\n\n"
            t += "".join(f"- **{k}:** {self.refs(tidy(v), page, sid)}\n" for k, v in items)
        return t

    # -------------------------------------------------- every chart

    def session(self, r):
        s = r["session_id"]
        if s:
            return f"{s[4:8]}-{s[8:10]}-{s[10:]}"
        m = re.search(r"-(\d{4})(\d\d)(\d\d)-", r["message_ids"][0])
        return f"{m[1]}-{m[2]}-{m[3]}"

    def kind(self, r):
        frames = [re.sub(r"\s*\(.*\)$", "", f) for f in r["timeframe"] if f and f != "n/a"]
        frames = ["daily" if f.lower() in ("1d", "d", "daily") else f for f in frames]
        return ", ".join(dict.fromkeys(frames)) or CHARTS[r["category"]]

    def chart_setups(self, iid):
        return list(dict.fromkeys(s for r in self.of_chart[iid] for s in r["setup_ids"] + r["setup_ids_by_side"] if s in self.setups))

    def row(self, r, page):
        iid = r["img_id"]
        pick = self.place.get(iid)
        link = iid if iid in NO_LINK else f"[{iid}]({rel(self.source(iid), page)})"
        if pick:
            link += f" [★]({rel(pick['page'], page)}#{slug(pick['head'])})"
        text = tidy(r["interpretation"]["summary"]).replace("|", "/")
        ticker = tidy((r["ticker"] or {}).get("value") or "?").replace("|", "/")
        setups = ", ".join(self.name(s) for s in self.chart_setups(iid)) or "–"
        trades = ", ".join(x["trade_id"] for x in self.of_chart[iid]) or "–"
        return f"| {link} | {ticker} | {self.kind(r)} | {text} | {r['shows_outcome']} | {setups} | {trades} |"

    def months(self):
        pages, table = {}, []
        by_month = defaultdict(lambda: defaultdict(list))
        for r in self.charts.values():
            by_month[self.session(r)[:7]][self.session(r)].append(r)
        for month in sorted(by_month):
            days, page = by_month[month], VISUAL / "Charts_by_Month" / f"{month}.md"
            rows = [r for d in days.values() for r in d]
            charts, other = [r for r in rows if r["category"] in CHARTS], Counter(r["category"] for r in rows if r["category"] not in CHARTS)
            later = any(r["later"] for r in rows)
            name = f"{MONTHS[int(month[5:]) - 1]} {month[:4]}"
            table.append((month, name, len(charts), sum(other.values()), later))
            t = front(f"Charts of {name}", later)
            if later:
                t += "**Some replay cases come from this period.** Finish the four replay sets before you look for a stock here.\n\n"
            t += (f"{len(charts)} charts, by trading day of the session they belong to. ★ leads to a chart with notes. "
                  "‘Outcome’ says whether the picture shows what happened after the decision.\n")
            for d in sorted(days):
                mine = sorted((r for r in days[d] if r["category"] in CHARTS), key=lambda r: ((r["ticker"] or {}).get("value") or "~", r["message_ids"][0]))
                if mine:
                    t += (f"\n## {d}\n\n| Chart | Stock | Time frame | What it shows | Outcome | Setups of its trades | Trades |\n|---|---|---|---|---|---|---|\n")
                    t += "\n".join(self.row(r, page) for r in mine) + "\n"
            if other:
                kinds = ", ".join(f"{n} × {k.replace('_', ' ')}" for k, n in other.most_common())
                t += (f"\n## Not listed\n\n{sum(other.values())} other images of this month: {kinds}. "
                      "Their records are in `01_Data/Chart_Records.jsonl`" + (" and `Chart_Records_Holdout.jsonl`" if later else "") + ".\n")
            pages[page] = t
        return pages, table

    def by_stock(self):
        page = VISUAL / "By_Stock.md"
        found = defaultdict(Counter)
        for r in self.charts.values():
            ticker = ((r["ticker"] or {}).get("value") or "").strip().upper()
            if r["category"] in CHARTS and re.fullmatch(r"[A-Z][A-Z.]{0,5}", ticker) and ticker != "UNKNOWN":
                found[ticker][self.session(r)] += 1
        t = front("Charts by stock", later=True)
        t += ("Every stock with at least one chart, with the trading days of the sessions. The number in brackets counts the charts.\n\n"
              "**Finish the four replay sets first.** Days from December 2025 on can belong to replay cases.\n")
        letter = None
        for ticker in sorted(found):
            if ticker[0] != letter:
                letter = ticker[0]
                t += f"\n## {letter}\n\n"
            days = ", ".join(f"[{d}]({rel(VISUAL / 'Charts_by_Month' / (d[:7] + '.md'), page)}#{d}) ({n})" for d, n in sorted(found[ticker].items()))
            t += f"- **{ticker}:** {days}\n"
        return page, t, found

    def index(self, months, found):
        page = VISUAL / "Chart_Index.md"
        charts = [r for r in self.charts.values() if r["category"] in CHARTS]
        t = front("Chart index", later=True, kind="index")
        t += (f"The archive holds {len(self.charts):,} different images. {len(charts):,} are price charts and are listed here; "
              f"{len(self.picks)} of them have full notes. All were looked at one by one.\n\n"
              "| You want | Open |\n|---|---|\n"
              "| to learn what a setup looks like | [Pattern recognition guide](Pattern_Recognition_Guide.md) |\n"
              "| good examples | [Reversals](Successful_Setups/Reversal.md), [continuation breaks](Successful_Setups/Continuation_Break.md), "
              "[pullbacks and supports](Successful_Setups/Pullback_and_Support.md), [opening setups](Successful_Setups/Opening.md), "
              "[multi-day setups](Successful_Setups/Multi_Day.md), [range trades](Successful_Setups/Range.md) |\n"
              "| what went wrong | [Failed setups](Failed_Setups/Failed_Setups.md) |\n"
              "| what he refused | [Rejected opportunities](Rejected_Opportunities/Rejected_Opportunities.md) |\n"
              "| what he missed | [Missed opportunities](Missed_Opportunities/Missed_Opportunities.md) |\n"
              "| traps for the eye | [Look-alikes](Look_Alikes.md) |\n"
              "| two similar cases side by side | [Compared cases](Comparative_Cases/README.md) |\n"
              "| charts from December 2025 on | [Later cases](Later_Cases.md), after the replay sets |\n"
              "| a certain stock | [Charts by stock](By_Stock.md) |\n"
              "| a certain day | the months below |\n")
        t += ("\n## By setup\n\n‘With notes’ counts the chosen charts. ‘In the archive’ counts the charts that belong to a trade with this setup, "
              "by his own label or by the side of the trade. One chart can count for several setups.\n\n"
              "| Setup | Good | Failed | Rejected | Missed | Look-alike | Later | In the archive |\n|---|---|---|---|---|---|---|---|\n")
        total = Counter(s for r in charts for s in self.chart_setups(r["img_id"]))
        for sid in self.setups:
            mine, cells = [p for p in self.picks if p["setup_id"] == sid], []
            for folder in ("Successful_Setups", "Failed_Setups", "Rejected_Opportunities", "Missed_Opportunities", "Look_Alikes"):
                hits = [p for p in mine if not p["later"] and FOLDER[p["kind"]] == folder]
                cells.append(f"[{len(hits)}]({rel(hits[0]['page'], page)}#{slug(self.name(sid))})" if hits else "–")
            hits = [p for p in mine if p["later"]]
            cells.append(f"[{len(hits)}](Later_Cases.md#{slug(self.name(sid))})" if hits else "–")
            t += (f"| [{self.name(sid)}](Pattern_Recognition_Guide.md#{slug(self.name(sid))}) | {' | '.join(cells)} | {total[sid]} |\n")
        t += ("\n## By month\n\nThe month is that of the trading session a chart belongs to. A chart can show older days.\n\n"
              "| Month | Charts | Other images |\n|---|---|---|\n")
        for month, name, n, other, later in months:
            t += f"| [{name}](Charts_by_Month/{month}.md){' (later evidence)' if later else ''} | {n} | {other} |\n"
        top = sorted(found.items(), key=lambda x: (-sum(x[1].values()), x[0]))[:20]
        t += (f"\n## The stocks with the most charts\n\n{len(found)} stocks have a chart. The first twenty:\n\n"
              + ", ".join(f"[{k}](By_Stock.md#{k[0].lower()}) ({sum(v.values())})" for k, v in top) + ".\n")
        cut = sorted((r for r in charts if r["shows_outcome"] == "no" and r["category"] != "daily_chart"), key=self.session)
        early = [r for r in cut if not r["later"]]
        t += (f"\n## Charts that stop before the outcome\n\n{len(early)} intraday charts from before December 2025 show no outcome. "
              "Use them for replays of your own: write the decision, then look for the next chart of the same day in the month page. "
              "Status lines and price tags can still give something away, so cover them.\n\n")
        for r in early:
            ticker = tidy((r["ticker"] or {}).get("value") or "stock not named")
            d = self.session(r)
            t += f"- [{ticker}, {d}, {self.kind(r)}]({rel(self.source(r['img_id']), page)}) ([month page](Charts_by_Month/{d[:7]}.md#{d}))\n"
        t += ("\n## Limits\n\n- The archive holds what he chose to post, mostly after the close. Dull days are missing.\n"
              "- Dates come from the chart where they are visible, else from the session. "
              f"{sum((r['chart_date'] or {}).get('value') is None for r in charts)} charts show no date.\n"
              "- Descriptions were written while looking at the picture and are readings. Prices read from an axis are approximate.\n"
              "- Three charts are shown as crops, because the strip under the picture holds or may hold an account number.\n")
        return page, t

    def build(self):
        pages, months = self.months()
        by_stock, text, found = self.by_stock()
        pages[by_stock] = text
        guide, later = self.guide()
        pages[VISUAL / "Pattern_Recognition_Guide.md"] = guide
        early = [p for p in self.picks if not p["later"]]
        for key, stem, family in FAMILIES:
            page = VISUAL / "Successful_Setups" / f"{stem}.md"
            pages[page] = self.gallery(page, f"{family}: good examples", INTRO["Successful_Setups"], [p for p in early if p["page"] == page])
        for folder, title in TITLE.items():
            page = VISUAL / ("Look_Alikes.md" if folder == "Look_Alikes" else f"{folder}/{folder}.md")
            pages[page] = self.gallery(page, title, INTRO[folder], [p for p in early if p["page"] == page])
        pages[VISUAL / "Later_Cases.md"] = self.later_cases(later)
        page, text = self.index(months, found)
        pages[page] = text
        return {p: honest_marks(t) for p, t in pages.items()}

    def crops(self):
        for iid, keep in CROPPED.items():
            path = VISUAL / "charts" / f"{iid}.png"
            if not path.exists():
                from PIL import Image
                im = Image.open(REPO_ROOT / self.charts[iid]["path"]).convert("RGB")
                path.parent.mkdir(parents=True, exist_ok=True)
                im.crop((0, 0, im.width, int(im.height * keep))).save(path)
                print("cropped", path.name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    lib = Library()
    if not a.check:
        lib.crops()
    pages, stale = lib.build(), []
    for path, text in pages.items():
        if a.check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(path.name)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    if a.check:
        print("out of date: " + ", ".join(stale) if stale else "the visual library is current")
        sys.exit(1 if stale else 0)
    print(f"{len(pages)} pages, {sum(map(len, pages.values())):,} characters")


if __name__ == "__main__":
    main()
