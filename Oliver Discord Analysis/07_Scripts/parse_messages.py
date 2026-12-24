"""Parse both cleaned Discord logs into the canonical message dataset.

Outputs (all deterministic):
  01_Data/Messages.jsonl   one record per Discord message, original order preserved
  01_Data/Attachments.csv  one row per attachment reference, linked to message + image id
  01_Data/Authors.json     pseudonym table summary (no raw student handles)

Timestamps in the export are DD/MM/YYYY HH:MM in Hong Kong time (DECISIONS.md D-003).
Student handles become STU-### pseudonyms, also where a message @mentions another member (the text is
otherwise unchanged and content_sha1 hashes the original text).
Usage: python parse_messages.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    CHANNEL_NAMES, CHANNELS, CONTROL, DATA, ET, HKT, OLIVER_HANDLE, SOURCE_DIRNAME, UTC,
    attachment_id, et_phase, language_tag, log_event, read_json, rel, sha1_text,
)

HEADER_RE = re.compile(r"^### \[(\d{2})/(\d{2})/(\d{4}) (\d{2}):(\d{2})\] (.+?)\s*$")
ATTACH_RE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
REACT_RE = re.compile(r"\s*\{Reactions\}\s*(.*)$", re.S)
REACT_ITEM_RE = re.compile(r"(\S+?)(?:\s*\((\d+)\))?(?=\s|$)")
URL_RE = re.compile(r"https?://\S+")
FWD_RE = re.compile(r"\{Forwarded Message\}\s*Originally sent:\s*(\d{2})/(\d{2})/(\d{4}) (\d{2}):(\d{2})")


def parse_reactions(s: str):
    out = []
    for m in REACT_ITEM_RE.finditer(s.strip()):
        emoji, n = m.group(1), m.group(2)
        out.append({"emoji": emoji, "count": int(n) if n else 1})
    return out


def parse_channel(code: str, path: Path, manifest_by_path: dict, pseudonyms: dict, first_seen: list):
    lines = path.read_text(encoding="utf-8").split("\n")
    src_rel = rel(path)
    src_sha = manifest_by_path[src_rel]["sha256"]
    blocks = []
    cur = None
    for i, line in enumerate(lines, 1):
        m = HEADER_RE.match(line)
        if m:
            if cur:
                blocks.append(cur)
            cur = {"m": m, "start": i, "body": []}
        elif cur is not None:
            cur["body"].append((i, line))
        elif line.strip():
            raise ValueError(f"{src_rel}:{i}: text before first header")
    if cur:
        blocks.append(cur)

    seq = Counter()
    records, attachments = [], []
    for b in blocks:
        dd, mm, yyyy, hh, mi, author = b["m"].groups()
        local = datetime(int(yyyy), int(mm), int(dd), int(hh), int(mi), tzinfo=HKT)
        et = local.astimezone(ET)
        day = local.strftime("%Y%m%d")
        seq[day] += 1
        mid = f"{code}-{day}-{seq[day]:03d}"
        body_lines = [ln for _, ln in b["body"]]
        while body_lines and not body_lines[-1].strip():
            body_lines.pop()
        end_line = b["start"] + len(body_lines)
        raw = "\n".join(body_lines)
        # attachments
        atts = []
        for am in ATTACH_RE.finditer(raw):
            target = am.group(2).strip()
            relpath = f"{SOURCE_DIRNAME}/{target}"
            entry = manifest_by_path.get(relpath)
            att = {
                "attachment_id": attachment_id(target.split("/")[-1]),
                "path": relpath,
                "label": am.group(1),
                "exists": entry is not None,
                "content_type": entry["content_type"] if entry else None,
                "image_id": entry.get("image_id") if entry else None,
                "sha256": entry["sha256"] if entry else None,
            }
            atts.append(att)
        text = ATTACH_RE.sub("", raw)
        reactions = []
        rm = REACT_RE.search(text)
        if rm:
            reactions = parse_reactions(rm.group(1))
            text = text[: rm.start()]
        text = re.sub(r"\n{3,}", "\n\n", text).strip()
        fwd = FWD_RE.search(text)
        role = "oliver" if author == OLIVER_HANDLE else "student"
        if role == "oliver":
            pseudo = "OLIVER"
        else:
            if author not in pseudonyms:
                first_seen.append(author)
                pseudonyms[author] = f"STU-{len(first_seen):03d}"
            pseudo = pseudonyms[author]
        rec = {
            "message_id": mid,
            "channel": CHANNEL_NAMES[code],
            "channel_code": code,
            "order": len(records) + 1,
            "source_path": src_rel,
            "source_sha256": src_sha,
            "line_start": b["start"],
            "line_end": end_line,
            "posted_hkt": local.isoformat(timespec="minutes"),
            "posted_utc": local.astimezone(UTC).isoformat(timespec="minutes"),
            "posted_et": et.isoformat(timespec="minutes"),
            "et_date": et.strftime("%Y-%m-%d"),
            "et_weekday": et.strftime("%a"),
            "et_phase": et_phase(et),
            "author": pseudo,
            "author_role": role,
            "text": text,
            "lang": language_tag(text),
            "attachments": [a["attachment_id"] for a in atts],
            "image_ids": [a["image_id"] for a in atts if a["image_id"]],
            "reactions": reactions,
            "has_embed": "{Embed}" in text,
            "urls": URL_RE.findall(text),
            "forwarded_original_hkt": (
                datetime(int(fwd.group(3)), int(fwd.group(2)), int(fwd.group(1)), int(fwd.group(4)),
                         int(fwd.group(5)), tzinfo=HKT).isoformat(timespec="minutes") if fwd else None),
            "content_sha1": sha1_text(raw),
        }
        records.append(rec)
        for k, a in enumerate(atts, 1):
            attachments.append({**a, "message_id": mid, "channel": CHANNEL_NAMES[code], "index_in_message": k,
                                "posted_hkt": rec["posted_hkt"], "author": pseudo, "author_role": role})
    return records, attachments


def main() -> None:
    manifest = read_json(CONTROL / "SOURCE_MANIFEST.json")
    by_path = {f["path"]: f for f in manifest["files"]}
    pseudonyms: dict[str, str] = {}
    first_seen: list[str] = []
    all_msgs, all_atts = [], []
    for code in ("S", "R"):
        msgs, atts = parse_channel(code, CHANNELS[code], by_path, pseudonyms, first_seen)
        all_msgs += msgs
        all_atts += atts

    # student text posted under Oliver's account (00_Control/author_overrides.json)
    override_file = CONTROL / "author_overrides.json"
    if override_file.exists():
        overrides = read_json(override_file)["messages"]
        for r in all_msgs:
            if r["message_id"] in overrides:
                r["student_text"] = overrides[r["message_id"]]["extent"]  # "whole" or "part"

    # @mentions of room members inside message text: replace the handle with the pseudonym.
    # content_sha1 stays the hash of the original text; mentions_masked marks the changed messages.
    masks = [(re.compile(rf"@{re.escape(h)}(?![A-Za-z0-9_])", re.I), f"@{p}")
             for h, p in sorted(pseudonyms.items(), key=lambda kv: -len(kv[0]))]
    for r in all_msgs:
        if "@" not in r["text"]:
            continue
        masked = r["text"]
        for rx, rep in masks:
            masked = rx.sub(rep, masked)
        if masked != r["text"]:
            r["text"] = masked
            r["mentions_masked"] = True

    # conversation segmentation: new conversation after a 45-minute gap (per channel)
    for code in ("S", "R"):
        prev = None
        n = Counter()
        for r in (m for m in all_msgs if m["channel_code"] == code):
            t = datetime.fromisoformat(r["posted_utc"])
            if prev is None or (t - prev).total_seconds() > 45 * 60:
                day = r["message_id"].split("-")[1]
                n[day] += 1
                conv = f"CONV-{code}-{day}-{n[day]:02d}"
            r["conversation_id"] = conv
            prev = t

    DATA.mkdir(parents=True, exist_ok=True)
    with open(DATA / "Messages.jsonl", "w", encoding="utf-8", newline="\n") as f:
        for r in all_msgs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    cols = ["attachment_id", "message_id", "channel", "index_in_message", "posted_hkt", "author", "author_role",
            "path", "exists", "content_type", "image_id", "sha256", "duplicate_of_attachment"]
    first_by_hash = {}
    for a in all_atts:
        if a["sha256"] in first_by_hash:
            a["duplicate_of_attachment"] = first_by_hash[a["sha256"]]
        else:
            first_by_hash[a["sha256"]] = a["attachment_id"]
            a["duplicate_of_attachment"] = ""
    with open(DATA / "Attachments.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for a in all_atts:
            w.writerow(a)

    role_counts = Counter(m["author_role"] for m in all_msgs)
    authors = Counter((m["author"], m["channel"]) for m in all_msgs)
    summary = {
        "note": "Student handles are replaced by STU-### pseudonyms assigned in order of first appearance "
                "in My_Students_CLEAN.txt. Re-running this script reproduces the same mapping.",
        "messages_total": len(all_msgs),
        "messages_by_channel": dict(Counter(m["channel"] for m in all_msgs)),
        "messages_by_role": dict(role_counts),
        "students_distinct": len(first_seen),
        "messages_per_author": [{"author": a, "channel": c, "messages": n} for (a, c), n in authors.most_common()],
        "attachment_refs": len(all_atts),
        "attachment_refs_missing": sum(1 for a in all_atts if not a["exists"]),
    }
    (DATA / "Authors.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    log_event("parse_messages", messages=len(all_msgs), attachments=len(all_atts), students=len(first_seen))
    print({k: v for k, v in summary.items() if k != "messages_per_author"})


if __name__ == "__main__":
    main()
