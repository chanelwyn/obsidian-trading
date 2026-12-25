#!/usr/bin/env python3
"""Build the data files of the assistant package in 05_AI_Assistant/ from tracked records.

  python build_assistant.py           # write Knowledge_Base.jsonl, Setup_Definitions.json, Historical_Examples.jsonl,
                                      #       Counterexamples.jsonl, Evidence_Records.jsonl
  python build_assistant.py --check   # exit code 1 if a fresh build differs from the files on disk
The build also writes the size table in Integration_Guide.md. All pages of the folder must carry the same version.

Inputs: KR and CON blocks, setup pages and the glossary in 02_Methodology and 03_Visual_Library,
setup_taxonomy.json, 01_Data (both periods), the rule check of 06_Validation, the compared cases, and the
reviews of the contradictions and of the changes over time (Synthesis/P7-CON, P7-EVO).
Nothing is written by hand and nothing is added: a missing section or ID stops the build.
The later rule check refers to the setup conditions as they stood at the framework freeze, so the frozen
pages are read from git (commit in Framework_Freeze.json) to keep the condition numbers. Standard library only.
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from collections import Counter

import rule_check
from common import ASSISTANT, CONTROL, DATA, INTERMEDIATE, METHOD, OUTPUT_DIR, OUTPUT_DIRNAME, VALIDATION, git, read_json, read_jsonl
from extract_principles import EV_RX, IMG_RX, STATUS_RX, blocks, fields, sources
from integrate_later_evidence import CON_WORD, LATER_LINE, changes, details

AI = ASSISTANT
VERSION = "1.2"
TRD_RX = re.compile(r"\bTRD-\d{8}-[A-Z0-9.]+-\d{2}\b")
MSG_RX = re.compile(r"\b[RS]-\d{8}-\d{3}\b")
KR_RX = re.compile(r"\bKR-\d{4}\b")
CON_RX = re.compile(r"\bCON-\d{3}\b")
SET_RX = re.compile(r"\bSET-[A-Z]+(?:-[A-Z]+)*(?:-M\d+)?\b")
CJK_RUN = re.compile(r"[㐀-䶿一-鿿]+")
TAG_RX = re.compile(r"\[(EXPLICIT|OBSERVED|INFERRED|CONTEXT_DEPENDENT|CONTRADICTED|UNVERIFIED)[^\]·]*·\s*([A-Z]+(?:-[A-Z]+)?)[^\]]*\]")
# clauses that tell what happened afterwards: they are moved out of 'known_before'
HINDSIGHT_RX = re.compile(
    r"hindsight|\bshould have\b|\bit worked\b|\bworked out\b|\bstill failed\b|\bdid ?n[o']t work\b|\bwent on to\b|"
    r"\bstopped out\b|\btook (?:a |the )?profit\b|\bwon\b|\blost (?:money|big)\b|\bwinning\b|\blosing trade\b|"
    r"\bwas (?:wrong|right)\b|\bafterwards\b|\blater (?:ran|dropped|fell|rallied|broke)\b|"
    r"\bthen (?:dropped|ran|fell|rallied|collapsed|squeezed)\b|馬後炮", re.I)
# review verdict of a contradiction -> its status today
NOW = {"STILL_OPEN": "OPEN", "NO_NEW_EVIDENCE": "OPEN", "CORRECTED": "EXPLAINED"}
STATE = {"OPEN": "open", "LEANS": "leans to one side", "SETTLED": "settled later", "EXPLAINED": "explained", "RESOLVED": "explained"}
# word in the history of changes (P7-EVO) -> verdict
HISTORY = {"held": "supported", "held, thin": "supported", "held in part": "extended", "moved": "extended",
           "moved, thin": "extended", "not seen": "not_seen"}
# default decision stage by document, used only where neither Master_Rulebook heading nor its Detail links give one
DOC_STAGE = {"Psychology": "S0", "Market_Context": "S1", "Stock_Selection": "S2", "Entry_Logic": "S6",
             "Risk_Management": "S6", "Exit_Logic": "S7", "Trade_Management": "S7", "Decision_Hierarchy": "ALL",
             "Support_After_a_Fall": "S5"}


def die(msg):
    sys.exit(f"build_assistant: {msg}")


def clean(s):
    s = re.sub(r"\[([^\]]*)\]\([^)\s]*\)", r"\1", str(s or ""))
    return re.sub(r"\s+", " ", s.replace("**", "")).strip()


def uniq(seq):
    return list(dict.fromkeys(x for x in seq if x not in (None, "")))


def rel(p):
    return p.relative_to(OUTPUT_DIR).as_posix()


def front(text):
    out = {}
    if text.startswith("---"):
        for line in text[3:].partition("\n---")[0].splitlines():
            k, sep, v = line.partition(":")
            if sep:
                out[k.strip()] = v.strip()
    return out


# ------------------------------------------------------------------ data

class Data:
    def __init__(self):
        both = ("", "_Holdout")
        self.ev, self.trades, self.charts, self.period = {}, {}, {}, {}
        for suffix in both:
            per = "after_freeze" if suffix else "before_freeze"
            for name, key, store in (("Evidence", "evidence_id", self.ev), ("Trades", "trade_id", self.trades),
                                     ("Chart_Records", "img_id", self.charts)):
                for r in read_jsonl(DATA / f"{name}{suffix}.jsonl"):
                    store[r[key]] = r
                    self.period[r[key]] = per
        self.msgs = {m["message_id"]: m for m in read_jsonl(DATA / "Messages.jsonl")}
        self.qa = {}
        for suffix in both:
            for q in read_jsonl(DATA / f"QA_Pairs{suffix}.jsonl"):
                self.qa[q["qa_id"]] = q
                self.period[q["qa_id"]] = "after_freeze" if suffix else "before_freeze"


class Frozen:
    """Files as they stood at the framework freeze (read from git; current files if git cannot give them)."""

    def __init__(self):
        freeze = read_json(VALIDATION / "Framework_Freeze.json")
        self.commit, self.files = freeze["git_commit"], [f["path"] for f in freeze["files"]]
        self.cache, self.kr, self.con, missing = {}, set(), set(), 0
        for path in self.files:
            if not path.endswith(".md"):
                continue
            text = git("show", f"{self.commit}:{path}")
            if not text:
                missing += 1
                continue
            self.cache[path] = text
            for m in re.finditer(r"(?m)^#{2,4} ((?:KR|CON)-\d{3,4}) · ", text):
                (self.kr if m[1].startswith("KR") else self.con).add(m[1])
        self.ok = not missing
        if missing:
            print(f"warning: git cannot show {missing} frozen files; numbering follows the current pages", file=sys.stderr)

    def page(self, relpath):
        return self.cache.get(f"{OUTPUT_DIRNAME}/{relpath}")


# ------------------------------------------------------------------ setups

def setup_list():
    tax = read_json(METHOD / "setup_taxonomy.json")["setups"]
    have = {s["setup_id"] for s in tax}
    for page in sorted((METHOD / "Setups").glob("SET-*.md")):
        if page.stem not in have:
            fm = front(page.read_text(encoding="utf-8"))
            print(f"warning: {page.stem} has a page but no taxonomy entry", file=sys.stderr)
            tax.append({"setup_id": page.stem, "name": fm.get("title", page.stem), "aliases": [], "parent": None,
                        "direction": fm.get("direction", "UNKNOWN"), "family": fm.get("family", "UNKNOWN"),
                        "label_patterns": [], "working_definition": "UNKNOWN"})
    for s in tax:
        for k in ("setup_id", "name", "aliases", "direction", "family", "parent", "label_patterns", "working_definition"):
            if k not in s:
                die(f"taxonomy entry {s.get('setup_id')} has no field '{k}'")
        if not (METHOD / "Setups" / f"{s['setup_id']}.md").exists():
            die(f"{s['setup_id']} is in the taxonomy but has no page in 02_Methodology/Setups")
    return tax


def matchers(tax):
    return {s["setup_id"]: [re.compile(p, re.I) for p in s["label_patterns"]] for s in tax}


def setups_of(labels, match):
    return [sid for sid, pats in match.items() if any(p.search(str(x)) for p in pats for x in labels or [])]


def sections(text, where):
    out = {int(m[1]): m[2].strip() for m in re.finditer(r"(?ms)^## (\d{1,2})\. [^\n]*\n(.*?)(?=^## |\Z)", text)}
    gone = [n for n in range(1, 28) if n not in out]
    if gone:
        die(f"{where}: numbered sections missing: {gone}")
    return out


def items_of(body):
    """Bullets, table rows (as dicts) and paragraphs of one section, in order."""
    out, para, header, bullet = [], [], None, False

    def flush():
        if para:
            out.append(clean(" ".join(para)))
            para.clear()

    for line in body.split("\n"):
        s = line.strip()
        if s.startswith("|"):
            flush()
            cells = [c.strip() for c in s.strip("|").split("|")]
            if header is None:
                header = [c.lower() for c in cells]
            elif not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                out.append({h: clean(c) for h, c in zip(header, cells)})
            bullet = False
            continue
        header = None
        if re.match(r"^(- |\d+\. )", line):
            flush()
            para.append(re.sub(r"^(- |\d+\. )", "", line))
            bullet = True
        elif not s:
            if not bullet:  # an indented paragraph after an empty line still belongs to its bullet
                flush()
        elif bullet and not line.startswith(" "):
            flush()
            para.append(s)
            bullet = False
        else:
            para.append(s)
    flush()
    return out


def flat(x):
    return "; ".join(f"{k}: {v}" for k, v in x.items() if v) if isinstance(x, dict) else x


def texts(body):
    """The items of a section as text. A ‘Later evidence’ line joins the item above it, so neither is read alone."""
    out = []
    for t in (flat(x) for x in items_of(body)):
        if out and t.startswith("Later evidence:"):
            out[-1] = f"{out[-1]} [{t}]"
        else:
            out.append(t)
    return out


def bullets(text):
    """Mandatory conditions exactly as rule_check.py numbers them."""
    m = re.search(r"(?ms)^## 9\. [^\n]*\n(.*?)(?=^## |\Z)", text)
    if not m:
        return None
    return [clean(b) for b in re.split(r"(?m)^(?:- |\d+\. )", m[1])[1:]]


def rule_rows():
    """The merged rule check (first verdicts replaced by the auditor's), for every item in the result files."""
    every = {r["item"] for p in sorted(rule_check.RC.glob("RC?.jsonl")) for r in rule_check.jl(p)}
    original = rule_check.items
    rule_check.items = lambda: {i: {"group": "", "title": ""} for i in every}
    try:
        _, rows, _, bad = rule_check.load()
    finally:
        rule_check.items = original
    if bad:
        die("rule check files have problems: " + "; ".join(bad[:5]))
    return rows


def part_contradicted(row):
    return row["effect"].startswith("**Contradicted in")


def row_text(row):
    about = row["name"].partition(": ")[2] + ". " if part_contradicted(row) else ""
    return clean(f"{row['effect']}: {about}{row['text']}").rstrip(".") + "."


def indirect(rows):
    """Later evidence on rules that the rule check did not take one by one. Sources, most specific first: the change
    table of Later_Evidence.md, the reviewed history of changes, the verdict on the master rule a detail rule belongs to."""
    masters, changed, history, out = {}, {}, {}, {}
    for kr, kids in details().items():
        for k in kids:
            masters.setdefault(k, []).append(kr)
    for c in changes():
        for k in c["rules"]:
            changed.setdefault(k, []).append(c)
    text = (INTERMEDIATE / "Synthesis" / "P7-EVO" / "section.md").read_text(encoding="utf-8")
    for m in re.finditer(r"(?m)^\| (KR-\d{4})[^|]*\| ([^|]+) \| ([^|]+) \| ([^|]+) \|$", text):
        if m[2] not in HISTORY:
            die(f"history of changes: verdict '{m[2]}' of {m[1]} is not known")
        history[m[1]] = m
    for k in {*masters, *changed, *history} - set(rows):
        verdict, notes, ids = "via_master", [], []
        for c in changed.get(k, []):
            verdict = "contradicted_in_part" if part_contradicted(c) else verdict
            notes.append(row_text(c))
            ids += EV_RX.findall(c["reason"])
        if k in history:
            word, what, cited = history[k].groups()[1:]
            verdict = HISTORY[word] if verdict == "via_master" else verdict
            notes.append(f"Compared with the later months: {word}. {clean(what)}")
            ids += EV_RX.findall(cited)
        for kr in masters.get(k, []):
            new = rows[kr].get("new")
            notes.append(f"Its master rule {kr} is {rows[kr]['verdict']}{': ' + clean(new) if new else '.'}")
        out[k] = tested(verdict, " ".join(notes), uniq(ids))
    return out


def tested(verdict, note, ids=(), strength=None):
    """The field `later_evidence`. Strength: strong, some or thin (three, two or one trading dates); None where only a verdict is known."""
    return {"verdict": verdict, "strength": None if strength == "none" else strength, "note": note, "evidence_ids": list(ids)}


def later(item, rows, is_new, others=None):
    if item in rows:
        r = rows[item]
        note = r.get("finding", "") + (f" New: {r['new']}" if r.get("new") else "")
        parts = [c for c in changes() if item in c["rules"] and part_contradicted(c)]
        return tested(r["verdict"], clean(" ".join([note, *map(row_text, parts)])),
                      uniq((r.get("support") or []) + (r.get("against") or []) + [i for c in parts for i in EV_RX.findall(c["reason"])]),
                      r["strength"])
    if is_new:
        return tested("added_later", "Written after the framework freeze; not tested out of sample.")
    if item in (others or {}):
        return others[item]
    if item.startswith("CON-"):
        note = "Explained or resolved before the freeze. Only the contradictions still open then were reviewed again."
    else:
        note = "Neither checked itself nor covered by a master rule that was."
    return tested("not_checked", note)


def conditions(sid, current, frozen_text, rows):
    now = bullets(current)
    if now is None:
        die(f"{sid}: no section 9 (mandatory conditions)")
    before = bullets(frozen_text) if frozen_text else None

    def key(s):
        return TAG_RX.sub("", EV_RX.sub("", s)).lower()

    out, used = [], set()
    if before is None:  # page written after the freeze
        for i, text in enumerate(now, 1):
            out.append((f"{sid}-M{i}", text, later(f"{sid}-M{i}", rows, True), True))
        return out
    for i, old in enumerate(before, 1):
        scored = [(difflib.SequenceMatcher(None, key(old), key(t), autojunk=False).ratio(), j)
                  for j, t in enumerate(now) if j not in used]
        best = max(scored, default=(0, -1))
        listed = best[0] >= 0.6
        if listed:
            used.add(best[1])
        out.append((f"{sid}-M{i}", now[best[1]] if listed else old, later(f"{sid}-M{i}", rows, False), listed))
    for n, j in enumerate((j for j in range(len(now)) if j not in used), len(before) + 1):
        out.append((f"{sid}-M{n}", now[j], later(f"{sid}-M{n}", {}, True), True))
    return out


def with_parent(text, parent):
    """Name the conditions that ‘as in the parent entry’ stands for."""
    if not re.match(r"As in the parent entry", text) or not parent:
        return text
    n = len(bullets((METHOD / "Setups" / f"{parent}.md").read_text(encoding="utf-8")))
    return f"{text} Parent conditions: {', '.join(f'{parent}-M{i}' for i in range(1, n + 1))}."


def build_setups(data, tax, match, frozen, rows):
    out, pages = [], {}
    for s in tax:
        sid = s["setup_id"]
        path = METHOD / "Setups" / f"{sid}.md"
        text = path.read_text(encoding="utf-8")
        sec, fm = sections(text, rel(path)), front(text)
        mandatory, preferences = [], []
        for cid, ctext, lv, listed in conditions(sid, text, frozen.page(rel(path)), rows):
            entry = {"id": cid, "text": with_parent(ctext, s["parent"]), "later_verdict": lv["verdict"],
                     "later_strength": lv["strength"], "note": lv["note"]}
            if lv["verdict"] == "contradicted":
                preferences.append({**entry, "from": "section 9 at the freeze; demoted by later evidence"})
            elif not listed:
                preferences.append({**entry, "from": "section 9 at the freeze; no longer listed as mandatory"})
            else:
                mandatory.append(entry)
        for n, label in ((4, "market environment"), (5, "stock selection"), (6, "higher time frame")):
            preferences += [{"id": None, "text": t, "from": f"section {n}: {label}"} for t in texts(sec[n])]
        looks = []
        for x in items_of(sec[22]):
            t = flat(x)
            if isinstance(x, dict):
                case, liked, sep = x.get("case", ""), x.get("looked like", ""), x.get("separating feature", "")
            else:
                head = re.match(r"^(.{3,120}?[.:])(?:\s|$)", t)
                case = liked = head[1].rstrip(".:") if head else t[:100]
                m = re.search(r"Separating feature:\s*(.*)", t)
                sep = m[1] if m else t
            if re.match(r"UNKNOWN\b", t) or (not isinstance(x, dict) and (t.endswith(":") or not (EV_RX.search(t) or "SET-" in t))):
                continue
            if not isinstance(x, dict) and head and len(t) - len(head[0]) < 5 and not EV_RX.search(t):
                continue  # a heading in bold, its bullets follow as items of their own
            looks.append({"case": case, "looked_like": liked, "separating_feature": sep, "evidence_ids": uniq(EV_RX.findall(t))})
        examples = {}
        for kind, n in (("success", 20), ("failure", 21), ("missed", 23)):
            examples[kind] = uniq(t for x in items_of(sec[n]) if isinstance(x, dict) for t in TRD_RX.findall(flat(x)))
        for tid, t in sorted(data.trades.items()):
            if data.period[tid] != "after_freeze" or t.get("status") == "student_trade" or sid not in setups_of(t.get("setup_labels_raw"), match):
                continue
            result = (t.get("outcome") or {}).get("result")
            kind = "missed" if t.get("status") == "missed" else (
                {"win": "success", "loss": "failure"}.get(result) if t.get("status") == "taken" else None)
            if kind and tid not in examples[kind]:
                examples[kind].append(tid)
        counts = {}
        hit = match[sid]
        for per in ("before_freeze", "after_freeze"):
            def n_of(store, get):
                return sum(data.period[k] == per and any(p.search(str(x)) for p in hit for x in get(r))
                           for k, r in store.items())
            counts[per] = {
                "evidence": n_of(data.ev, lambda r: r.get("setup_labels_raw") or []),
                "trades": n_of(data.trades, lambda r: r.get("setup_labels_raw") or []),
                "charts": n_of(data.charts, lambda r: [json.dumps((r.get("interpretation") or {}).get("setup_candidates") or [], ensure_ascii=False)])}
        out.append({
            "setup_id": sid, "name": s["name"], "aliases": s["aliases"], "direction": s["direction"],
            "family": s["family"], "parent": s["parent"], "definition": s["working_definition"],
            "thesis": " ".join(texts(sec[3])), "mandatory_conditions": mandatory, "preferences": preferences,
            "optional_confirmation": texts(sec[10]), "entry_triggers": texts(sec[11]) + texts(sec[12]),
            "invalidation": texts(sec[13]), "stop": texts(sec[14]), "profit_taking": texts(sec[16]) + texts(sec[17]),
            "disqualifiers": texts(sec[18]), "visual_marks": texts(sec[7]) + texts(sec[8]), "look_alikes": looks,
            "examples": examples, "counts": counts, "confidence": fm.get("confidence") or s.get("confidence", "UNKNOWN"),
            "limitations": texts(sec[27]), "document": rel(path)})
        pages[sid] = (sec, frozen.page(rel(path)) is not None, rel(path), text)
    return out, pages


# ------------------------------------------------------------------ principles and contradictions

def stages():
    out, detail, stage = {}, {}, None
    text = (METHOD / "Master_Rulebook.md").read_text(encoding="utf-8")
    current = None
    for line in text.split("\n"):
        h = re.match(r"^### (S\d) ·", line)
        if h:
            stage, current = h[1], None
        elif line.startswith("### Across"):
            stage, current = "ALL", None
        m = re.match(r"^### (KR-\d{4}) ·", line)
        if m and stage:
            current = m[1]
            out[current] = stage
        if current and line.startswith("- **Detail:**"):
            for k in KR_RX.findall(line):
                detail.setdefault(k, stage)
    return {**detail, **out}


def glossary_terms():
    path = METHOD / "Trading_Glossary.md"
    if not path.exists():
        return []
    heads = re.findall(r"(?m)^#### (.+)$", path.read_text(encoding="utf-8"))
    return sorted({t for h in heads for t in CJK_RUN.findall(h)})


def evidence_dates(data, ids):
    d = sorted(data.ev[i]["trading_date"] for i in ids if i in data.ev and data.ev[i].get("trading_date"))
    return {"first": d[0], "last": d[-1]} if d else {"first": None, "last": None}


def keywords(data, terms, body, ids):
    ev = [data.ev[i] for i in ids if i in data.ev]
    labels = Counter(x for e in ev for x in e.get("setup_labels_raw") or [])
    topics = Counter(x for e in ev for x in e.get("topics") or [] if not x.startswith("setup:"))
    hay = body + " ".join(str(e.get("quote") or "") for e in ev)
    return uniq([k for k, _ in sorted(labels.items(), key=lambda x: (-x[1], x[0]))[:8]]
                + [k for k, _ in sorted(topics.items(), key=lambda x: (-x[1], x[0]))[:6]]
                + [t for t in terms if t in hay])


def record(**kw):
    base = {"id": None, "record_type": None, "category": None, "title": "", "principle": "", "reasoning": None,
            "applicable_context": [], "required_conditions": [], "supporting_conditions": [], "disqualifiers": [],
            "invalidation": [], "exceptions": [], "related_setups": [], "supporting_evidence_ids": [],
            "counterexample_ids": [], "chart_ids": [], "related_principle_ids": [], "date_range": {},
            "evidence_classification": [], "confidence": "UNKNOWN", "confidence_reason": "", "limitations": [],
            "retrieval_keywords": [], "decision_stage": "UNKNOWN", "holdout_status": "pre_freeze",
            "source_revision": None, "last_verified": None, "source_document": None, "status": None, "later_evidence": None,
            "text_for_search": ""}
    base.update(kw)
    base["text_for_search"] = clean(" | ".join(uniq(
        [base["title"], base["principle"], *base["applicable_context"], *base["exceptions"], *base["limitations"],
         " ".join(base["related_setups"]), " ".join(base["retrieval_keywords"])])))
    return base


def bears_on():
    """Contradiction -> setups it bears on, where its block does not name them."""
    out = dict(read_json(INTERMEDIATE / "Synthesis" / "P7-CON" / "bears_on.json")["setups"])
    for page in sorted((METHOD / "Setups").glob("SET-*.md")):
        for cid in uniq(CON_RX.findall(page.read_text(encoding="utf-8"))):
            out[cid] = uniq([*out.get(cid, []), page.stem])
    return out


def with_state(text, present):
    """The documents keep the state of a conflict at the freeze, ‘CON-021 (OPEN)’. Where that changed, add the state of today."""
    ids = uniq(CON_RX.findall(text))
    if re.search(r"\((?:all |both )?open\b", text, re.I) and any(present.get(i, "OPEN") != "OPEN" for i in ids):
        return f"{text} [State by June 2026: {', '.join(f'{i} {STATE[present[i]]}' for i in ids if i in present)}.]"
    return text


def doc_records(data, frozen, rows, terms, revision, checked_on):
    stage, others, bears = stages(), indirect(rows), bears_on()
    updates = {u["con_id"]: u for u in read_jsonl(INTERMEDIATE / "Synthesis" / "P7-CON" / "con_updates.jsonl")}
    out, seen = [], {}

    def con_later(cid, is_new):
        u = updates.get(cid)
        if u:
            verdict = "not_seen" if u["verdict"] in ("NO_NEW_EVIDENCE", "CORRECTED") else "extended"
            side = f" (side: {u['side']})" if u.get("side") not in (None, "none") else ""
            return tested(verdict, clean(f"{u['verdict']}{side}. {u['text']}"), u.get("evidence", []))
        return later(cid, {}, is_new)

    for path in sources():
        text = path.read_text(encoding="utf-8")
        for b in blocks(path):
            bid = b["id"]
            if bid in seen:
                die(f"{bid} is defined twice: {seen[bid]} and {rel(path)}")
            seen[bid] = rel(path)
            f = fields(b["lines"])
            body = "\n".join(b["lines"]).strip()
            new = bid not in (frozen.kr | frozen.con) if frozen.ok else front(text).get("holdout_status") == "includes_holdout"
            common = dict(id=bid, title=clean(b["title"]), source_document=rel(path), source_revision=revision,
                          holdout_status="added_after_holdout" if new else "pre_freeze",
                          decision_stage=stage.get(bid) or DOC_STAGE.get(path.stem, "UNKNOWN"),
                          related_principle_ids=[x for x in uniq(KR_RX.findall(body) + CON_RX.findall(body)) if x != bid],
                          chart_ids=uniq(IMG_RX.findall(body)))
            sets = uniq(re.sub(r"-M\d+$", "", s) for s in SET_RX.findall(body))
            if path.parent.name == "Setups":
                sets = uniq([path.stem] + sets)
            if b["kind"] == "KR":
                for need in ("statement", "classification"):
                    if not f.get(need):
                        die(f"{rel(path)}: {bid} has no '{need}' field")
                m = re.match(r"([A-Z_]+)([^·]*)·\s*\*\*Confidence:\*\*\s*([A-Z]+(?:-[A-Z]+)?)\s*[—–-]*\s*(.*)", f["classification"])
                if not m:
                    die(f"{rel(path)}: {bid}: classification line not understood: {f['classification'][:80]}")
                evidence = " ".join(v for k, v in f.items() if k.startswith("evidence"))
                applies, _, limits = f.get("applies when", "").partition("**Does not apply / limits:**")
                exceptions = f.get("counterexamples / exceptions", "")
                ids = uniq(EV_RX.findall(evidence))
                period = re.search(r"\*\*Period:\*\*\s*(\d{4}-\d\d-\d\d) to (\d{4}-\d\d-\d\d)", f.get("support timing", ""))
                statement, kind = clean(f["statement"]), f.get("type", "").lower()
                lv = later(bid, rows, new, others)
                out.append(record(
                    **common, record_type="principle", category=path.stem.lower(), principle=statement,
                    reasoning=clean(f.get("observed") or f.get("change class")) or None,
                    applicable_context=uniq([clean(applies).rstrip(" ;")]),
                    required_conditions=[statement] if kind.startswith("mandatory") else [],
                    supporting_conditions=[statement] if kind.startswith("preference") else [],
                    exceptions=uniq([clean(exceptions)]), related_setups=sets, supporting_evidence_ids=ids,
                    counterexample_ids=uniq(EV_RX.findall(exceptions) + TRD_RX.findall(exceptions)),
                    date_range={"first": period[1], "last": period[2]} if period else evidence_dates(data, ids),
                    evidence_classification=uniq([m[1]] + re.findall(r"CONTEXT_DEPENDENT|CONTRADICTED|INFERRED|OBSERVED|EXPLICIT", m[2])),
                    confidence=m[3], confidence_reason=clean(m[4]), limitations=uniq([clean(limits).strip(" ;")]),
                    retrieval_keywords=keywords(data, terms, body, ids), later_evidence=lv,
                    last_verified=checked_on if bid in rows else None))
            else:
                found = STATUS_RX.findall((f.get("status") or body).upper()) or STATUS_RX.findall(body.upper())
                status = (found[0] if f.get("status") else found[-1]) if found else "UNSTATED"
                positions = [f"{k.capitalize()}: {clean(v)}" for k, v in f.items()
                             if k not in ("status", "related", "evidence", "later evidence") and "explanation" not in k]
                why = clean(" ".join(v for k, v in f.items() if "explanation" in k)) or None
                ids = uniq(EV_RX.findall(LATER_LINE.sub("", body)))
                lv = con_later(bid, new)
                now = updates[bid]["verdict"] if bid in updates else status
                state = f"Status: {status}" + (f" at the freeze, {CON_WORD[now]} by June 2026" if bid in updates else "")
                conf = re.search(r"\((LOW|MEDIUM|HIGH)\b", f.get("status", ""))
                out.append(record(
                    **common, record_type="contradiction", category="contradiction",
                    principle=f"{clean(' '.join(positions or [body]))} {state}.", reasoning=why,
                    related_setups=uniq(sets + bears.get(bid, [])), supporting_evidence_ids=ids,
                    counterexample_ids=uniq(TRD_RX.findall(body)), date_range=evidence_dates(data, ids),
                    evidence_classification=["CONTRADICTED"], confidence=conf[1] if conf else "UNKNOWN",
                    confidence_reason="Level stated in the status line." if conf else "No level stated for this conflict.",
                    limitations=[state], status=NOW.get(now, now), retrieval_keywords=keywords(data, terms, body, ids), later_evidence=lv))
    return out


def condition_records(data, setups, pages, terms, revision, checked_on, rows):
    out = []
    for s in setups:
        entries = [(c, True) for c in s["mandatory_conditions"]] + [(c, False) for c in s["preferences"] if c["id"]]
        for c, mandatory in sorted(entries, key=lambda x: int(x[0]["id"].rsplit("-M", 1)[1])):
            ids, tag = uniq(EV_RX.findall(c["text"])), TAG_RX.search(c["text"])
            statement = clean(TAG_RX.sub("", EV_RX.sub("", c["text"]))).strip(" ,;·")
            statement = re.sub(r"(\s*,)+\s*$", "", statement)
            frozen_page = pages[s["setup_id"]][1]
            n = c["id"].rsplit("-M", 1)[1]
            lv = later(c["id"], rows, c["later_verdict"] == "added_later" or not frozen_page)
            out.append(record(
                id=c["id"], record_type="setup_condition", category="setup_condition",
                title=f"{s['name']}: {'condition' if mandatory else 'preference (was a condition)'} {n}",
                principle=statement, applicable_context=[f"{s['name']} ({s['direction']})"],
                required_conditions=[statement] if mandatory else [],
                supporting_conditions=[] if mandatory else [statement],
                related_setups=[s["setup_id"]], supporting_evidence_ids=ids, chart_ids=uniq(IMG_RX.findall(c["text"])),
                date_range=evidence_dates(data, ids), evidence_classification=[tag[1]] if tag else [],
                confidence=tag[2] if tag else "UNKNOWN",
                confidence_reason="Tag on the statement in the setup page." if tag else "The setup page gives no tag.",
                limitations=[] if mandatory else [lv["note"]],
                retrieval_keywords=uniq([s["name"], *s["aliases"], *keywords(data, terms, c["text"], ids)]),
                decision_stage="S5", holdout_status="pre_freeze" if frozen_page and lv["verdict"] != "added_later" else "added_after_holdout",
                source_revision=revision, source_document=s["document"], later_evidence=lv,
                last_verified=checked_on if c["id"] in rows else None))
    return out


def term_id(title):
    """TERM-… from the first form of a glossary heading."""
    first = re.split(r" [/(]|, ", title)[0].strip("‘’'\" ")
    return "TERM-" + re.sub(r"[^0-9A-Z㐀-䶿一-鿿]+", "-", first.upper()).strip("-")


def term_records(data, revision):
    """Glossary entries: what a word means in his posts, and where only students use it."""
    path = METHOD / "Trading_Glossary.md"
    text = path.read_text(encoding="utf-8")
    common = dict(record_type="term", category="glossary", source_document=rel(path), source_revision=revision, decision_stage="ALL")
    out = []
    for m in re.finditer(r"(?ms)^#### ([^\n]+)\n(.*?)(?=^#{1,4} |^<!-- |\Z)", text):
        points = [(k.strip().lower(), clean(v)) for k, v in re.findall(r"(?m)^- \*\*([^*]+?):\*\* (.*)$", m[2])]
        get = lambda start: next((v for k, v in points if k.startswith(start)), "")
        usage, basis = get("in oliver"), re.search(r"(EXPLICIT|OBSERVED|INFERRED|CONTEXT_DEPENDENT|UNVERIFIED)[^·]*·\s*(HIGH|MEDIUM|LOW)", get("language") or "")
        if not usage:
            die(f"glossary entry '{m[1]}' has no line on Oliver's usage")
        out.append(record(
            **common, id=term_id(m[1]), title=clean(m[1]), principle=usage, reasoning=get("gloss") or None,
            applicable_context=uniq([get("first and last use")]), limitations=uniq([get("ambiguity")]),
            examples=uniq([v for k, v in points if k == "example"]),
            related_setups=uniq(SET_RX.findall(get("related"))), supporting_evidence_ids=uniq(EV_RX.findall(m[2])),
            related_principle_ids=uniq(KR_RX.findall(m[2]) + CON_RX.findall(m[2])),
            date_range=evidence_dates(data, EV_RX.findall(m[2])), evidence_classification=[basis[1]] if basis else [],
            confidence=basis[2] if basis else "UNKNOWN", confidence_reason="Basis line of the glossary entry.",
            retrieval_keywords=[x.strip() for x in re.split(r"[/(),]", m[1]) if x.strip()],
            later_evidence=tested("not_checked", "Meaning taken from posts up to 30 November 2025. New or shifted terms have "
                                  "their own records.")))
    new = text.partition("### New or shifted terms")[2].partition("\n### ")[0]
    for term, meaning, seen in re.findall(r"(?m)^\| ([^|]+) \| ([^|]+) \| (\d{4}-\d\d-\d\d) \|$", new):
        out.append(record(
            **common, id=term_id(clean(term).replace('"', "")) + "-LATER", title=clean(term), principle=clean(meaning),
            applicable_context=[f"First seen {seen}"], related_principle_ids=uniq(KR_RX.findall(meaning)),
            date_range={"first": seen, "last": None}, confidence_reason="No level stated.", holdout_status="added_after_holdout",
            retrieval_keywords=re.findall(r'"([^"]+)"', term),
            later_evidence=tested("added_later", "New or shifted use, from the later months.")))
    return out


# ------------------------------------------------------------------ historical examples

def split_hindsight(value, moved, where):
    if isinstance(value, dict):
        return {k: split_hindsight(v, moved, f"{where}.{k}") for k, v in value.items()}
    if not isinstance(value, str) or not HINDSIGHT_RX.search(value):
        return value
    parts = re.split(r"(?<=[.;!?])\s+", value)
    keep = [p for p in parts if not HINDSIGHT_RX.search(p)]
    moved += [f"[from {where}] {p}" for p in parts if HINDSIGHT_RX.search(p)]
    return " ".join(keep) or None


def timing_of(data, t):
    ev = [data.ev[i] for i in t.get("evidence_ids") or [] if i in data.ev]
    if not ev:
        return "unknown"
    live = [e for e in ev if e.get("temporal_class") in ("PRE_DECISION", "DURING_EXECUTION")]
    if any(data.msgs[m]["et_phase"] in ("PRE", "RTH") and data.msgs[m]["et_date"] == t.get("trading_date")
           for e in live for m in e.get("message_ids") or [] if m in data.msgs):
        return "posted_live"
    return "told_later" if live else "after_the_fact"


def entry_time(t):
    for x in (t.get("execution") or {}).get("entries") or []:
        if isinstance(x, dict) and x.get("time_et"):
            return x["time_et"]
    d = t.get("decision_point")
    if isinstance(d, dict):
        return d.get("time_et")
    m = re.search(r"\b\d{1,2}:\d{2}\b", d or "")
    return m[0] if m else None


def by_side(sids, side, tax):
    """Children of a two-sided parent label that fit the side: read from the recorded side, not from his label."""
    either = {s["setup_id"] for s in tax if s["direction"] == "either"}
    return [s["setup_id"] for s in tax if s["parent"] in either and s["parent"] in sids and s["direction"] == side
            and s["setup_id"] not in sids]


def examples(data, match, names, tax):
    out = []
    for tid, t in sorted(data.trades.items(), key=lambda x: (x[1].get("trading_date") or "", x[0])):
        moved = []
        known = {k: split_hindsight(t.get(k), moved, f"known_before.{k}")
                 for k in ("market_context", "selection_rationale", "thesis", "plan")}
        sids = setups_of(t.get("setup_labels_raw"), match)
        chart_ids = t.get("chart_ids") or []
        student = t.get("status") == "student_trade" or bool(t.get("student")) or str(t.get("trader") or "").startswith("STU")
        pre = []
        for i in t.get("evidence_ids") or []:
            e = data.ev.get(i)
            if e and e.get("temporal_class") == "PRE_DECISION" and (student or e.get("author_role") == "oliver"):
                pre += [split_hindsight(e.get(k), [], k) for k in ("quote", "translation")]
        plan = known["plan"] if isinstance(known["plan"], dict) else {}
        search = uniq([t.get("ticker"), t.get("trading_date"), t.get("direction"), *(t.get("setup_labels_raw") or []),
                       *(names[s] for s in sids), known["market_context"], known["selection_rationale"], known["thesis"],
                       *(f"{k}: {v}" for k, v in plan.items() if v), *pre])
        notes = " ".join(uniq([t.get("hindsight_notes"), *moved]))
        out.append({
            "trade_id": tid, "trading_date": t.get("trading_date"), "ticker": t.get("ticker"), "setup_ids": sids,
            "setup_ids_by_side": by_side(sids, t.get("direction"), tax),
            "setup_labels_raw": t.get("setup_labels_raw") or [], "side": t.get("direction"), "status": t.get("status"),
            "time_et": entry_time(t), "known_before": known, "execution": t.get("execution"),
            "management": t.get("management"), "outcome": t.get("outcome"),
            "hindsight": {"mistakes": t.get("mistakes") or [], "lessons": t.get("lessons") or [], "notes": notes or None},
            "chart_ids": chart_ids, "chart_paths": [data.charts[c]["path"] for c in chart_ids if c in data.charts],
            "evidence_ids": t.get("evidence_ids") or [], "message_ids": t.get("message_ids") or [],
            "confidence": t.get("confidence"), "confidence_reason": t.get("confidence_reason"),
            "timing_class": timing_of(data, t),
            "period": "after_freeze" if (t.get("trading_date") or "") >= "2025-12-01" else data.period[tid],
            "result_documented": (t.get("outcome") or {}).get("result") in ("win", "loss", "mixed", "scratch"),
            "is_student_trade": student, "text_for_search": clean(" | ".join(str(x) for x in search))})
    return out


# ------------------------------------------------------------------ evidence records

def evidence(data):
    """One line per evidence record and per question with its answer, for looking up a cited ID."""
    out = []
    for i, e in data.ev.items():
        # the time of the message the record is about: its first message can be the question before it
        own = next(data.msgs[m] for m in e["message_ids"] if data.msgs[m]["posted_hkt"][:16] == e["posted_hkt"][:16])
        out.append({
            "id": i, "kind": "evidence", "author": e["author"], "trading_date": e.get("trading_date"),
            "posted_et": own["posted_et"], "temporal_class": e.get("temporal_class"),
            "told_afterwards": bool(e.get("retrospective_account")), "tickers": e.get("tickers") or [],
            "quote": e.get("quote"), "translation": e.get("translation"), "summary": e.get("summary"),
            "setup_labels_raw": e.get("setup_labels_raw") or [], "classification": e.get("classification"),
            "confidence": e.get("confidence"), "counter_evidence_ids": e.get("counter_evidence_ids") or [],
            "chart_ids": e.get("chart_ids") or [], "message_ids": e["message_ids"], "period": data.period[i]})
    for i, q in data.qa.items():
        first = data.msgs[q["question_message_ids"][0]]
        out.append({
            "id": i, "kind": "question", "author": "OLIVER", "trading_date": None, "posted_et": first["posted_et"],
            "question": q["question_summary"], "summary": q["answer_summary"], "quote": q.get("answer_quote"),
            "translation": q.get("translation"), "evidence_ids": q.get("evidence_ids") or [],
            "message_ids": q["question_message_ids"] + q["answer_message_ids"], "period": data.period[i]})
    return sorted(out, key=lambda r: (r["posted_et"], r["id"]))


# ------------------------------------------------------------------ counterexamples

def counterexamples(data, kb, setups, pages, match, rows):
    found = []  # (later?, kind rank, key, record)
    KINDS = ["rule_exception", "failed_trade", "pass", "look_alike", "compared_pair", "later_contradiction"]
    pre_charts = lambda ids: uniq(c for i in ids if i in data.trades for c in data.trades[i].get("chart_ids") or [])

    def add(kind, key, later_source, limits, looked, separated, doc, recognisable="unknown", trade_ids=(), evidence=(), charts=()):
        r = {"id": None, "kind": kind, "limits": uniq(limits), "looked_like": clean(looked), "what_separated": clean(separated),
             "recognisable_before": recognisable, "trade_ids": uniq(trade_ids), "evidence_ids": uniq(evidence),
             "chart_ids": uniq(charts), "source_document": doc}
        r["text_for_search"] = clean(" | ".join([r["looked_like"], r["what_separated"], " ".join(r["limits"])]))
        found.append((int(bool(later_source)), KINDS.index(kind), key, r))

    by_id = {k["id"]: k for k in kb if k["record_type"] in ("contradiction", "principle")}
    empty = re.compile(r"(none\b|no (documented |stated |clear )?(counterexample|exception)|unknown\b|not (documented|stated|applicable)|"
                       r"searched\b|see ‘Does not apply’|within-family variants)", re.I)
    for k in kb:
        if k["record_type"] == "principle":
            for text in k["exceptions"]:
                if empty.match(text):
                    continue
                ids = EV_RX.findall(text)
                named = [by_id[i] for i in uniq(CON_RX.findall(text) + KR_RX.findall(text)) if i in by_id]
                if named and not ids and not TRD_RX.search(text):  # only the number of a conflict or a rule: say what it is and cite its evidence
                    said, mark, state = text.partition(" [State by June")
                    text = f"{said.rstrip('. ')}. {'; '.join(c['id'] + ': ' + c['title'] for c in named)}.{mark}{state}"
                    ids = [i for c in named for i in c["supporting_evidence_ids"][:3]]
                add("rule_exception", k["id"], k["holdout_status"] != "pre_freeze", [k["id"]], k["title"], text,
                    k["source_document"], trade_ids=TRD_RX.findall(text), evidence=ids, charts=IMG_RX.findall(text))

    covered = set()
    for s in setups:
        sid = s["setup_id"]
        sec, old, doc, _ = pages[sid]
        for n, x in enumerate(items_of(sec[24])):
            t = flat(x)
            if EV_RX.search(t) or TRD_RX.search(t):
                add("rule_exception", f"{sid}-24-{n:03d}", not old, [sid], f"{s['name']}: exception or variation", t, doc,
                    trade_ids=TRD_RX.findall(t), evidence=EV_RX.findall(t), charts=IMG_RX.findall(t))
        for n, x in enumerate(items_of(sec[21])):
            if isinstance(x, dict):
                t = flat(x)
                trades = TRD_RX.findall(t)
                covered.update(trades)
                own_words = x.get("oliver's own assessment", "UNKNOWN")
                add("failed_trade", f"{sid}-21-{n:03d}", not old, [sid],
                    f"{x.get('trading date', '')} {x.get('ticker', '')}: {x.get('what was known before the decision', '')}",
                    f"What happened: {x.get('what happened', 'UNKNOWN')}. Assessment: {own_words}",
                    doc, trade_ids=trades, evidence=EV_RX.findall(t), charts=IMG_RX.findall(t) or pre_charts(trades))
        for n, a in enumerate(s["look_alikes"]):
            t = a["case"] + " " + a["looked_like"] + " " + a["separating_feature"]
            add("look_alike", f"{sid}-22-{n:03d}", not old, [sid],
                a["case"] if a["looked_like"] == a["case"] else f"{a['case']}: {a['looked_like']}", a["separating_feature"], doc,
                trade_ids=TRD_RX.findall(t), evidence=a["evidence_ids"], charts=IMG_RX.findall(t))

    for tid, t in sorted(data.trades.items()):
        status, result = t.get("status"), (t.get("outcome") or {}).get("result")
        if status == "taken" and result == "loss" and tid not in covered:
            kind = "failed_trade"
        elif status in ("rejected", "watched") and "Not taken:" in (t.get("selection_rationale") or ""):
            kind = "pass"  # only with a documented reason against the trade
        else:
            continue
        idea = ""
        if kind == "pass":
            why = ["Not taken:" + t["selection_rationale"].split("Not taken:", 1)[1], *(t.get("lessons") or [])]
            idea = f". Idea: {t['thesis']}" if t.get("thesis") else ""
        else:
            why = [*(t.get("mistakes") or []), *(t.get("lessons") or []), t.get("hindsight_notes")]
        add(kind, tid, data.period[tid] == "after_freeze", setups_of(t.get("setup_labels_raw"), match),
            f"{t.get('trading_date')} {t.get('ticker')} {t.get('direction')}: {', '.join(t.get('setup_labels_raw') or []) or 'no label'}{idea}",
            " ".join(str(x) for x in uniq(why)) or "UNKNOWN: no reason is documented.", "01_Data/Trades_Holdout.jsonl"
            if data.period[tid] == "after_freeze" else "01_Data/Trades.jsonl",
            trade_ids=[tid], evidence=t.get("evidence_ids") or [], charts=t.get("chart_ids") or [])

    cases = INTERMEDIATE / "Synthesis" / "P5-CONTRAST" / "comparative_cases.jsonl"
    for c in read_jsonl(cases):
        for key in ("title", "setup_ids", "case_a", "case_b", "separating_variables", "recognisable_beforehand"):
            if key not in c:
                die(f"{c.get('cc_id')}: compared case has no field '{key}'")
        both = (c["case_a"], c["case_b"])
        add("compared_pair", c["cc_id"], c.get("holdout_status") != "pre_freeze", c["setup_ids"], f"{c['cc_id']}: {c['title']}",
            f"{c['separating_variables']} Dominant signal: {c.get('dominant_signal', 'UNKNOWN')} Missing: {c.get('missing_condition', 'UNKNOWN')}",
            "08_Intermediate/Synthesis/P5-CONTRAST/comparative_cases.jsonl",
            recognisable=str(c["recognisable_beforehand"]).lower() if str(c["recognisable_beforehand"]).lower() in ("yes", "partly", "no") else "unknown",
            trade_ids=[i for x in both for i in x.get("trade_ids") or []],
            evidence=[i for x in both for i in x.get("evidence_ids") or []],
            charts=[i for x in both for i in x.get("chart_ids") or []])

    by_day = {}
    for tid, t in data.trades.items():
        by_day.setdefault((t.get("trading_date"), t.get("ticker")), []).append(tid)
    for path in sorted(METHOD.glob("*.md")):
        m = re.search(r"(?ms)^## Compared cases\n(.*?)(?=^## |\Z)", path.read_text(encoding="utf-8"))
        for n, x in enumerate(items_of(m[1]) if m else []):
            if not isinstance(x, dict):
                continue
            t = flat(x)
            pair = x.get("pair", next(iter(x.values())))
            trades = [i for tk, d in re.findall(r"\b([A-Z]{2,5}) (\d{4}-\d\d-\d\d)", pair) for i in sorted(by_day.get((d, tk), []))]
            said = x.get("recognisable beforehand?", "").lower()
            recog = "partly" if said.startswith("partly") or (";" in said and "yes" in said) else (
                "yes" if said.startswith("yes") else "no" if said.startswith("no") else "unknown")
            new = not (path.name != "Support_After_a_Fall.md" and front(path.read_text(encoding="utf-8")).get("holdout_status") == "pre_freeze")
            add("compared_pair", f"{path.stem}-{n:03d}", new, [s for i in trades for s in setups_of(data.trades[i].get("setup_labels_raw"), match)],
                pair, f"Same at first sight: {x.get('same at first sight', 'UNKNOWN')}. What differed: {x.get('what differed', 'UNKNOWN')}",
                rel(path), recognisable=recog, trade_ids=trades, evidence=EV_RX.findall(t), charts=IMG_RX.findall(t))

    title = {k["id"]: k for k in kb}
    for item, r in sorted(rows.items()):
        if r["verdict"] not in ("contradicted", "extended", "supported") or not r.get("against"):
            continue
        if item not in title:
            die(f"rule check item {item} has no record in the knowledge base")
        ids = r["against"]
        kind = "later_contradiction" if r["verdict"] == "contradicted" else "rule_exception"
        add(kind, f"RC-{item}", True, [item], f"{title[item]['title']}: {title[item]['principle']}",
            f"Later evidence ({r['verdict']}): {r.get('finding', '')}", "06_Validation/Holdout_Rule_Check.md",
            trade_ids=[i for i in ids if i.startswith("TRD-")], evidence=[i for i in ids if i.startswith("EV-")],
            charts=[i for i in ids if i.startswith("IMG-")])

    return numbered([r for *_, r in sorted(found, key=lambda x: x[:3])])


def numbered(rows):
    """Give each counterexample the number it already has in the tracked file. New ones get the next free number.

    A record is the same if its content is the same; else if kind, limits, source and trades are; else if kind, limits and source are.
    """
    path = ASSISTANT / "Counterexamples.jsonl"
    old = read_jsonl(path) if path.exists() else []
    free, todo = {r["id"]: r for r in old}, list(rows)
    for keys in (("kind", "limits", "looked_like", "what_separated", "source_document"), ("kind", "limits", "source_document", "trade_ids", "evidence_ids"),
                 ("kind", "limits", "source_document", "looked_like"), ("kind", "limits", "source_document")):
        waiting = {}
        for i, r in free.items():
            waiting.setdefault(json.dumps([r[k] for k in keys]), []).append(i)
        for r in todo:
            ids = waiting.get(json.dumps([r[k] for k in keys]))
            if ids:
                r["id"] = ids.pop(0)
                del free[r["id"]]
        todo = [r for r in todo if not r["id"]]
    last = max((int(r["id"][3:]) for r in old), default=0)
    for n, r in enumerate(todo, last + 1):
        r["id"] = f"CX-{n:04d}"
    return sorted(rows, key=lambda r: r["id"])


# ------------------------------------------------------------------ build and check

def validate(data, kb, setups, ex, cx):
    have = {"EV": set(data.ev), "TRD": set(data.trades), "IMG": set(data.charts), "MSG": set(data.msgs),
            "KR": {k["id"] for k in kb if k["id"].startswith("KR-")}, "CON": {k["id"] for k in kb if k["id"].startswith("CON-")},
            "SET": {s["setup_id"] for s in setups} | {k["id"] for k in kb if k["record_type"] == "setup_condition"},
            "CX": {c["id"] for c in cx}}
    blob = "\n".join(json.dumps(x, ensure_ascii=False) for x in [*kb, *setups, *ex, *cx])
    pending_docs = {"KR": not (METHOD / "Later_Evidence.md").exists(), "CON": not (METHOD / "Later_Evidence.md").exists(),
                    "SET": not (METHOD / "Setups" / "SET-TRAPPED-GAP.md").exists()}
    errors, pending = [], []
    for kind, rx in (("EV", EV_RX), ("TRD", TRD_RX), ("IMG", IMG_RX), ("MSG", MSG_RX), ("KR", KR_RX), ("CON", CON_RX),
                     ("SET", SET_RX), ("CX", re.compile(r"\bCX-\d{4}\b"))):
        for i in sorted(set(rx.findall(blob)) - have[kind]):
            later_id = pending_docs.get(kind) and (re.match(r"KR-13[2-4]\d|CON-43\d", i) or i.startswith("SET-TRAPPED-GAP"))
            (pending if later_id else errors).append(i)
    for x in [*kb]:
        for i in x["later_evidence"]["evidence_ids"]:
            if i not in data.ev and i not in data.trades and i not in data.charts and i not in data.msgs and i not in data.qa:
                errors.append(f"{x['id']} later evidence {i}")
    if errors:
        die(f"{len(errors)} IDs do not exist in the data: {', '.join(errors[:15])}")
    if pending:
        print(f"warning: {len(pending)} IDs cited before their document exists: {', '.join(pending)}", file=sys.stderr)


def build():
    data, frozen, tax = Data(), Frozen(), setup_list()
    match, names = matchers(tax), {s["setup_id"]: s["name"] for s in tax}
    revision = read_json(CONTROL / "SOURCE_REVISION.json")["source_tree_hash"]
    checked_on = front((VALIDATION / "Holdout_Rule_Check.md").read_text(encoding="utf-8")).get("date")
    rows, terms = rule_rows(), glossary_terms()
    setups, pages = build_setups(data, tax, match, frozen, rows)
    docs = doc_records(data, frozen, rows, terms, revision, checked_on)
    conds = condition_records(data, setups, pages, terms, revision, checked_on, rows)
    kb = sorted([k for k in docs if k["record_type"] == "principle"], key=lambda k: k["id"]) + conds \
        + sorted([k for k in docs if k["record_type"] == "contradiction"], key=lambda k: k["id"]) + term_records(data, revision)
    present = {k["id"]: k["status"] for k in kb if k["record_type"] == "contradiction"}
    for k in kb:
        if k["record_type"] == "principle":
            k["exceptions"] = [with_state(x, present) for x in k["exceptions"]]
    for s in setups:
        s["open_conflicts"] = [
            {"id": k["id"], "status": k["status"], "conflict": k["title"], "via": None if s["setup_id"] in k["related_setups"] else s["parent"]}
            for k in kb if k["record_type"] == "contradiction" and k["status"] in ("OPEN", "LEANS")
            and {s["setup_id"], s["parent"]} & set(k["related_setups"])]
    ids = [k["id"] for k in kb]
    if len(ids) != len(set(ids)):
        die("duplicate IDs in the knowledge base: " + ", ".join(i for i, n in Counter(ids).items() if n > 1))
    ex = examples(data, match, names, tax)
    cx = counterexamples(data, kb, setups, pages, match, rows)
    family = {s["setup_id"]: s["parent"] for s in tax}
    links = {}
    for c in cx:
        for x in c["limits"]:
            links.setdefault(x, []).append(c["id"])
    for k in kb:
        k["counterexample_ids"] = uniq(links.get(k["id"], []) + k["counterexample_ids"])
    used = sorted({rel(p) for p in sources()} | {
        "02_Methodology/setup_taxonomy.json", "06_Validation/Holdout_Rule_Check.md", "06_Validation/Rule_Check",
        "06_Validation/Framework_Freeze.json", "08_Intermediate/Synthesis/P5-CONTRAST/comparative_cases.jsonl",
        "08_Intermediate/Synthesis/P7-CON", "00_Control/SOURCE_REVISION.json",
        *(f"01_Data/{n}{s}.jsonl" for n in ("Trades", "Evidence", "Chart_Records") for s in ("", "_Holdout")),
        "01_Data/QA_Pairs.jsonl", "01_Data/QA_Pairs_Holdout.jsonl", "01_Data/Messages.jsonl",
        "08_Intermediate/Synthesis/P7-EVO/section.md"})
    definitions = {"version": VERSION, "source_revision": revision, "generated_from": used, "setups": setups}
    assert set(family) == {s["setup_id"] for s in setups}
    validate(data, kb, setups, ex, cx)
    lines = lambda rs: "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rs)
    files = {"Knowledge_Base.jsonl": lines(kb),
             "Setup_Definitions.json": json.dumps(definitions, ensure_ascii=False, indent=1) + "\n",
             "Historical_Examples.jsonl": lines(ex), "Counterexamples.jsonl": lines(cx),
             "Evidence_Records.jsonl": lines(evidence(data))}
    moved = sum("[from known_before" in (e["hindsight"]["notes"] or "") for e in ex)
    stats = {"knowledge": dict(Counter(k["record_type"] for k in kb)), "setups": len(setups), "examples": len(ex),
             "counterexamples": dict(Counter(c["kind"] for c in cx)),
             "verdicts": dict(Counter(k["later_evidence"]["verdict"] for k in kb)),
             "records_without_evidence_ids": [k["id"] for k in kb if not k["supporting_evidence_ids"] and k["record_type"] != "term"],
             "trades_with_hindsight_moved_out_of_known_before": moved}
    return files, stats


LOAD = [
    ("The block in [SYSTEM_PROMPT.md](SYSTEM_PROMPT.md) (file size shown)", ["SYSTEM_PROMPT.md"],
     "the role, the short method, the refusals. Works alone, cites little"),
    ("[Context_Requirements.md](Context_Requirements.md), [Chart_Analysis_Protocol.md](Chart_Analysis_Protocol.md), "
     "[Uncertainty_Protocol.md](Uncertainty_Protocol.md), [Response_Template.md](Response_Template.md), "
     "[Decision_Framework.md](Decision_Framework.md)",
     ["Context_Requirements.md", "Chart_Analysis_Protocol.md", "Uncertainty_Protocol.md", "Response_Template.md", "Decision_Framework.md"],
     "how to read, ask, answer and abstain"),
    ("[Support_After_a_Fall.md](../02_Methodology/Support_After_a_Fall.md), [Holdout_Evaluation.md](../06_Validation/Holdout_Evaluation.md)",
     ["../02_Methodology/Support_After_a_Fall.md", "../06_Validation/Holdout_Evaluation.md"], "the weakest area and the known limits"),
    ("[Retrieval_Protocol.md](Retrieval_Protocol.md)", ["Retrieval_Protocol.md"], "how to search"),
    ("[Master_Rulebook.md](../02_Methodology/Master_Rulebook.md)", ["../02_Methodology/Master_Rulebook.md"], "the master rules with evidence"),
    ("Pages in [Setups/](../02_Methodology/Setups/) for the setups you study", ["../02_Methodology/Setups/*.md"], "one setup in full"),
    ("[Setup_Definitions.json](Setup_Definitions.json)", ["Setup_Definitions.json"], "all setups, structured"),
    ("[Counterexamples.jsonl](Counterexamples.jsonl)", ["Counterexamples.jsonl"], "why a reading may be wrong"),
    ("[Historical_Examples.jsonl](Historical_Examples.jsonl)", ["Historical_Examples.jsonl"], "past cases"),
    ("[Knowledge_Base.jsonl](Knowledge_Base.jsonl) and [Evidence_Records.jsonl](Evidence_Records.jsonl)",
     ["Knowledge_Base.jsonl", "Evidence_Records.jsonl"], "all rules, conditions and contradictions, and the words behind each cited ID"),
]


def rounded(n):
    """Two significant figures: the table should not change with every small edit."""
    step = 10 ** max(len(str(int(n))) - 2, 0)
    return int(round(n / step) * step)


def size_table():
    rows, total = ["| Order | Load | Size | Rough tokens | What it adds |", "|---|---|---|---|---|"], 0
    for n, (label, names, adds) in enumerate(LOAD, 1):
        paths = [p for name in names for p in (sorted((AI / name).parent.glob("*.md")) if "*" in name else [AI / name])]
        tokens, size = [], 0
        for p in paths:
            text = p.read_text(encoding="utf-8")
            cjk = sum(map(len, CJK_RUN.findall(text)))
            tokens.append(cjk + (len(text) - cjk) / 4)
            size += len(text.encode("utf-8"))
        total += sum(tokens)
        size = f"{rounded(size / 1000):,} KB" if size < 1e6 else f"{size / 1e6:.1f} MB"
        count = f"{rounded(sum(tokens)):,}"
        if len(paths) > 9:
            size, count = f"{len(paths)} pages, {size}", f"{rounded(min(tokens)):,} to {rounded(max(tokens)):,} each; {count} all"
        rows.append(f"| {n} | {label} | {size} | {count} | {adds} |")
    return "\n".join(rows) + f"\n\nAll ten together are about {total / 1e6:.1f} million tokens."


def guide():
    """Integration_Guide.md with the size table as it should be."""
    path = AI / "Integration_Guide.md"
    text = path.read_text(encoding="utf-8")
    new = re.sub(r"(?s)(<!-- sizes:start -->\n).*?(<!-- sizes:end -->)", lambda m: f"{m[1]}{size_table()}\n{m[2]}", text)
    return path, text, new


def other_versions():
    found = {p.name: (re.search(r"(?m)^version: (\S+)", p.read_text(encoding="utf-8")) or [None, "none"])[1] for p in AI.glob("*.md")}
    return {n: v for n, v in found.items() if v != VERSION}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    files, stats = build()
    for k, v in stats.items():
        if k == "records_without_evidence_ids":
            print(k, len(v), ", ".join(v[:20]))
        else:
            print(k, v)
    if a.check:
        differ = [n for n, t in files.items() if not (AI / n).exists() or (AI / n).read_text(encoding="utf-8") != t]
        path, now, fresh = guide()
        differ += [f"{path.name} (size table)"] * (now != fresh) + [f"{n} (version {v})" for n, v in other_versions().items()]
        print("matches a fresh build" if not differ else "DIFFERS from a fresh build: " + ", ".join(differ))
        return 1 if differ else 0
    AI.mkdir(parents=True, exist_ok=True)
    for n, t in files.items():
        (AI / n).write_text(t, encoding="utf-8", newline="\n")
        print("wrote", n, len(t.encode("utf-8")), "bytes")
    path, now, fresh = guide()
    if now != fresh:
        path.write_text(fresh, encoding="utf-8", newline="\n")
        print("wrote the size table in", path.name)
    if other_versions():
        print(f"pages that are not version {VERSION}:", other_versions())
    return 0


if __name__ == "__main__":
    sys.exit(main())
