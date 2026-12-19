# Test results

Date: 19 December 2026. Writer, summarizer and judge: Claude Sonnet through `claude -p`. Three sample documents, each about 600 to 660 words and written in a verbose style on purpose:

| Sample | Readers |
|---|---|
| `samples/status.md`: weekly status update to a bank client | Client sponsor (decides), client project team |
| `samples/proposal.md`: SGD 148,000 automation proposal | Operations director (holds budget), CTO |
| `samples/design.md`: caching design doc | Engineering manager (approves), tech lead, security team |

Each sample has a `.facts` file with 7 must-keep facts. "Before" is the skill on `main` (60d8092). "After" is this branch: each type keeps its standard structure (TYPES.md), and only the status update leads with the point.

## Result 1: length and scan checks (`doc_check.py`)

| Doc | Version | Words | Page 1 words | Paragraphs over 70 words | Sentences over 30 words | Vague words |
|---|---|---|---|---|---|---|
| Status | Source | 636 | 131 | 4 | 8 | 12 |
| Status | Before | 327 | 125 | 1 | 0 | 0 |
| Status | After | **251** | 178 | **0** | **0** | 0 |
| Proposal | Source | 608 | 72 | 4 | 2 | 4 |
| Proposal | Before | 688 | 325 | 0 | 0 | 0 |
| Proposal | After | **586** | **145** | 0 | 0 | 0 |
| Design | Source | 660 | 82 | 5 | 5 | 1 |
| Design | Before | 996 | 280 | 1 | 1 | 0 |
| Design | After | **926** | **147** | **0** | **0** | 0 |

- The proposal is now shorter than the source. The old skill made it longer.
- The status update is 251 words, over the 200-word limit for its type.
- The design doc is still longer than the source. Most of the added words are standard design doc sections that the source did not have (goals and non-goals, security).

## Result 2: AI summary test

A fresh model got each document with "What was this doc about?" (open) or "... 3 bullets" (short). A judge marked each of the 7 facts KEPT, BLURRED or DROPPED. Two runs each, so 14 facts per cell. Raw judge lines are in `results/scores.txt`.

| Doc | Source open | Before open | After open | Source short | Before short | After short |
|---|---|---|---|---|---|---|
| Status | 13 | 11 | 11 | 5 of 7 (1 run contradicted the doc) | 9 | **12** |
| Proposal | 11 | 11 | 12 | 8 | 6 | 6 |
| Design | 12 | 12 | 11 | 7 | 9 | 6 |

What this shows:

- **Status update:** every 3-bullet summary kept the at-risk status, the date and the ask. One run on the source said "Phase 2 is on track", the opposite of the document.
- **Proposal:** no change in the summaries. Three bullets cannot hold 7 facts.
- **Design doc:** the 3-bullet summaries kept fewer facts (6 of 14). The judge marked the approval request and the cache-hit latency as blurred. This is the cost of the standard order: the decisions are at the end, and a 3-bullet summary gives them less room.
- With 2 runs per cell, a difference of 1 or 2 facts is noise. Treat this as a smoke test, not a benchmark.

### Earlier version: lead with the ask in every type

An earlier version of this branch put the request in the first paragraph of every type. The owner rejected it for design docs and proposals, because it breaks their standard structure. Its 3-bullet scores were: status 10, proposal 5, design 10. So "ask on top" helped the design doc summary (10 against 6), but it broke the structure that design doc readers expect. The current version keeps the standard structure.

## Not tested

- Human readers.
- review-document end to end. Its new parts (the AI summary pass, the new `doc_check.py` checks) were run by hand on the samples.
- Other agents (Cursor, Codex). The install line in the README is not tested on them.
