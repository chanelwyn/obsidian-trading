#!/usr/bin/env python3
"""Check Phase 5+ methodology documents for ID integrity and holdout leakage.

Usage:
  python3 check_methodology.py "Oliver Discord Analysis/02_Methodology/Risk_Management.md" --kr 600-699 --con 40-59
  python3 check_methodology.py --all          # every .md in 02_Methodology (no range checks)

Checks: front matter present; KR/CON headings unique (and inside the given ranges); every EV-, IMG-,
TRD-, SES- and message ID cited exists in the merged training data; no holdout message, image or
session IDs; each KR block carries Classification, Confidence and Evidence lines. Exit code 1 on errors.
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

from common import DATA, METHOD, OUTPUT_DIR

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

EV_RX = re.compile(r"\bEV-[RS]-\d{8}-\d{3}-[a-z]{1,2}\b")
IMG_RX = re.compile(r"\bIMG-[0-9a-f]{12}\b")
TRD_RX = re.compile(r"\bTRD-\d{8}-[A-Z0-9.]+-\d{2}\b")
SES_RX = re.compile(r"\bSES-\d{8}\b")
MSG_RX = re.compile(r"(?<![A-Z]-)(?<!EV-)\b[RS]-\d{8}-\d{3}\b(?!-[a-z])")
KR_HEAD = re.compile(r"^#{2,4}\s+(KR-\d{4})\b", re.M)
CON_HEAD = re.compile(r"^#{2,4}\s+(CON-\d{3})\b", re.M)


def ids_from(name, key):
    with (DATA / name).open(encoding="utf-8") as fh:
        return {json.loads(x)[key] for x in fh if x.strip()}


def load_reference():
    ref = {
        "ev": ids_from("Evidence.jsonl", "evidence_id"),
        "ev_superseded": ids_from("Evidence_Superseded.jsonl", "evidence_id"),
        "img": ids_from("Chart_Records.jsonl", "img_id"),
        "trd": ids_from("Trades.jsonl", "trade_id"),
        "ses": ids_from("Sessions.jsonl", "session_id"),
        "msg": ids_from("Messages.jsonl", "message_id"),
    }
    hm = json.loads((OUTPUT_DIR / "06_Validation" / "Holdout_Manifest.json").read_text(encoding="utf-8"))
    hold_msgs = set()
    for v in (hm.get("holdout_message_ids") or {}).values():
        hold_msgs.update(v)
    ref["hold_msg"] = hold_msgs
    ref["hold_img"] = set(hm.get("holdout_image_ids") or [])
    ref["hold_ses"] = set(hm.get("holdout_all_session_ids") or [])
    return ref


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
    ev = set(EV_RX.findall(text))
    img = set(IMG_RX.findall(text))
    trd = set(TRD_RX.findall(text))
    ses = set(SES_RX.findall(text))
    msg = set(MSG_RX.findall(text))
    missing_ev = sorted(ev - ref["ev"] - ref["ev_superseded"])
    superseded = sorted(ev & ref["ev_superseded"])
    if missing_ev:
        errors.append(f"{len(missing_ev)} EV IDs not in Evidence.jsonl: {missing_ev[:12]}")
    if superseded:
        warnings.append(f"{len(superseded)} superseded EV IDs cited: {superseded[:8]}")
    for label, found, known, hold in (("IMG", img, ref["img"], ref["hold_img"]),
                                      ("TRD", trd, ref["trd"], set()),
                                      ("SES", ses, ref["ses"], ref["hold_ses"]),
                                      ("message", msg, ref["msg"], ref["hold_msg"])):
        leak = sorted(found & hold)
        if leak:
            errors.append(f"HOLDOUT {label} IDs cited: {leak[:10]}")
        unknown = sorted(found - known - hold)
        if unknown:
            (errors if label in ("IMG", "message") else warnings).append(
                f"{len(unknown)} {label} IDs not found: {unknown[:10]}")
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
        files += sorted(METHOD.rglob("*.md"))
    ok = all([check(f, ref, rng(a.kr), rng(a.con)) for f in files])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
