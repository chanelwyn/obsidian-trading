"""Reserve the chronological holdout and write 06_Validation/Holdout_Manifest.json.

Rule (DECISIONS.md D-007): every source item whose trading date (header review blocks)
or ET posting date (all other messages) is on/after HOLDOUT_START is holdout.
Images, documents and conversations inherit the split of the message that first posted them.
Derived summaries (monthly MD/JSON, existing rulebook) span both periods and are excluded
from research until Phase 7.
Usage: python holdout.py
"""
from __future__ import annotations

import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CONTROL, DATA, VALIDATION, keep_stamps, log_event, now_iso, read_json, read_jsonl, sha1_text, write_json  # noqa: E402

HOLDOUT_START = "2025-12-01"


def message_split(msgs, blocks):
    """Return {message_id: 'training'|'holdout'} and per-block decision."""
    split = {}
    block_of = {}
    for b in blocks:
        key = b["header_trading_date"] or None
        for mid in b["message_ids"]:
            block_of[mid] = (b["block_id"], key)
    for m in msgs:
        if m["channel_code"] == "R":
            _, td = block_of[m["message_id"]]
            ref = td or m["et_date"]
        else:
            ref = m["et_date"]
        split[m["message_id"]] = "holdout" if ref >= HOLDOUT_START else "training"
    # headerless review blocks: take the split of the block's first message
    for b in blocks:
        first = split[b["message_ids"][0]]
        for mid in b["message_ids"]:
            split[mid] = first
    return split


def main() -> None:
    msgs = read_jsonl(DATA / "Messages.jsonl")
    blocks = read_jsonl(DATA / "Review_Blocks.jsonl")
    sessions = read_jsonl(DATA / "Session_Skeleton.jsonl")
    manifest = read_json(CONTROL / "SOURCE_MANIFEST.json")
    split = message_split(msgs, blocks)

    img_first = {}
    img_refs = defaultdict(set)
    for m in msgs:
        for att in m["attachments"]:
            img_refs[att].add(split[m["message_id"]])
        for iid in m["image_ids"]:
            img_first.setdefault(iid, split[m["message_id"]])
    att_split = {}
    for m in msgs:
        for att in m["attachments"]:
            att_split[att] = split[m["message_id"]]

    # duplicates crossing the boundary
    by_sha = defaultdict(list)
    for f in manifest["files"]:
        if f["role"] == "attachment":
            by_sha[f["sha256"]].append(f["attachment_id"])
    crossing = [ids for ids in by_sha.values() if len(ids) > 1 and len({att_split.get(i) for i in ids}) > 1]

    ses_split = {s["session_id"]: ("holdout" if s["trading_date"] >= HOLDOUT_START else "training") for s in sessions}
    review_sessions = [s for s in sessions if s["review_block_ids"]]
    eligible = len(review_sessions)
    held = [s for s in review_sessions if ses_split[s["session_id"]] == "holdout"]

    def ids(split_name, code):
        return [m["message_id"] for m in msgs if m["channel_code"] == code and split[m["message_id"]] == split_name]

    holdout_msgs = {"R": ids("holdout", "R"), "S": ids("holdout", "S")}
    out = {
        "generated_at": now_iso(),
        "generator": "07_Scripts/holdout.py",
        "holdout_start_et_date": HOLDOUT_START,
        "rule": "Trading date (header review blocks) or ET posting date (everything else) >= holdout_start_et_date. "
                "Images/documents inherit the split of the first message that posted them. Headerless review blocks "
                "inherit the split of their first message.",
        "justification": (
            "Chronologically last 18.9% of the 243 dated review sessions (46 sessions, 2025-12-01 to 2026-04-23), "
            "inside the 15-20% target. The cut sits in a natural gap (no dated review session between 2025-11-14 "
            "and 2025-11-30), which limits cross-boundary context, and gives five months of date coverage."),
        "eligible_review_sessions": eligible,
        "holdout_review_sessions": len(held),
        "holdout_fraction": round(len(held) / eligible, 4),
        "counts": {
            "messages_training": sum(1 for v in split.values() if v == "training"),
            "messages_holdout": sum(1 for v in split.values() if v == "holdout"),
            "messages_holdout_by_channel": {k: len(v) for k, v in holdout_msgs.items()},
            "unique_images_training": sum(1 for v in img_first.values() if v == "training"),
            "unique_images_holdout": sum(1 for v in img_first.values() if v == "holdout"),
            "review_blocks_holdout": sum(1 for b in blocks if split[b["message_ids"][0]] == "holdout"),
            "sessions_by_split": dict(Counter(ses_split.values())),
        },
        "duplicate_images_crossing_boundary": crossing,
        "holdout_session_ids": [s["session_id"] for s in held],
        "holdout_all_session_ids": sorted(k for k, v in ses_split.items() if v == "holdout"),
        "holdout_review_block_ids": [b["block_id"] for b in blocks if split[b["message_ids"][0]] == "holdout"],
        "holdout_message_ids": holdout_msgs,
        "holdout_image_ids": sorted(k for k, v in img_first.items() if v == "holdout"),
        "holdout_attachment_ids": sorted(k for k, v in att_split.items() if v == "holdout"),
        "excluded_until_phase7": [
            "Oliver Discord Achive/Master_Trading_System_Rulebook.md",
            "Oliver Discord Achive/oliver_monthly_kb.json",
            "Oliver Discord Achive/Oliver_Monthly_MD/ (all files)",
            "User vault notes outside SOURCE (02 Setup Card, 03 Replay, Replay Ticker List.md, etc.)",
        ],
        "leakage_controls": [
            "Research agents receive batch manifests that list only training message/image IDs.",
            "Holdout extraction outputs are written under 08_Intermediate/Holdout/ and are not read before the freeze.",
            "Derived summaries and the existing rulebook are excluded until Phase 7.",
            "Duplicate images are assigned by first appearance; boundary-crossing duplicates are listed above.",
            "Agents must not grep SOURCE logs for dates >= holdout start; show.py refuses holdout IDs unless --allow-holdout.",
        ],
    }
    out["split_fingerprint"] = sha1_text(",".join(holdout_msgs["R"] + holdout_msgs["S"]))
    path = VALIDATION / "Holdout_Manifest.json"
    write_json(path, keep_stamps(path, out, "generated_at"))
    log_event("holdout", start=HOLDOUT_START, sessions=len(held), fraction=out["holdout_fraction"])
    print({k: out[k] for k in ("holdout_review_sessions", "eligible_review_sessions", "holdout_fraction")}, out["counts"],
          "crossing:", crossing)


if __name__ == "__main__":
    main()
