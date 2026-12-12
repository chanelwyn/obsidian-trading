"""Validate agent outputs and canonical data.

  python validate.py --batch VB-R-2025-01-a     # one batch (visual / text / document)
  python validate.py --all-batches              # every batch with outputs; summary table
  python validate.py --coverage                 # write 00_Control/COVERAGE_REPORT.md
Exit code 1 when any checked batch fails.
Checks: files present and parseable, required keys and enums, every batch item covered exactly once,
IDs well-formed and existing, quotes found verbatim in the cited messages, no holdout IDs in training outputs.
"""
from __future__ import annotations

import argparse
import glob
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import BATCH_DIR, CONTROL, DATA, OUTPUT_DIR, VALIDATION, from_rel, now_iso, read_json, read_jsonl  # noqa: E402

CATEGORIES = {"intraday_chart", "daily_chart", "multi_timeframe", "weekly_or_longer", "level2_or_tape", "time_and_sales",
              "scanner_or_watchlist", "news_or_catalyst", "pnl_or_execution_log", "platform_settings", "slide_or_document",
              "text_screenshot", "social_media", "meme_or_reaction", "photo", "other"}
CLASSES = {"EXPLICIT", "OBSERVED", "INFERRED", "CONTEXT_DEPENDENT", "CONTRADICTED", "UNVERIFIED"}
CONF = {"HIGH", "MEDIUM", "LOW"}
TEMPORAL = {"PRE_DECISION", "DURING_EXECUTION", "POST_OUTCOME", "RETROSPECTIVE"}
MSG_RE = re.compile(r"^[SR]-\d{8}-\d{3}$")
EV_RE = re.compile(r"^EV-[SR]-\d{8}-\d{3}-[a-z]{1,2}$")
TRD_RE = re.compile(r"^TRD-\d{8}-[A-Z0-9.]{1,8}-\d{2}$")
SES_RE = re.compile(r"^SES-\d{8}$")
IMG_RE = re.compile(r"^IMG-[0-9a-f]{12}$")


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s or "")
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip().lower()


class Ctx:
    def __init__(self):
        self.msgs = {m["message_id"]: m for m in read_jsonl(DATA / "Messages.jsonl")}
        h = read_json(VALIDATION / "Holdout_Manifest.json")
        self.hold_msgs = set(h["holdout_message_ids"]["R"]) | set(h["holdout_message_ids"]["S"])
        self.hold_imgs = set(h["holdout_image_ids"])
        self.images = {f["image_id"] for f in read_json(CONTROL / "SOURCE_MANIFEST.json")["files"] if f.get("image_id")}


def check_visual(b, ctx, errs, warn, stats):
    out = from_rel(b["output"])
    if not out.exists():
        errs.append(f"missing output {b['output']}")
        return
    try:
        recs = read_jsonl(out)
    except ValueError as e:
        errs.append(str(e))
        return
    want = [it["img_id"] for it in b["images"]]
    got = Counter(r.get("img_id") for r in recs)
    missing = [i for i in want if i not in got]
    extra = [i for i in got if i not in want]
    dups = [i for i, n in got.items() if n > 1]
    if missing:
        errs.append(f"{len(missing)} images without record: {missing[:5]}")
    if extra:
        errs.append(f"records for images not in batch: {extra[:5]}")
    if dups:
        errs.append(f"duplicate records: {dups[:5]}")
    for r in recs:
        rid = r.get("img_id")
        if r.get("inspected") is not True:
            warn.append(f"{rid}: inspected != true ({r.get('non_chart_note') or r.get('uncertainty')})")
        if r.get("category") not in CATEGORIES:
            errs.append(f"{rid}: bad category {r.get('category')}")
        for k in ("visible", "interpretation", "shows_outcome", "readability", "uncertainty", "message_ids"):
            if k not in r:
                errs.append(f"{rid}: missing key {k}")
        for mid in r.get("message_ids", []):
            if mid not in ctx.msgs:
                errs.append(f"{rid}: unknown message {mid}")
    stats.update(records=len(recs), inspected=sum(1 for r in recs if r.get("inspected") is True),
                 categories=dict(Counter(r.get("category") for r in recs)),
                 escalate=sum(1 for r in recs if r.get("escalate")))


def check_text(b, ctx, errs, warn, stats, document=False):
    d = from_rel(b["output_dir"])
    if not d.exists():
        errs.append(f"missing output dir {b['output_dir']}")
        return
    own = set(b.get("message_ids", []))
    if document:
        own = {x["message_id"] for x in b["documents"]}
    allowed = own | set(b.get("context_only_message_ids", []))
    files = {p.name: p for p in d.iterdir()}
    for need in ["evidence.jsonl", "analysis.md"]:
        if need not in files:
            errs.append(f"missing {need}")
    ev = read_jsonl(files["evidence.jsonl"]) if "evidence.jsonl" in files else []
    quote_fail = []
    unlinked = []
    ev_ids = Counter(e.get("evidence_id") for e in ev)
    for e in ev:
        eid = e.get("evidence_id", "?")
        if not EV_RE.match(eid or ""):
            errs.append(f"bad evidence_id {eid}")
        elif not document and eid[3:17] not in own:
            errs.append(f"{eid}: anchor message not owned by batch")
        for k in ("classification", "confidence", "temporal_class"):
            v = e.get(k)
            ok = {"classification": CLASSES, "confidence": CONF, "temporal_class": TEMPORAL}[k]
            if v not in ok:
                errs.append(f"{eid}: bad {k} {v}")
        mids = e.get("message_ids") or []
        if not mids:
            errs.append(f"{eid}: no message_ids")
        for mid in mids:
            if mid not in ctx.msgs:
                errs.append(f"{eid}: unknown message {mid}")
            elif mid in ctx.hold_msgs and b["split"] == "training":
                errs.append(f"{eid}: HOLDOUT LEAK {mid}")
        for cid in e.get("chart_ids") or []:
            if cid not in ctx.images:
                errs.append(f"{eid}: unknown chart {cid}")
            elif cid in ctx.hold_imgs and b["split"] == "training":
                errs.append(f"{eid}: HOLDOUT LEAK {cid}")
        posted = {i for m in mids if m in ctx.msgs for i in ctx.msgs[m]["image_ids"]}
        if any(c not in posted for c in (e.get("chart_ids") or [])):
            unlinked.append(eid)
        q = e.get("quote")
        if q and not document:
            text = norm(" ".join(ctx.msgs[m]["text"] for m in mids if m in ctx.msgs))
            parts = [p for p in re.split(r"\s*(?:\.\.\.|…|\[\.\.\.\])\s*", q) if norm(p)]
            if not all(norm(p) in text for p in parts):
                quote_fail.append(eid)
    if unlinked:
        warn.append(f"{len(unlinked)} evidence items cite charts not posted by their message_ids (add the image message IDs): {unlinked[:5]}")
    dup_ev = [k for k, v in ev_ids.items() if v > 1]
    if dup_ev:
        errs.append(f"duplicate evidence ids {dup_ev[:5]}")
    if quote_fail:
        (errs if len(quote_fail) > max(2, 0.05 * len(ev)) else warn).append(
            f"{len(quote_fail)}/{len(ev)} quotes not found verbatim: {quote_fail[:6]}")
    trades = read_jsonl(files["trades.jsonl"]) if "trades.jsonl" in files else []
    for t in trades:
        if not TRD_RE.match(t.get("trade_id", "")):
            errs.append(f"bad trade_id {t.get('trade_id')}")
        for eid in t.get("evidence_ids", []):
            if eid not in ev_ids:
                warn.append(f"{t.get('trade_id')}: evidence {eid} not in this batch")
    sess = read_jsonl(files["sessions.jsonl"]) if "sessions.jsonl" in files else []
    for s in sess:
        if not SES_RE.match(s.get("session_id", "")):
            errs.append(f"bad session_id {s.get('session_id')}")
    if b["kind"] == "text" and b["channel"] == "R":
        blocks = read_jsonl(files["blocks.jsonl"]) if "blocks.jsonl" in files else []
        want = set(b["unit_ids"])
        got = {x.get("block_id") for x in blocks}
        if want - got:
            errs.append(f"blocks without assignment: {sorted(want - got)[:5]}")
    qa = read_jsonl(files["qa_pairs.jsonl"]) if "qa_pairs.jsonl" in files else []
    # coverage of Oliver messages: share of owned Oliver text messages cited by some evidence
    cited = {m for e in ev for m in e.get("message_ids", [])}
    oliver_text = [m for m in own if m in ctx.msgs and ctx.msgs[m]["author_role"] == "oliver" and ctx.msgs[m]["text"]]
    cov = len([m for m in oliver_text if m in cited]) / max(1, len(oliver_text))
    stats.update(evidence=len(ev), chart_unlinked=len(unlinked), trades=len(trades), sessions=len(sess), qa=len(qa),
                 quote_fail=len(quote_fail), oliver_text_msgs=len(oliver_text), oliver_cited_share=round(cov, 2))


def run_batch(bid, ctx):
    b = read_json(BATCH_DIR / f"{bid}.json")
    errs, warn, stats = [], [], {}
    if b["kind"] == "visual":
        check_visual(b, ctx, errs, warn, stats)
    else:
        check_text(b, ctx, errs, warn, stats, document=b["kind"] == "document")
    rep = from_rel(b["report"])
    if not rep.exists():
        errs.append(f"missing report {b['report']}")
    return {"batch_id": bid, "ok": not errs, "errors": errs, "warnings": warn, "stats": stats}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", nargs="*")
    ap.add_argument("--all-batches", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    ctx = Ctx()
    ids = a.batch or []
    if a.all_batches:
        for f in sorted(glob.glob(str(BATCH_DIR / "*.json"))):
            b = read_json(Path(f))
            out = b.get("output") or b.get("output_dir")
            if from_rel(out).exists():
                ids.append(b["batch_id"])
    bad = 0
    for bid in ids:
        r = run_batch(bid, ctx)
        bad += not r["ok"]
        print(f"{'PASS' if r['ok'] else 'FAIL'} {bid} {json.dumps(r['stats'], ensure_ascii=False)}")
        if not a.quiet:
            for e in r["errors"][:15]:
                print("   ERROR", e)
            for w in r["warnings"][:8]:
                print("   warn ", w)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
