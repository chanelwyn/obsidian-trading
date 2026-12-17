---
title: Coverage Report
type: control
generated_by: 07_Scripts/validate.py --coverage
generated: 2026-12-17T19:19Z
---
# Coverage Report

## Messages
| Item | Count |
|---|---|
| Messages (all) | 7,234 |
| Training / holdout (sealed) | 5,684 / 1,550 |
| Training messages owned by completed text batches | 5,684 of 5,684 |
| Oliver training text messages cited by evidence | 4,094 of 4,334 (94%) |
| Student training text messages cited by evidence | 151 of 238 (63%) |

Uncited Oliver messages are mostly date headers, emoji, greetings, bare links and logistics (see each batch report).

## Images and documents
| Item | Count |
|---|---|
| Training unique images with a chart record | 1,166 of 1,166 |
| Records marked visually inspected | 1,166 |
| Holdout unique images (sealed) | 284 |
| Document records merged | 17 |

## Batches
| Kind | Split | Status | Batches |
|---|---|---|---|
| document | training | COMPLETED | 5 |
| text | holdout | PENDING | 14 |
| text | training | COMPLETED | 38 |
| visual | holdout | PENDING | 19 |
| visual | training | COMPLETED | 72 |

## Merged records (training)
| Item | Count |
|---|---|
| chart_records | 1,166 |
| evidence | 2,574 |
| evidence_superseded | 5 |
| trades | 655 |
| sessions | 227 |
| qa_pairs | 57 |
| documents | 17 |
| escalations | 73 |

Evidence by classification: {'EXPLICIT': 2091, 'OBSERVED': 122, 'UNVERIFIED': 297, 'INFERRED': 35, 'CONTEXT_DEPENDENT': 28, 'CONTRADICTED': 1}
Evidence by confidence: {'MEDIUM': 1885, 'LOW': 259, 'HIGH': 430}
Evidence by author role: {'oliver': 2310, 'student': 264}

## Escalations
| Routed to | Status | Count |
|---|---|---|
| advanced-chart-reviewer | OPEN | 11 |
| advanced-chart-reviewer | RESOLVED | 11 |
| advanced-chart-reviewer | UNRESOLVED | 8 |
| chronology-analyst | RESOLVED | 1 |
| methodology-researcher | OPEN | 12 |
| methodology-researcher | RESOLVED | 21 |
| methodology-researcher | UNRESOLVED | 9 |

## Corrections
- Chart corrections applied: 89 (old-value mismatches 0).
- Text corrections applied: 40; skipped (free-text analysis notes): 10.
- Evidence ID remaps (document batches reusing chat anchors): 4.
- Trades with more than one account (review channel primary): 18.
