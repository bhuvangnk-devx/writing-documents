# Test results

Date: 19 December 2026. Writer, summarizer and judge: Claude Sonnet through `claude -p`. Three sample documents, each about 600 to 660 words and written in a verbose style on purpose:

| Sample | Readers |
|---|---|
| `samples/status.md`: weekly status update to a bank client | Client sponsor (decides), client project team |
| `samples/proposal.md`: SGD 148,000 automation proposal | Operations director (holds budget), CTO |
| `samples/design.md`: caching design doc | Engineering manager (approves), tech lead, security team |

Each sample has a `.facts` file with 7 must-keep facts. "Before" is the skill on `main` (60d8092). "After" is this branch.

## Result 1: length and scan checks (`doc_check.py`)

| Doc | Version | Words | Page 1 words | Paragraphs over 70 words | Sentences over 30 words | Vague words |
|---|---|---|---|---|---|---|
| Status | Source | 636 | 131 | 4 | 8 | 12 |
| Status | Before | 327 | 125 | 1 | 0 | 0 |
| Status | After | **204** | 139 | **0** | 1 | 0 |
| Proposal | Source | 608 | 72 | 4 | 2 | 4 |
| Proposal | Before | 688 | 325 | 0 | 0 | 0 |
| Proposal | After | **637** | **145** | 0 | 0 | 0 |
| Design | Source | 660 | 82 | 5 | 5 | 1 |
| Design | Before | 996 | 280 | 1 | 1 | 0 |
| Design | After | **886** | **215** | **0** | 1 | 0 |

The old skill made the proposal and the design doc longer than the source. The new skill cut the status update to the 200-word limit. It still added words to the design doc, mostly a labelled technical section for the tech lead and the security team.

## Result 2: AI summary test

A fresh model got each document with "What was this doc about?" (open) or "... 3 bullets" (short). A judge marked each of the 7 facts KEPT, BLURRED or DROPPED. Two runs each, so 14 facts per cell. Raw judge lines are in `results/scores.txt`.

| Doc | Source open | Before open | After open | Source short | Before short | After short |
|---|---|---|---|---|---|---|
| Status | 13 | 11 | **14** | 5 of 7 (1 run contradicted the doc) | 9 | **10** |
| Proposal | 11 | 11 | 10 | 8 | 6 | 5 |
| Design | 12 | 12 | 12 | 7 | 9 | **10** |

What this shows:

- **Status update:** the clearest gain. Every run on the new version kept the at-risk status, the date and the ask. One run on the source said "Phase 2 is on track", the opposite of the document.
- **Design doc:** the 3-bullet summaries kept more facts (7, then 9, then 10).
- **Proposal:** no gain. In 3 bullets, the summarizer kept the price, the date and the ask, but dropped the SGD 38,000 problem cost and the 96.5% accuracy. Three bullets cannot hold 7 facts. A document cannot fully fix this; it can only make sure the ask and the price survive.
- With 2 runs per cell, a difference of 1 or 2 facts is noise. Treat this as a smoke test, not a benchmark.

The source texts often score well on the open question, because the model has room to list everything. The shorter versions win where it matters: the short summary and the first screen a person reads.

## Not tested

- Human readers.
- review-document end to end. Its new parts (the AI summary pass, the new `doc_check.py` checks) were run by hand on the samples.
- Other agents (Cursor, Codex). The install line in the README is not tested on them.
