"""Create deterministic work batches and register them in 00_Control/TASK_QUEUE.json.

Batch kinds
  VB  visual batches: unique images per channel per month, VISUAL_SIZE[channel] per batch
  TB  text batches: review blocks / student conversations per month (never split)
  DB  document batches: PDFs, DOCX, LTI, video frames
Holdout batches carry an "H" suffix (VBH, TBH, DBH) and live in the same folder but are
only dispatched after the framework freeze (DECISIONS.md D-007).
Existing task statuses in TASK_QUEUE.json are preserved.
Usage: python make_batches.py
"""
from __future__ import annotations

import sys
from collections import OrderedDict, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import BATCH_DIR, CONTROL, DATA, VALIDATION, log_event, now_iso, read_json, read_jsonl, write_json  # noqa: E402
from render_media import view_path  # noqa: E402

OUT_PREFIX = "Oliver Discord Analysis/"
VISUAL_SIZE = {"R": 20, "S": 15}
TEXT_MAX = {"R": 330, "S": 200}
CONTEXT_BEFORE, CONTEXT_AFTER = 5, 5
LETTERS = "abcdefghijklmnopqrstuvwxyz"


def chunk_by_size(items, size_of, limit):
    out, cur, n = [], [], 0
    for it in items:
        s = size_of(it)
        if cur and n + s > limit:
            out.append(cur)
            cur, n = [], 0
        cur.append(it)
        n += s
    if cur:
        out.append(cur)
    return out


def main() -> None:
    msgs = read_jsonl(DATA / "Messages.jsonl")
    blocks = read_jsonl(DATA / "Review_Blocks.jsonl")
    hold = read_json(VALIDATION / "Holdout_Manifest.json")
    manifest = read_json(CONTROL / "SOURCE_MANIFEST.json")
    files_by_att = {f.get("attachment_id"): f for f in manifest["files"] if f.get("attachment_id")}
    hold_msgs = set(hold["holdout_message_ids"]["R"]) | set(hold["holdout_message_ids"]["S"])
    split = {m["message_id"]: ("holdout" if m["message_id"] in hold_msgs else "training") for m in msgs}
    by_channel = {c: [m for m in msgs if m["channel_code"] == c] for c in ("R", "S")}
    pos = {m["message_id"]: (m["channel_code"], i) for c in by_channel for i, m in enumerate(by_channel[c])}
    block_of = {mid: b["block_id"] for b in blocks for mid in b["message_ids"]}
    month_of_block = {b["block_id"]: (b["header_trading_date"] or b["posted_first_hkt"][:10])[:7] for b in blocks}

    batches = []

    # ---------- visual batches ----------
    seen = set()
    vis_items = defaultdict(list)  # (channel, split, month) -> items
    all_refs = defaultdict(list)
    for m in msgs:
        for iid in m["image_ids"]:
            all_refs[iid].append(m["message_id"])
    for c in ("R", "S"):
        for m in by_channel[c]:
            for att in m["attachments"]:
                f = files_by_att[att]
                if not f["content_type"].startswith("image/"):
                    continue
                iid = f["image_id"]
                if iid in seen:
                    continue
                seen.add(iid)
                ch, i = pos[m["message_id"]]
                lo, hi = max(0, i - CONTEXT_BEFORE), min(len(by_channel[ch]), i + CONTEXT_AFTER + 1)
                month = month_of_block.get(block_of.get(m["message_id"]), m["et_date"][:7]) if c == "R" else m["et_date"][:7]
                vis_items[(c, split[m["message_id"]], month)].append({
                    "img_id": iid,
                    "path": f["path"],
                    "view_path": view_path(f),
                    "width": f.get("width"),
                    "height": f.get("height"),
                    "first_message_id": m["message_id"],
                    "message_ids": all_refs[iid],
                    "block_id": block_of.get(m["message_id"]),
                    "context_message_ids": [x["message_id"] for x in by_channel[ch][lo:hi]],
                })
    for (c, sp, month), items in sorted(vis_items.items(), key=lambda kv: (kv[0][1], kv[0][2], kv[0][0])):
        size = VISUAL_SIZE[c]
        parts = [items[k:k + size] for k in range(0, len(items), size)]
        for j, part in enumerate(parts):
            prefix = "VBH" if sp == "holdout" else "VB"
            bid = f"{prefix}-{c}-{month}-{LETTERS[j]}"
            batches.append({
                "batch_id": bid, "kind": "visual", "channel": c, "split": sp, "month": month,
                "n_images": len(part), "images": part,
                "role": "visual-chart-analyst",
                "output": f"{OUT_PREFIX}08_Intermediate/{'Holdout/' if sp == 'holdout' else ''}Chart_Analysis/{bid}.jsonl",
                "report": f"{OUT_PREFIX}08_Intermediate/{'Holdout/' if sp == 'holdout' else ''}Agent_Reports/{bid}.md",
            })

    # ---------- text batches ----------
    for c in ("R", "S"):
        if c == "R":
            units = [{"unit_id": b["block_id"], "message_ids": b["message_ids"], "month": month_of_block[b["block_id"]],
                      "split": split[b["message_ids"][0]]} for b in blocks]
        else:
            conv = OrderedDict()
            for m in by_channel["S"]:
                conv.setdefault(m["conversation_id"], []).append(m["message_id"])
            units = []
            for cid, mids in conv.items():
                first = next(m for m in by_channel["S"] if m["message_id"] == mids[0])
                units.append({"unit_id": cid, "message_ids": mids, "month": first["et_date"][:7], "split": split[mids[0]]})
        groups = OrderedDict()
        for u in units:
            groups.setdefault((u["split"], u["month"]), []).append(u)
        for (sp, month), us in groups.items():
            parts = chunk_by_size(us, lambda u: len(u["message_ids"]), TEXT_MAX[c])
            for j, part in enumerate(parts):
                prefix = "TBH" if sp == "holdout" else "TB"
                bid = f"{prefix}-{c}-{month}-{LETTERS[j]}"
                mids = [mid for u in part for mid in u["message_ids"]]
                first_i = pos[mids[0]][1]
                ctx = [x["message_id"] for x in by_channel[c][max(0, first_i - 8):first_i]]
                img_ids = [i for mid in mids for i in next(m for m in by_channel[c] if m["message_id"] == mid)["image_ids"]]
                batches.append({
                    "batch_id": bid, "kind": "text", "channel": c, "split": sp, "month": month,
                    "role": "journal-analyst" if c == "R" else "trading-room-analyst",
                    "unit_ids": [u["unit_id"] for u in part],
                    "message_ids": mids, "n_messages": len(mids),
                    "context_only_message_ids": [x for x in ctx if split[x] == sp],
                    "image_ids": img_ids,
                    "output_dir": f"{OUT_PREFIX}08_Intermediate/{'Holdout/' if sp == 'holdout' else ''}Monthly_Analysis/{bid}/",
                    "report": f"{OUT_PREFIX}08_Intermediate/{'Holdout/' if sp == 'holdout' else ''}Agent_Reports/{bid}.md",
                })

    # ---------- document batches ----------
    docs = []
    for m in msgs:
        for att in m["attachments"]:
            f = files_by_att[att]
            if f["content_type"].startswith("image/"):
                continue
            docs.append({"attachment_id": att, "path": f["path"], "content_type": f["content_type"],
                         "pages": f.get("pdf_pages"), "message_id": m["message_id"], "author": m["author"],
                         "split": split[m["message_id"]]})
    for sp in ("training", "holdout"):
        ds = [d for d in docs if d["split"] == sp]
        parts = chunk_by_size(ds, lambda d: d["pages"] or 3, 45)
        for j, part in enumerate(parts):
            prefix = "DBH" if sp == "holdout" else "DB"
            bid = f"{prefix}-S-{j + 1:02d}"
            batches.append({
                "batch_id": bid, "kind": "document", "channel": "S", "split": sp, "documents": part,
                "role": "trading-room-analyst",
                "output_dir": f"{OUT_PREFIX}08_Intermediate/{'Holdout/' if sp == 'holdout' else ''}Monthly_Analysis/{bid}/",
                "report": f"{OUT_PREFIX}08_Intermediate/{'Holdout/' if sp == 'holdout' else ''}Agent_Reports/{bid}.md",
            })

    BATCH_DIR.mkdir(parents=True, exist_ok=True)
    current = {b["batch_id"] for b in batches}
    for old in BATCH_DIR.glob("*.json"):
        if old.stem not in current:
            old.unlink()  # stale batch definition from an earlier run
    for b in batches:
        write_json(BATCH_DIR / f"{b['batch_id']}.json", b)

    # ---------- task queue ----------
    tq_path = CONTROL / "TASK_QUEUE.json"
    tq = read_json(tq_path) if tq_path.exists() else {"tasks": []}
    existing = {t["task_id"]: t for t in tq["tasks"]}
    for b in batches:
        tid = b["batch_id"]
        deps = []
        if b["kind"] == "text":
            deps = [x["batch_id"] for x in batches if x["kind"] == "visual" and x["channel"] == b["channel"]
                    and x["month"] == b["month"] and x["split"] == b["split"]]
        t = existing.get(tid, {"task_id": tid, "status": "PENDING", "attempts": 0, "history": []})
        t.update({"kind": b["kind"], "role": b["role"], "split": b["split"], "batch_file": f"00_Control/batches/{tid}.json",
                  "depends_on": deps, "blocked_until": "FRAMEWORK_FREEZE" if b["split"] == "holdout" else None})
        existing[tid] = t
    for tid, t in list(existing.items()):
        if t.get("batch_file") and tid not in current:
            if t["status"] == "PENDING":
                del existing[tid]
            else:
                t["status"] = "BLOCKED"
                t.setdefault("history", []).append({"ts": now_iso(), "status": "BLOCKED", "note": "batch no longer exists"})
    tq["updated_at"] = now_iso()
    tq["tasks"] = sorted(existing.values(), key=lambda t: t["task_id"])
    write_json(tq_path, tq)
    summary = defaultdict(int)
    for b in batches:
        summary[f"{b['kind']}:{b['split']}"] += 1
    log_event("make_batches", **summary)
    print(dict(summary))


if __name__ == "__main__":
    main()
