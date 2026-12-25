"""Parse both cleaned Discord logs into the canonical message dataset.

Outputs (all deterministic):
  01_Data/Messages.jsonl   one record per Discord message, original order preserved
  01_Data/Attachments.csv  one row per attachment reference, linked to message + image id
  01_Data/Authors.json     pseudonym table summary (no raw student handles)
  01_Data/Retired_IDs.json IDs that may never be used again (only written when there are any)

Timestamps in the export are DD/MM/YYYY HH:MM in Hong Kong time (DECISIONS.md D-003).
Student handles become STU-### pseudonyms, also where a message @mentions another member (the text is
otherwise unchanged and content_sha1 hashes the original text).

IDs and pseudonyms survive a new export. The committed Messages.jsonl is the registry: a parsed message that
matches an entry keeps its message_id, and students keep the STU-### learnt from the matched messages. A match
is, in this order: same channel, posting time and content hash (equals pair off in file order); same channel,
time, text and attachments (only reactions or layout differ); the only message left on both sides for that
channel, time and role (edited). A new message gets the next number of its channel and day, a new student the
next STU-###. The numbers of vanished messages and students go to Retired_IDs.json. So an ID says nothing
about order within a day: use the file order or posted_hkt. Run "incremental_update.py --strict" to check
that the archive and Messages.jsonl agree.

Usage: python parse_messages.py           # keep the IDs of the registry
       python parse_messages.py --fresh   # number from scratch (first build); the same without a registry
"""
from __future__ import annotations

import argparse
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
    attachment_id, et_phase, language_tag, log_event, read_json, read_jsonl, rel, sha1_text,
)

RETIRED = DATA / "Retired_IDs.json"

HEADER_RE = re.compile(r"^### \[(\d{2})/(\d{2})/(\d{4}) (\d{2}):(\d{2})\] (.+?)\s*$")
ATTACH_RE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
REACT_RE = re.compile(r"\s*\{Reactions\}\s*(.*)$", re.S)
REACT_ITEM_RE = re.compile(r"(\S+?)(?:\s*\((\d+)\))?(?=\s|$)")
URL_RE = re.compile(r"https?://\S+")
MENTION_RE = re.compile(r"@[A-Za-z0-9_.\-]+")
FWD_RE = re.compile(r"\{Forwarded Message\}\s*Originally sent:\s*(\d{2})/(\d{2})/(\d{4}) (\d{2}):(\d{2})")


def parse_reactions(s: str):
    out = []
    for m in REACT_ITEM_RE.finditer(s.strip()):
        emoji, n = m.group(1), m.group(2)
        out.append({"emoji": emoji, "count": int(n) if n else 1})
    return out


def plain(text: str) -> str:
    """Text with @mentions blanked, so that masked and unmasked versions compare equal."""
    return MENTION_RE.sub("@", text)


def parse_channel(code: str, path: Path, manifest_by_path: dict) -> list[dict]:
    """Records of one log, without message_id; a student's author is still the handle (memory only)."""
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

    records = []
    for b in blocks:
        dd, mm, yyyy, hh, mi, author = b["m"].groups()
        local = datetime(int(yyyy), int(mm), int(dd), int(hh), int(mi), tzinfo=HKT)
        et = local.astimezone(ET)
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
        rec = {
            "message_id": None,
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
            "author": "OLIVER" if role == "oliver" else author,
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
            "_atts": atts,
        }
        records.append(rec)
    return records


def match_messages(old: list, new: list) -> tuple[list, list]:
    """Pairs (registry entry, parsed record): those with the same content, and the edited ones."""
    keys = (
        lambda m: (m["channel_code"], m["posted_hkt"], m["content_sha1"]),
        lambda m: (m["channel_code"], m["posted_hkt"], m["author_role"], plain(m["text"]), tuple(m["attachments"])),
        lambda m: (m["channel_code"], m["posted_hkt"], m["author_role"]),
    )
    found = []
    for n, key in enumerate(keys):
        left, right = defaultdict(list), defaultdict(list)
        for groups, msgs in ((left, old), (right, new)):
            for m in msgs:
                groups[key(m)].append(m)
        edited = n == 2
        pairs = [p for k, a in left.items() if not edited or len(a) == len(right.get(k, [])) == 1
                 for p in zip(a, right.get(k, []))]
        done = {id(m) for p in pairs for m in p}
        old = [m for m in old if id(m) not in done]
        new = [m for m in new if id(m) not in done]
        found.append(pairs)
    return found[0] + found[1], found[2]


def learn_pseudonyms(same: list, edited: list) -> dict:
    """handle -> STU-### from matched messages. An edited pair never gives a handle a number already taken."""
    known: dict[str, str] = {}
    for pairs in (same, edited):
        votes = defaultdict(Counter)
        for a, b in pairs:
            if a["author_role"] == b["author_role"] == "student":
                votes[b["author"]][a["author"]] += 1
        for handle, c in votes.items():
            pseudo = c.most_common(1)[0][0]
            if handle not in known and (pairs is same or pseudo not in known.values()):
                known[handle] = pseudo
    return known


def assign_ids(records: list, registry: list, retired: list) -> tuple[dict, list]:
    """Give every record its message_id and pseudonym. Return (handle -> STU-###, retired IDs)."""
    same, edited = match_messages(registry, records)
    for a, b in same + edited:
        b["message_id"] = a["message_id"]
    pseudonyms = learn_pseudonyms(same, edited)
    used = {m["message_id"] for m in registry} | {m["author"] for m in registry if m["author_role"] == "student"}
    used |= set(retired)
    highest = defaultdict(int)  # "R-20250101" or "STU" -> highest number ever used
    for i in used:
        stem, n = i.rsplit("-", 1)
        highest[stem] = max(highest[stem], int(n))

    def take(stem: str) -> str:
        highest[stem] += 1
        return f"{stem}-{highest[stem]:03d}"

    for r in records:
        if not r["message_id"]:
            r["message_id"] = take(f"{r['channel_code']}-{r['posted_hkt'][:10].replace('-', '')}")
        if r["author_role"] == "student":
            if r["author"] not in pseudonyms:
                pseudonyms[r["author"]] = take("STU")
            r["author"] = pseudonyms[r["author"]]
    present = {r["message_id"] for r in records} | {r["author"] for r in records}
    return pseudonyms, sorted(used - present)


def parse_archive(logs: dict, manifest_by_path: dict, registry: list, retired: list) -> tuple[list, list, list]:
    """Parse both logs against the registry. Return (messages, attachment references, retired IDs)."""
    records = [r for code in ("S", "R") for r in parse_channel(code, logs[code], manifest_by_path)]
    pseudonyms, retired = assign_ids(records, registry, retired)
    attachments = []
    for r in records:
        for k, a in enumerate(r.pop("_atts"), 1):
            attachments.append({**a, "message_id": r["message_id"], "channel": r["channel"], "index_in_message": k,
                                "posted_hkt": r["posted_hkt"], "author": r["author"],
                                "author_role": r["author_role"]})

    # @mentions of room members inside message text: replace the handle with the pseudonym.
    # content_sha1 stays the hash of the original text; mentions_masked marks the changed messages.
    masks = [(re.compile(rf"@{re.escape(h)}(?![A-Za-z0-9_])", re.I), f"@{p}")
             for h, p in sorted(pseudonyms.items(), key=lambda kv: -len(kv[0]))]
    for r in records:
        if "@" not in r["text"]:
            continue
        masked = r["text"]
        for rx, rep in masks:
            masked = rx.sub(rep, masked)
        if masked != r["text"]:
            r["text"] = masked
            r["mentions_masked"] = True
    return records, attachments, retired


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--fresh", action="store_true", help="ignore the registry and number from scratch")
    fresh = ap.parse_args().fresh
    manifest = read_json(CONTROL / "SOURCE_MANIFEST.json")
    by_path = {f["path"]: f for f in manifest["files"]}
    registry_file = DATA / "Messages.jsonl"
    fresh = fresh or not registry_file.exists()
    registry = [] if fresh else read_jsonl(registry_file)
    retired = [] if fresh or not RETIRED.exists() else read_json(RETIRED)
    all_msgs, all_atts, retired = parse_archive(CHANNELS, by_path, registry, retired)

    # student text posted under Oliver's account (00_Control/author_overrides.json)
    override_file = CONTROL / "author_overrides.json"
    if override_file.exists():
        overrides = read_json(override_file)["messages"]
        for r in all_msgs:
            if r["message_id"] in overrides:
                r["student_text"] = overrides[r["message_id"]]["extent"]  # "whole" or "part"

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
    # written before the registry is replaced, so an interrupted run loses no retired ID
    if retired:
        RETIRED.write_text(json.dumps(retired, indent=1) + "\n", encoding="utf-8", newline="\n")
    elif fresh:
        RETIRED.unlink(missing_ok=True)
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
        "note": "Student handles are replaced by STU-### pseudonyms. A student keeps the pseudonym in later "
                "exports (learnt from the messages already in Messages.jsonl) and a new student gets the next free "
                "number. A first build (--fresh) numbers in order of first appearance, My_Students_CLEAN.txt first.",
        "messages_total": len(all_msgs),
        "messages_by_channel": dict(Counter(m["channel"] for m in all_msgs)),
        "messages_by_role": dict(role_counts),
        "students_distinct": len({m["author"] for m in all_msgs if m["author_role"] == "student"}),
        "messages_per_author": [{"author": a, "channel": c, "messages": n} for (a, c), n in authors.most_common()],
        "attachment_refs": len(all_atts),
        "attachment_refs_missing": sum(1 for a in all_atts if not a["exists"]),
    }
    (DATA / "Authors.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    log_event("parse_messages", messages=len(all_msgs), attachments=len(all_atts), students=summary["students_distinct"])
    print({k: v for k, v in summary.items() if k != "messages_per_author"})


if __name__ == "__main__":
    main()
