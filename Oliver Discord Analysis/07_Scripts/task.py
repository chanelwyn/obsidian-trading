"""Coordinator helper: update TASK_QUEUE.json statuses and regenerate AGENT_ASSIGNMENTS.md.

  python task.py start VB-R-2025-01-a VB-R-2025-01-b --agent visual-chart-analyst --model sonnet --effort high --via custom
  python task.py set VB-R-2025-01-a COMPLETED --note "20 images"
  python task.py add SYN-METHOD-01 --kind synthesis --role methodology-researcher --deps TB-R-2025-01-a,TB-R-2025-01-b
  python task.py summary
Statuses: PENDING, IN_PROGRESS, COMPLETED, VERIFIED, FAILED, BLOCKED.
"""
from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CONTROL, log_event, now_iso, read_json, write_json  # noqa: E402

STATUSES = {"PENDING", "IN_PROGRESS", "COMPLETED", "VERIFIED", "FAILED", "BLOCKED"}
TQ = CONTROL / "TASK_QUEUE.json"


def save(tq):
    tq["updated_at"] = now_iso()
    write_json(TQ, tq)
    render(tq)


def render(tq):
    rows = [t for t in tq["tasks"] if t.get("runs")]
    lines = [
        "---", "title: Agent Assignments", "type: control", "generated_by: 07_Scripts/task.py", "---",
        "# Agent Assignments", "",
        "Generated from `TASK_QUEUE.json`. One row per agent run. `via` = how the agent was launched "
        "(`custom` = project agent type from `.claude/agents/`; `general-purpose+def` = general-purpose agent "
        "with model/effort override that was told to follow the role file).", "",
        "| Task | Role | Model | Effort | Via | Started | Finished | Status | Note |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for t in rows:
        for r in t["runs"]:
            lines.append(f"| {t['task_id']} | {r.get('agent','')} | {r.get('model','')} | {r.get('effort','')} | "
                         f"{r.get('via','')} | {r.get('started','')[:16]} | {r.get('finished','')[:16]} | "
                         f"{r.get('status','')} | {(r.get('note') or '').replace('|','/')[:120]} |")
    c = Counter(t["status"] for t in tq["tasks"])
    lines += ["", "## Status counts", ""] + [f"- {k}: {v}" for k, v in sorted(c.items())]
    (CONTROL / "AGENT_ASSIGNMENTS.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("start")
    s.add_argument("ids", nargs="+")
    s.add_argument("--agent", required=True)
    s.add_argument("--model", required=True)
    s.add_argument("--effort", default="")
    s.add_argument("--via", default="custom")
    u = sub.add_parser("set")
    u.add_argument("ids", nargs="+")
    u.add_argument("status")
    u.add_argument("--note", default="")
    a = sub.add_parser("add")
    a.add_argument("id")
    a.add_argument("--kind", required=True)
    a.add_argument("--role", required=True)
    a.add_argument("--deps", default="")
    a.add_argument("--desc", default="")
    sub.add_parser("summary")
    args = ap.parse_args()
    tq = read_json(TQ)
    by = {t["task_id"]: t for t in tq["tasks"]}

    if args.cmd == "start":
        for i in args.ids:
            t = by[i]
            t["status"] = "IN_PROGRESS"
            t["attempts"] = t.get("attempts", 0) + 1
            t.setdefault("runs", []).append({"agent": args.agent, "model": args.model, "effort": args.effort,
                                             "via": args.via, "started": now_iso(), "status": "IN_PROGRESS"})
        save(tq)
        log_event("task_start", ids=args.ids, agent=args.agent, model=args.model, effort=args.effort, via=args.via)
    elif args.cmd == "set":
        if args.status not in STATUSES:
            sys.exit(f"bad status {args.status}")
        for i in args.ids:
            t = by[i]
            t["status"] = args.status
            t.setdefault("history", []).append({"ts": now_iso(), "status": args.status, "note": args.note})
            if t.get("runs") and t["runs"][-1].get("status") == "IN_PROGRESS":
                t["runs"][-1].update({"finished": now_iso(), "status": args.status, "note": args.note})
        save(tq)
        log_event("task_set", ids=args.ids, status=args.status, note=args.note)
    elif args.cmd == "add":
        if args.id not in by:
            tq["tasks"].append({"task_id": args.id, "kind": args.kind, "role": args.role, "status": "PENDING",
                                "depends_on": [d for d in args.deps.split(",") if d], "description": args.desc,
                                "attempts": 0, "history": []})
            tq["tasks"].sort(key=lambda t: t["task_id"])
            save(tq)
    else:
        c = Counter((t["kind"], t.get("split", "-"), t["status"]) for t in tq["tasks"])
        for k, v in sorted(c.items()):
            print(k, v)


if __name__ == "__main__":
    main()
