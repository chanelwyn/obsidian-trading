# P5-GLOSS notes (working)

Method: term list from taxonomy aliases/modifiers, Strategy_Evolution section 4, month-narrative terminology sections (leads only) and CJK scans of Oliver quote fields (scripts in /tmp/oliver/P5-GLOSS/: cjk.py, cand.py, terms.py, terms2.py, ctx.py). Counts = Oliver-role evidence records whose quote contains the term (trading date, else posting date).

Findings
- 709 of 2,574 evidence records carry CJK in the quote field (all authors); Cantonese grammar particles dominate; trading terms: 打 61, 做 61, 睇 48, 賺 33, 輸 29, 走 20, 炒 18, 食 17, 追 14, on9 15, 琴日 26 (Oliver-role records).
- Terminology conflicts for CON-320..: backside (CON-086 in Strategy_Evolution is the evolution view); capi direction; 食 senses; 琴日 reference day (EV-R-20250717-016-a/-017-a vs EV-R-20250305-002-a/-003-a); tier/A grade; bouncy ball direction; bounce short provenance.
- Not found in Oliver quotes (so not defined): hidden bid, flush, parabolic (as Oliver noun), blow off, absorption, iceberg, plan A/B/C (only student), PM H, BB, ORB.
- Months tagged in narratives but unsupported by Oliver-role quote: LU, ladder tags (student only).

## Status (final)
- Output: 02_Methodology/Trading_Glossary.md, 151 entries (setups 35; price action 13; tape/volume 12; execution 10; risk 9; review/psychology 10; platforms 10; Cantonese/Chinese 42; abbreviations 10); CON-320..326; 222 distinct EV IDs in examples/CONs.
- Built by /tmp/oliver/P5-GLOSS/build.py from d1-d3.py (entries), head.md, cons.md, tail.md; builder checks every example quote is an exact substring of the cited Oliver evidence record.
- check_methodology.py and check_links.py pass (0 errors).
- Unsupported-by-Oliver-quote (omitted): hidden bid, flush (noun), blow-off, absorption, iceberg, plan A/B/C, PM H, BB, ORB.
- UNCLEAR kept: DRC, Hammerstone, TD, 食中, 夾, 格 tick size, tough money, max stop = A.
