#!/usr/bin/env python3
"""Check the methodology documents for ID integrity and for later evidence in the wrong place.

Usage:
  python3 check_methodology.py "Oliver Discord Analysis/02_Methodology/Risk_Management.md" --kr 600-699 --con 40-59
  python3 check_methodology.py --all          # every .md in 02_ to 06_ and 09_, and those beside them (no range checks)

Checks: front matter present; KR/CON headings unique (and inside the given ranges); every EV-, IMG-,
TRD-, SES- and message ID cited exists in the data; every KR-, CON-, CC-, CX- and SET- ID cited is defined; each KR block carries Classification, Confidence and
Evidence lines; a sentence that calls an escalation open, unresolved or resolved agrees with 01_Data/Escalations*.jsonl. IDs of the holdout (trading dates from 2025-12-01) are allowed only
  - in documents with `holdout_status: includes_holdout`,
  - in lines that start with "- **Later evidence:**",
  - between <!-- later-evidence:start KEY --> and <!-- later-evidence:end KEY -->.
Everywhere else they are an error, so the frozen rules stay separate from what came later. Exit code 1 on errors.
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

from common import ASSISTANT, DATA, MASTERY, METHOD, OUTPUT_DIR, VALIDATION, VISUAL

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

EV_RX = re.compile(r"\bEV-[RS]-\d{8}-\d{3}-[a-z]{1,2}\b")
IMG_RX = re.compile(r"\bIMG-[0-9a-f]{12}\b")
TRD_RX = re.compile(r"\bTRD-\d{8}-[A-Z0-9.]+-\d{2}\b")
SES_RX = re.compile(r"\bSES-\d{8}\b")
MSG_RX = re.compile(r"(?<![A-Z]-)(?<!EV-)\b[RS]-\d{8}-\d{3}\b(?!-[a-z])")
KR_HEAD = re.compile(r"^#{2,4}\s+(KR-\d{4})\b", re.M)
CON_HEAD = re.compile(r"^#{2,4}\s+(CON-\d{3})\b", re.M)
DEFINED_RX = {"KR": re.compile(r"\bKR-\d{4}\b"), "CON": re.compile(r"\bCON-\d{3}\b"), "CC": re.compile(r"\bCC-\d{3}\b"),
              "CX": re.compile(r"\bCX-\d{4}\b"), "SET": re.compile(r"\bSET-[A-Z]+(?:-[A-Z]+)*(?:-M\d+)?\b")}
LATER = re.compile(r"<!-- later-evidence:start ([\w-]+) -->.*?<!-- later-evidence:end \1 -->|^- \*\*Later evidence:\*\*[^\n]*$", re.S | re.M)
STATUS = re.compile(r"^holdout_status: (\S+)", re.M)
ESC_RX = re.compile(r"\bESC-[A-Za-z0-9-]+-\d{2}\b")
ESC_WORDS = {"UNRESOLVED": re.compile(r"\b(?:unresolved|not (?:yet )?(?:re)?solved|not settled|under escalation|still (?:open|sought)|(?:stays?|remains?|is|are|left) open)\b"
                                        r"|(?<!the )\bopen(?=\s*[);,.]| escalation| question)", re.I),
             "RESOLVED": re.compile(r"(?<!un)(?<!not )(?<!not yet )\bresolved\b", re.I)}


def ids_from(name, key):
    path = DATA / name
    if not path.exists():
        return set()
    with path.open(encoding="utf-8") as fh:
        return {json.loads(x)[key] for x in fh if x.strip()}


def load_reference():
    """Known IDs by kind; the `hold_` sets hold the IDs of the holdout."""
    ref = {"msg": ids_from("Messages.jsonl", "message_id")}
    for kind, name, key in (("ev", "Evidence", "evidence_id"), ("ev_superseded", "Evidence_Superseded", "evidence_id"),
                            ("img", "Chart_Records", "img_id"), ("trd", "Trades", "trade_id"), ("ses", "Sessions", "session_id")):
        ref[kind] = ids_from(f"{name}.jsonl", key)
        ref["hold_" + kind] = ids_from(f"{name}_Holdout.jsonl", key) - ref[kind]
    ref["esc"] = {r["escalation_id"]: r["status"] for name in ("Escalations.jsonl", "Escalations_Holdout.jsonl") if (DATA / name).exists()
                  for r in map(json.loads, filter(str.strip, (DATA / name).open(encoding="utf-8")))}
    hm = json.loads((OUTPUT_DIR / "06_Validation" / "Holdout_Manifest.json").read_text(encoding="utf-8"))
    ref["hold_msg"] = {m for v in (hm.get("holdout_message_ids") or {}).values() for m in v}
    ref["hold_img"] |= set(hm.get("holdout_image_ids") or [])
    ref["hold_ses"] |= set(hm.get("holdout_all_session_ids") or [])
    ref["hold_ev"] |= ref["hold_ev_superseded"]
    pages = [p.read_text(encoding="utf-8") for d in (METHOD, VISUAL / "Comparative_Cases") for p in d.rglob("*.md")]
    lines = lambda name: [json.loads(x) for x in (ASSISTANT / name).open(encoding="utf-8") if x.strip()]  # noqa: E731
    setups = {p.stem for p in (METHOD / "Setups").glob("SET-*.md")}
    ref["defined"] = {"KR": {k for t in pages for k in KR_HEAD.findall(t)}, "CON": {k for t in pages for k in CON_HEAD.findall(t)},
                      "CC": {c for p in (VISUAL / "Comparative_Cases").glob("*.md") for c in re.findall(r"(?m)^#{2,4} (CC-\d{3})\b", p.read_text(encoding="utf-8"))},
                      "CX": {r["id"] for r in lines("Counterexamples.jsonl")},
                      "SET": setups | {r["id"] for r in lines("Knowledge_Base.jsonl") if r["record_type"] == "setup_condition"}}
    return ref


def wrong_escalations(text, status):
    """Sentences whose words for the state of an escalation differ from the data. A word belongs to the last escalation ID
    before it in the sentence, or else to the first one after it."""
    wrong = []
    for sentence in re.split(r"(?<=\.)\s+|\n", text):
        ids = [(m.start(), m[0]) for m in ESC_RX.finditer(sentence)]
        for said, rx in ESC_WORDS.items() if ids else ():
            for m in rx.finditer(sentence):
                esc = ([i for pos, i in ids if pos < m.start()] or [ids[0][1]])[-1]
                if status.get(esc, said) != said:
                    wrong.append(f"{esc} is {status[esc]}, the text says '{m[0]}': {sentence.strip()[:120]}")
    return wrong


def rng(s):
    if not s:
        return None
    a, b = s.split("-")
    return int(a), int(b)


def check(path, ref, kr_range=None, con_range=None):
    text = path.read_text(encoding="utf-8")
    errors, warnings = [], []
    if not text.startswith("---"):
        warnings.append("no YAML front matter")
    holes = sorted(set(re.findall(r"\{\{[^}\n]{0,40}\}\}", text)))
    if holes:
        errors.append(f"unfilled template placeholders: {holes[:5]} ({text.count('{{')} occurrences)")
    krs = KR_HEAD.findall(text)
    cons = CON_HEAD.findall(text)
    for name, ids, r in (("KR", krs, kr_range), ("CON", cons, con_range)):
        dup = [k for k, v in Counter(ids).items() if v > 1]
        if dup:
            errors.append(f"duplicate {name} headings: {dup}")
        if r:
            out = [i for i in ids if not r[0] <= int(i.split("-")[1]) <= r[1]]
            if out:
                errors.append(f"{name} outside range {r}: {out[:10]}")
    # KR block completeness
    blocks = re.split(r"^(?=#{2,4}\s+KR-\d{4})", text, flags=re.M)
    for b in blocks:
        m = KR_HEAD.match(b)
        if not m:
            continue
        body = b.split("\n#", 1)[0] if False else b
        for need in ("Classification", "Confidence", "Evidence"):
            if need not in body:
                warnings.append(f"{m.group(1)} lacks '{need}'")
    status = STATUS.search(text)
    frozen_part = "" if status and status[1] == "includes_holdout" else LATER.sub("", text)
    ev, img, trd, ses, msg = (set(rx.findall(text)) for rx in (EV_RX, IMG_RX, TRD_RX, SES_RX, MSG_RX))
    superseded = sorted(ev & (ref["ev_superseded"] | ref["hold_ev_superseded"]))
    if superseded:
        warnings.append(f"{len(superseded)} superseded EV IDs cited: {superseded[:8]}")
    for label, rx, found, kind in (("EV", EV_RX, ev - ref["ev_superseded"], "ev"), ("IMG", IMG_RX, img, "img"),
                                   ("TRD", TRD_RX, trd, "trd"), ("SES", SES_RX, ses, "ses"), ("message", MSG_RX, msg, "msg")):
        leak = sorted(set(rx.findall(frozen_part)) & ref["hold_" + kind])
        if leak:
            errors.append(f"HOLDOUT {label} IDs outside the marked places: {leak[:10]}")
        unknown = sorted(found - ref[kind] - ref["hold_" + kind])
        if unknown:
            (warnings if label in ("TRD", "SES") else errors).append(f"{len(unknown)} {label} IDs not found: {unknown[:10]}")
    for label, rx in DEFINED_RX.items():
        unknown = sorted(set(rx.findall(text)) - ref["defined"][label])
        if unknown:
            errors.append(f"{len(unknown)} {label} IDs not defined: {unknown[:10]}")
    unknown = sorted(set(ESC_RX.findall(text)) - set(ref["esc"]))
    if unknown:
        errors.append(f"{len(unknown)} escalation IDs not found: {unknown[:10]}")
    errors += wrong_escalations(text, ref["esc"])
    print(f"{path.name}: KR {len(krs)}, CON {len(cons)}, EV {len(ev)}, IMG {len(img)}, TRD {len(trd)}, "
          f"SES {len(ses)}, msg {len(msg)}, {len(text):,} chars")
    for e in errors:
        print("  ERROR", e)
    for w in warnings[:15]:
        print("  warn ", w)
    if len(warnings) > 15:
        print(f"  warn  ... {len(warnings) - 15} more")
    return not errors


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--kr")
    ap.add_argument("--con")
    a = ap.parse_args()
    ref = load_reference()
    files = [Path(f) for f in a.files]
    if a.all:
        files += sorted(p for d in (METHOD, VISUAL, MASTERY, ASSISTANT, VALIDATION, OUTPUT_DIR / "09_External_Audit") for p in d.rglob("*.md"))
        files += sorted(OUTPUT_DIR.glob("*.md"))
    ok = all([check(f, ref, rng(a.kr), rng(a.con)) for f in files])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
