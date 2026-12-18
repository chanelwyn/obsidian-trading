# P5-MASTER running notes

## Status: COMPLETED (2026-12-17)
- Output: 02_Methodology/Master_Rulebook.md, 60 master rules (KR-0001..0006 chain; S0 KR-0010..0012; S1 KR-0015..0020; S2 KR-0021..0031; S3 KR-0035..0038; S4 KR-0040..0042; S5 KR-0045..0049; S6 KR-0055..0063; S7 KR-0070..0077; S8 KR-0085..0089), setup map (22), stable-versus-changed table, 15 open questions, CON-330 and CON-331, cross-reference map, limitations.
- Checks: check_methodology.py --kr 1-99 --con 330-339 -> no ERROR/warn; check_links.py -> 223 links, 0 broken.
- Evidence: 238 distinct EV IDs in Evidence lines (245 in the whole text). All exist. 236 of 238 quotes matched the original messages through show.py; the 2 mismatches are formatting only (EV-S-20241231-004-a joins three messages with " | "; EV-S-20241231-001-b is a scanner URL). Quoted phrases in the document were re-checked against Evidence.jsonl quote fields; leftovers are labels ("max stop: A/B/C", "if X, then Y", "revenge trading").
- Image viewed: IMG-79dcf1a0a44b (2025-05-21 pre-session watchlist: RISK "max stop: A", VFC B, WOLF "A!! bankruptcy", NFE B, CIFR C).
- Helper scripts: /tmp/oliver/P5-MASTER/ (spec.json, sel.txt, timing.py, fill.py, verify.py, qcheck.py, qline.py, fix.py).

## Findings for the coordinator
- CON-330: rule 1 ("Find Easy and In play stock") vs grade-C scalps in "not very inplay" names -> KR-0021 marked preference (Stock_Selection types KR-0200 mandatory).
- CON-331: DH KR-0909 / DR KR-1001 five gates vs disqualifiers that also remove trades (news KR-0710, late KR-0712, chop KR-0705); reconciled as absence-gates vs presence-disqualifiers.
- Setup_Encyclopedia "at a glance" gives first dates before the training window (2019-10-01 SET-CAPITULATION, 2019-11-06 SET-DAILY-OVEREXTENDED-TURN, 2024-05-13 SET-CAPITULATION-SHORT) and "up to 2025-11-30"; check the date source.
- Topic-document phrases quoted as Oliver's but not found in any Evidence.jsonl quote field: "but if break, then long" (Trade_Management summary, KR-0506), "still cannot do" (Strategy_Evolution CON-080). Removed from the rulebook; worth a check against messages.
- New open question without a CON: regime direction veto (KR-0703) vs one-sided daily "Short every possible setup" (KR-0112); testable on the holdout.
- HIGH ratings on behavioural support with retrospective-only cited EVs: KR-0015, KR-0016, KR-0085 (reasons given in the blocks).
