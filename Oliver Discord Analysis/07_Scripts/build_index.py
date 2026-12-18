"""Build the rebuildable SQLite retrieval index from the canonical files in 01_Data.

Output: 01_Data/Knowledge_Index.sqlite (git-ignored; rebuild with this script).
Tables: messages, charts, evidence, evidence_messages, evidence_charts, trades, sessions, qa_pairs,
escalations, plus FTS5 tables messages_fts, charts_fts, evidence_fts for full-text search.

Holdout messages and records are excluded unless --include-holdout is passed (only after the
framework freeze recorded in 06_Validation/Holdout_Evaluation.md).

Examples:
  sqlite3 "Oliver Discord Analysis/01_Data/Knowledge_Index.sqlite" \
    "SELECT evidence_id, quote FROM evidence_fts WHERE evidence_fts MATCH 'bouncy ball' LIMIT 10;"
"""
from __future__ import annotations

import argparse
import json
import sqlite3

from common import DATA, VALIDATION, log_event, read_json


def jl(path):
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as fh:
        return [json.loads(x) for x in fh if x.strip()]


def text_of(v) -> str:
    if v is None:
        return ""
    if isinstance(v, str):
        return v
    return json.dumps(v, ensure_ascii=False)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--include-holdout", action="store_true")
    a = ap.parse_args()

    hold = read_json(VALIDATION / "Holdout_Manifest.json")
    hmsg = set(hold["holdout_message_ids"]["R"]) | set(hold["holdout_message_ids"]["S"])
    out = DATA / "Knowledge_Index.sqlite"
    if out.exists():
        out.unlink()
    db = sqlite3.connect(out)
    c = db.cursor()
    c.executescript("""
    CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT);
    CREATE TABLE messages(message_id TEXT PRIMARY KEY, channel TEXT, posted_hkt TEXT, et_date TEXT,
        et_phase TEXT, author TEXT, author_role TEXT, lang TEXT, text TEXT, image_ids TEXT, split TEXT);
    CREATE TABLE charts(img_id TEXT PRIMARY KEY, batch_id TEXT, session_id TEXT, ticker TEXT, platform TEXT,
        category TEXT, chart_date TEXT, timeframe TEXT, shows_outcome TEXT, summary TEXT, json TEXT);
    CREATE TABLE evidence(evidence_id TEXT PRIMARY KEY, type TEXT, batch_id TEXT, session_id TEXT,
        trading_date TEXT, author_role TEXT, classification TEXT, confidence TEXT, temporal_class TEXT,
        topics TEXT, tickers TEXT, setup_labels TEXT, quote TEXT, translation TEXT, summary TEXT, json TEXT);
    CREATE TABLE evidence_messages(evidence_id TEXT, message_id TEXT);
    CREATE TABLE evidence_charts(evidence_id TEXT, img_id TEXT);
    CREATE TABLE trades(trade_id TEXT PRIMARY KEY, trading_date TEXT, ticker TEXT, direction TEXT,
        status TEXT, setup_labels TEXT, outcome TEXT, batch_id TEXT, json TEXT);
    CREATE TABLE sessions(session_id TEXT PRIMARY KEY, trading_date TEXT, json TEXT);
    CREATE TABLE qa_pairs(qa_id TEXT PRIMARY KEY, batch_id TEXT, json TEXT);
    CREATE TABLE escalations(escalation_id TEXT PRIMARY KEY, batch_id TEXT, to_role TEXT, status TEXT,
        question TEXT, json TEXT);
    CREATE VIRTUAL TABLE messages_fts USING fts5(message_id UNINDEXED, text);
    CREATE VIRTUAL TABLE charts_fts USING fts5(img_id UNINDEXED, ticker, summary, body);
    CREATE VIRTUAL TABLE evidence_fts USING fts5(evidence_id UNINDEXED, quote, translation, summary, topics);
    """)
    n = {}
    rows = []
    for m in jl(DATA / "Messages.jsonl"):
        split = "holdout" if m["message_id"] in hmsg else "training"
        if split == "holdout" and not a.include_holdout:
            continue
        rows.append((m["message_id"], m["channel"], m["posted_hkt"], m.get("et_date"), m.get("et_phase"),
                     m.get("author"), m.get("author_role"), m.get("lang"), m.get("text") or "",
                     " ".join(m.get("image_ids") or []), split))
    c.executemany("INSERT INTO messages VALUES (?,?,?,?,?,?,?,?,?,?,?)", rows)
    c.executemany("INSERT INTO messages_fts VALUES (?,?)", [(r[0], r[8]) for r in rows])
    n["messages"] = len(rows)

    suffixes = [""] + (["_Holdout"] if a.include_holdout else [])
    for sfx in suffixes:
        charts = jl(DATA / f"Chart_Records{sfx}.jsonl")
        for r in charts:
            interp = r.get("interpretation") or {}
            summ = interp.get("summary") if isinstance(interp, dict) else None
            tick = r.get("ticker")
            tick = tick.get("value") if isinstance(tick, dict) else tick
            cd = r.get("chart_date")
            cd = cd.get("value") if isinstance(cd, dict) else cd
            c.execute("INSERT OR REPLACE INTO charts VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                      (r["img_id"], r.get("batch_id"), r.get("session_id"), tick, r.get("platform"),
                       r.get("category"), cd, text_of(r.get("timeframe")), text_of(r.get("shows_outcome")),
                       text_of(summ), json.dumps(r, ensure_ascii=False)))
            c.execute("INSERT INTO charts_fts VALUES (?,?,?,?)",
                      (r["img_id"], text_of(tick), text_of(summ),
                       text_of(r.get("visible")) + " " + text_of(interp)))
        n[f"charts{sfx}"] = len(charts)

        ev = jl(DATA / f"Evidence{sfx}.jsonl")
        for e in ev:
            c.execute("INSERT OR REPLACE INTO evidence VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                      (e["evidence_id"], e.get("type"), e.get("batch_id"), e.get("session_id"),
                       e.get("trading_date"), e.get("author_role"), e.get("classification"),
                       e.get("confidence"), e.get("temporal_class"), " ".join(e.get("topics") or []),
                       " ".join(e.get("tickers") or []), " | ".join(e.get("setup_labels_raw") or []),
                       e.get("quote") or "", e.get("translation") or "", e.get("summary") or "",
                       json.dumps(e, ensure_ascii=False)))
            c.executemany("INSERT INTO evidence_messages VALUES (?,?)",
                          [(e["evidence_id"], mid) for mid in e.get("message_ids") or []])
            c.executemany("INSERT INTO evidence_charts VALUES (?,?)",
                          [(e["evidence_id"], i) for i in e.get("chart_ids") or []])
            c.execute("INSERT INTO evidence_fts VALUES (?,?,?,?,?)",
                      (e["evidence_id"], e.get("quote") or "", e.get("translation") or "",
                       e.get("summary") or "", " ".join(e.get("topics") or [])))
        n[f"evidence{sfx}"] = len(ev)

        tr = jl(DATA / f"Trades{sfx}.jsonl")
        for t in tr:
            c.execute("INSERT OR REPLACE INTO trades VALUES (?,?,?,?,?,?,?,?,?)",
                      (t["trade_id"], t.get("trading_date"), t.get("ticker"), t.get("direction"),
                       t.get("status"), " | ".join(t.get("setup_labels_raw") or []),
                       text_of((t.get("outcome") or {}).get("result") if isinstance(t.get("outcome"), dict) else t.get("outcome")),
                       t.get("batch_id"), json.dumps(t, ensure_ascii=False)))
        n[f"trades{sfx}"] = len(tr)
        se = jl(DATA / f"Sessions{sfx}.jsonl")
        c.executemany("INSERT OR REPLACE INTO sessions VALUES (?,?,?)",
                      [(s["session_id"], s.get("trading_date"), json.dumps(s, ensure_ascii=False)) for s in se])
        qa = jl(DATA / f"QA_Pairs{sfx}.jsonl")
        c.executemany("INSERT OR REPLACE INTO qa_pairs VALUES (?,?,?)",
                      [(q.get("qa_id"), q.get("batch_id"), json.dumps(q, ensure_ascii=False)) for q in qa])
        es = jl(DATA / f"Escalations{sfx}.jsonl")
        c.executemany("INSERT OR REPLACE INTO escalations VALUES (?,?,?,?,?,?)",
                      [(x.get("escalation_id"), x.get("batch_id"), x.get("to_role"), x.get("status"),
                        x.get("question"), json.dumps(x, ensure_ascii=False)) for x in es])
        n[f"sessions{sfx}"], n[f"qa{sfx}"], n[f"escalations{sfx}"] = len(se), len(qa), len(es)

    c.executemany("INSERT INTO meta VALUES (?,?)", [("includes_holdout", str(a.include_holdout)),
                                                    ("counts", json.dumps(n))])
    c.executescript("""
    CREATE INDEX ix_ev_session ON evidence(session_id); CREATE INDEX ix_ev_date ON evidence(trading_date);
    CREATE INDEX ix_em_msg ON evidence_messages(message_id); CREATE INDEX ix_ec_img ON evidence_charts(img_id);
    CREATE INDEX ix_tr_ticker ON trades(ticker); CREATE INDEX ix_ch_session ON charts(session_id);
    """)
    db.commit()
    db.close()
    log_event("build_index", include_holdout=a.include_holdout, counts=n)
    print(json.dumps(n))


if __name__ == "__main__":
    main()
