---
batch_id: DB-S-01
role: trading-room-analyst
model: sonnet
status: COMPLETED
counts:
  documents: 6
  pages_viewed: 37
  documents_inspected: 5
  documents_inaccessible: 1
  evidence: 71
  trades: 26
  qa_pairs: 5
  escalations: 3
---

# DB-S-01 batch report

Documents: Oliver 'Share' slide deck (7 pp), Oliver Trade-Ideas layout (LTI), Oliver voice message (inaccessible), STU-001 RGTI playbook (10 pp), STU-001 MRNA playbook (15 pp), STU-006 QBTS playbook (5 pp). Context images IMG-be9e3d361edd and IMG-e85d356fb2b7 were also viewed (not in this batch's image set). No holdout material used; rulebook, monthly summaries and KB not opened.

## Findings
- Oliver's deck is a text-only index of 19 dated examples (15 his, 4 Lance 2019) for 'Capitulation' and 'Bouncy ball'; 9 carry 'A+'; direction is stated only for two TIGR shorts. It was posted in response to requests for the 'case study slide'.
- The LTI file decodes to 25 windows: 13 top-lists, 4 alerts, 2 single-stock windows, 3 HOLO charts (Daily, 2-minute, 60-minute, dated 12/30/2024). Scanner names and thresholds are quoted exactly in evidence (e.g. Capitulation Downside MaxU5DP=-10, MinVol5D=2000000; Bouncy Ball MaxFCP=-8 and MinFCP=4/MinFOP=3 variants; Second Day Play with inverted min/max pairs).
- Oliver told STU-014 his traded quantum names that day were not scanner output: non-earnings-season speculative names he had followed for a month; his posted alert lists show QBTS and RGTI levels and 'today alert prior bar low'.
- Voice message cannot be transcribed; only Oliver's typed follow-ups on float/price ratio (golden about 10; 20-100 better than below 3; still plays 75 and 3) are used.
- No Oliver comment on any student playbook exists in the room; he says he replies in detail only at the monthly live and offers a general playbook review there. The three student documents are student interpretation only (UNVERIFIED), not Oliver feedback.
- RGTI playbook (8-Jan): trade 1 short 9.14 stopped 9.276 without setup or tape (about -0.136/share); trade 2 short 9.11 on tape alignment covered 8.66 (about +0.45/share).
- MRNA playbook (13-Jan): plan short below 33.3; filled 33.26, exit 32.79 on 100 shares (order list on page 1); wide spread; student grades D.
- QBTS playbook (15-Jan): thesis bounce short but first two trades were longs at the 6.05 breakout; later short 6.11 to 5.89; text ambiguous about the 6.08 exit.
- The three student documents share one 3-question daily template and one 7-step graded review (ESC-DB-S-01-01).

## Problems and deviations
- Voice message ATT-da12e19ae371f56d is inaccessible; SES trade date 2025-01-03 is inferred (LOW).
- Oliver slide entries marked `taken` rest on the 'example: Me' heading only (MEDIUM); Lance entries `unclear`.
- LTI parameter meanings (FCP, FOP, GUP, U5DP, PUp, RD, PV, U0 etc.) are interpretation of standard codes; flagged in evidence.
- Evidence quotes for documents and multi-message items join lines with ' | ' or ' / '; document quotes are not verifiable against message text by validate.py.
- S-20250115-001 is an empty Oliver message; not used. Later Oliver comments (S-20250212) concern a different STU-001 document and are not attributed here.
- Extra non-schema keys in documents.jsonl (posting_message_id, posted_hkt, evidence_ids) and `classification_notes`/`source_document`/`page` in evidence.
