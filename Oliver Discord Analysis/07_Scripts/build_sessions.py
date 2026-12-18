"""Deterministic session skeleton.

Review channel: Oliver opens most daily reviews with a date header such as
"19-Aug-2024" or "13-April-2026". A review block starts at every header, and also at
the first message of a posting day whose gap from the previous message exceeds
GAP_HOURS (headerless blocks: commentary, videos, or reviews without a header).
Headerless blocks get their trading date(s) assigned later by the journal analyst.

Student channel: messages are linked to the ET date they were posted on, and live
messages (PRE/RTH/AH) are attached to that trading date's session.

Outputs:
  01_Data/Review_Blocks.jsonl
  01_Data/Session_Skeleton.jsonl
Usage: python build_sessions.py
"""
from __future__ import annotations

import re
import sys
from collections import OrderedDict, defaultdict
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CONTROL, DATA, log_event, read_json, read_jsonl, write_jsonl  # noqa: E402

GAP_HOURS = 18
PREAMBLE_MAX = 2
PREAMBLE_GAP_MIN = 5
MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
HEADER_RE = re.compile(
    r"^\s*(\d{1,2})\s*[-/ ]\s*(jan|feb|mar|apr|may|jun|jul|aug|sept|sep|oct|nov|dec)[a-z]*\.?"
    r"(?:\s*[-/ ,]\s*(\d{4}|\d{2}))?(?![\d])", re.I)

# NYSE full-day closures in the archive period (for anomaly flags only).
US_HOLIDAYS = {
    "2024-09-02", "2024-11-28", "2024-12-25", "2025-01-01", "2025-01-09", "2025-01-20", "2025-02-17",
    "2025-04-18", "2025-05-26", "2025-06-19", "2025-07-04", "2025-09-01", "2025-11-27", "2025-12-25",
    "2026-01-01", "2026-01-19", "2026-02-16", "2026-04-03", "2026-05-25", "2026-06-19", "2026-07-03",
}


def parse_header(text: str, posted: date):
    m = HEADER_RE.match(text)
    if not m:
        return None
    day = int(m.group(1))
    month = MONTHS[m.group(2).lower()[:3]]
    if m.group(3):
        year = int(m.group(3))
        year = year + 2000 if year < 100 else year
    else:
        year = posted.year if month <= posted.month else posted.year - 1
    try:
        return date(year, month, day), m.group(0).strip()
    except ValueError:
        return None


def main() -> None:
    msgs = read_jsonl(DATA / "Messages.jsonl")
    review = [m for m in msgs if m["channel_code"] == "R"]
    students = [m for m in msgs if m["channel_code"] == "S"]

    blocks = []
    cur = None
    prev_t = None
    for m in review:
        t = datetime.fromisoformat(m["posted_hkt"])
        posted = t.date()
        hdr = parse_header(m["text"], posted) if m["author_role"] == "oliver" else None
        new_day_gap = prev_t is None or (t - prev_t).total_seconds() > GAP_HOURS * 3600
        if hdr or new_day_gap or cur is None:
            if cur:
                blocks.append(cur)
            cur = {
                "block_id": None,
                "start_message_id": m["message_id"],
                "message_ids": [],
                "header_text": hdr[1] if hdr else None,
                "header_trading_date": hdr[0].isoformat() if hdr else None,
                "posted_first_hkt": m["posted_hkt"],
            }
        cur["message_ids"].append(m["message_id"])
        cur["posted_last_hkt"] = m["posted_hkt"]
        prev_t = t
    if cur:
        blocks.append(cur)

    by_id = {m["message_id"]: m for m in msgs}
    # Merge tiny headerless preambles (<= PREAMBLE_MAX messages ending <= PREAMBLE_GAP_MIN before a dated
    # block) into that dated block, e.g. a lone image posted a minute before "16-Jan-2025" (DE-01 C3.2).
    merged = []
    for b in blocks:
        if merged:
            prev = merged[-1]
            gap = (datetime.fromisoformat(by_id[b["message_ids"][0]]["posted_hkt"])
                   - datetime.fromisoformat(by_id[prev["message_ids"][-1]]["posted_hkt"])).total_seconds() / 60
            if (b["header_trading_date"] and not prev["header_trading_date"] and len(prev["message_ids"]) <= PREAMBLE_MAX
                    and gap <= PREAMBLE_GAP_MIN):
                b["message_ids"] = prev["message_ids"] + b["message_ids"]
                b["posted_first_hkt"] = prev["posted_first_hkt"]
                b["merged_preamble_message_ids"] = list(prev["message_ids"])
                merged[-1] = b
                continue
        merged.append(b)
    blocks = merged
    seq = defaultdict(int)
    for b in blocks:
        d = b["posted_first_hkt"][:10].replace("-", "")
        seq[d] += 1
        b["block_id"] = f"RB-{d}-{seq[d]:02d}"
        b["end_message_id"] = b["message_ids"][-1]
        b["n_messages"] = len(b["message_ids"])
        b["image_ids"] = [i for mid in b["message_ids"] for i in by_id[mid]["image_ids"]]
        b["n_images"] = len(b["image_ids"])
        b["posting_dates_hkt"] = sorted({by_id[mid]["posted_hkt"][:10] for mid in b["message_ids"]})
        anomalies = []
        if b["header_trading_date"]:
            td = date.fromisoformat(b["header_trading_date"])
            posted = date.fromisoformat(b["posted_first_hkt"][:10])
            lag = (posted - td).days
            b["review_lag_days"] = lag
            if td.weekday() >= 5:
                anomalies.append("header_date_is_weekend")
            if b["header_trading_date"] in US_HOLIDAYS:
                anomalies.append("header_date_is_us_market_holiday")
            if lag < 0:
                anomalies.append("header_date_after_posting_date")
            if lag > 5:
                anomalies.append(f"review_lag_{lag}_days")
            b["kind"] = "header_review"
        else:
            b["review_lag_days"] = None
            b["kind"] = "headerless"
        b["anomalies"] = anomalies
        b["text_preview"] = next((by_id[mid]["text"][:160] for mid in b["message_ids"] if by_id[mid]["text"]), "")
    # apply documented manual corrections (00_Control/session_overrides.json)
    ov_path = CONTROL / "session_overrides.json"
    overrides = {o["block_id"]: o for o in read_json(ov_path)["overrides"]} if ov_path.exists() else {}
    for b in blocks:
        o = overrides.get(b["block_id"])
        if o:
            if o.get("header_text") != b["header_text"]:
                raise SystemExit(f"override mismatch for {b['block_id']}: {b['header_text']!r}")
            if o.get("set_kind"):
                b["kind"] = o["set_kind"]
                b["header_text"] = by_id[b["message_ids"][0]]["text"][:40]
            b["header_trading_date_raw"] = b["header_trading_date"]
            b["header_trading_date"] = o["trading_date"]
            td = date.fromisoformat(o["trading_date"])
            b["review_lag_days"] = (date.fromisoformat(b["posted_first_hkt"][:10]) - td).days
            b["anomalies"] = [a for a in b["anomalies"] if not a.startswith(("review_lag_", "header_date_is_weekend"))]
            b["anomalies"].append("header_date_corrected:" + o["decision_ref"])
    # duplicate header dates
    seen = defaultdict(list)
    for b in blocks:
        if b["header_trading_date"]:
            seen[b["header_trading_date"]].append(b["block_id"])
    for b in blocks:
        if b["header_trading_date"] and len(seen[b["header_trading_date"]]) > 1:
            b["anomalies"].append("trading_date_has_multiple_header_blocks")

    write_jsonl(DATA / "Review_Blocks.jsonl", blocks)

    # session skeleton: one per header trading date, plus live student-room days
    sessions = OrderedDict()

    def ses(td: str):
        if td not in sessions:
            d = date.fromisoformat(td)
            sessions[td] = {
                "session_id": f"SES-{td.replace('-', '')}",
                "trading_date": td,
                "weekday": d.strftime("%a"),
                "us_market_holiday": td in US_HOLIDAYS,
                "review_block_ids": [],
                "review_message_count": 0,
                "review_image_count": 0,
                "student_live_message_ids": [],
                "student_live_oliver_messages": 0,
                "sources": [],
                "assignment": "deterministic",
            }
        return sessions[td]

    for b in blocks:
        if b["header_trading_date"]:
            s = ses(b["header_trading_date"])
            s["review_block_ids"].append(b["block_id"])
            s["review_message_count"] += b["n_messages"]
            s["review_image_count"] += b["n_images"]
    for m in students:
        if m["et_phase"] in ("PRE", "RTH", "AH"):
            s = ses(m["et_date"])
            s["student_live_message_ids"].append(m["message_id"])
            if m["author_role"] == "oliver":
                s["student_live_oliver_messages"] += 1
    for s in sessions.values():
        s["sources"] = (["review"] if s["review_block_ids"] else []) + (
            ["student_live"] if s["student_live_message_ids"] else [])
    ordered = [sessions[k] for k in sorted(sessions)]
    write_jsonl(DATA / "Session_Skeleton.jsonl", ordered)
    stats = {
        "review_blocks": len(blocks),
        "header_blocks": sum(1 for b in blocks if b["header_trading_date"]),
        "headerless_blocks": sum(1 for b in blocks if not b["header_trading_date"]),
        "blocks_with_anomalies": sum(1 for b in blocks if b["anomalies"]),
        "sessions_total": len(ordered),
        "sessions_with_review": sum(1 for s in ordered if s["review_block_ids"]),
        "sessions_student_live_only": sum(1 for s in ordered if not s["review_block_ids"]),
    }
    log_event("build_sessions", **stats)
    print(stats)
    for b in blocks:
        if b["anomalies"]:
            print(b["block_id"], b["header_text"], b["anomalies"])


if __name__ == "__main__":
    main()
