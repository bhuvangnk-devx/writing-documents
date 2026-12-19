# Test results

Date: 19 December 2026. Writer, summarizer and judge: Claude Sonnet through `claude -p`. Four sample documents, written in a verbose style on purpose:

| Sample | Source words | Readers |
|---|---|---|
| `samples/status.md`: weekly status update to a bank client | 636 | Client sponsor (decides), client project team |
| `samples/proposal.md`: SGD 148,000 automation proposal | 608 | Operations director (holds budget), CTO |
| `samples/design.md`: caching design doc | 660 | Engineering manager (approves), tech lead, security team |
| `samples/sysdesign.md`: workshop notes for a merchant onboarding platform, written up as the system design for an architecture review board | 2,173 | Architecture Review Board (approves), security team, delivery tech lead |

Each sample has a `.facts` file with 7 must-keep facts. All word counts in this file come from `doc_check.py`, the counter the skill uses to check its length limits. It counts body words, without the table pipes and Markdown marks.

Versions compared:

- **Source**: the sample, no skill.
- **Before**: the skill at 5fb4294 (templates in one file, all sections listed, standard structures in TYPES.md).
- **Final**: this branch (templates split by phase, core headings, one placement table, `doc_check.py` fixes).

Each rewrite ran in two turns, like a real user. Turn 1 asked for the document. In all 8 runs the agent showed an outline, asked "Is this good enough for you?" and stopped. Turn 2 answered "Yes, that is good. Write it." The outputs and both turns are in `results/old/` and `results/new/`.

## Result 1: length and scan checks

| Doc | Version | Words | Page 1 words | Paragraphs over 70 words | Vague words |
|---|---|---|---|---|---|
| Status | Source | 636 | 131 | 4 | 12 |
| Status | Before | 263 | 173 | 0 | 0 |
| Status | Final | **245** | **105** | 0 | 0 |
| Proposal | Source | 608 | 72 | 4 | 4 |
| Proposal | Before | 685 | 203 | 0 | 0 |
| Proposal | Final | 690 | **140** | 0 | 0 |
| Design | Source | 660 | 82 | 5 | 1 |
| Design | Before | 793 | 146 | 0 | 0 |
| Design | Final | 824 | 160 | 0 | 0 |
| System design | Source | 2,173 | 371 | 6 | 1 |
| System design | Before | 3,328 | 443 | 0 | 0 |
| System design | Final | 3,725 | **314** | 0 | 0 |

- Page 1 got shorter for the status update, the proposal and the system design.
- The status update is still over its 200-word limit (245).
- The proposal, the design doc and the system design are longer than their sources. The added words are standard sections and tables the sources did not have (scope, assumptions, risks, quality goals, external interfaces).
- **The system design got longer, not shorter (3,328 to 3,725 words).** It is under the 5,000-word limit. The agent added 9 non-core headings because the source had facts for each. Two of them repeat facts: 2.5 "Quality goals" and 3.2 "Non-functional requirements" both list availability, RPO and RTO.

## Result 2: sections kept from the template (final version)

| Doc | Template headings | Core | Core kept | Non-core added |
|---|---|---|---|---|
| Status | 7 | 5 | 5 (overall status in the title and first lines, then 4 sections) | 0 |
| Proposal | 11 | 6 | 6 | 3 (plan and timeline, assumptions and dependencies, risks) |
| Design doc | 7 | 5 | 5 | 2 (security, risks and trade-offs) |
| System design (HLD) | 17 + 4 appendices | 6 | 6 | 9 (requirements summary, context and scope, solution strategy, data, integration, infrastructure, cross-cutting concerns, implementation, glossary) and 1 appendix |

The system design left out 2 of 17 headings: "Alternatives considered" (merged into "Solution strategy") and "References".

## Result 3: AI summary test

A fresh model got each document with "What was this doc about?" (open) or "... 3 bullets" (short). A judge marked each of the 7 facts KEPT, BLURRED or DROPPED. Two runs each, so 14 facts per cell. Raw judge lines are in `results/scores.txt`.

| Doc | Source open | Before open | Final open | Source short | Before short | Final short |
|---|---|---|---|---|---|---|
| Status | 12 | 14 | 14 | 10 | 10 | 10 |
| Proposal | 12 | 12 | 12 | 8 | 6 | 6 |
| Design | 11 | 10 | 12 | 9 | 8 | 7 |
| System design | 5 | 6 | **8** | 1 | 2 | **4** |

What this shows:

- **Status update:** open summaries kept all 7 facts in both runs.
- **Proposal:** no change between before and final. Three bullets cannot hold 7 facts.
- **Design doc:** within noise.
- **System design:** a 4,000-word document loses most facts in a summary, whatever the skill does. The final version kept more (8 of 14 open, 4 of 14 short) than the source (5 and 1). The page 1 table with the key numbers and the 3 numbered asks helped. This is still the weakest result.
- With 2 runs per cell, a difference of 1 or 2 facts is noise. Treat this as a smoke test, not a benchmark.

### Earlier runs

- An earlier run (skill on main, 60d8092, one turn, no outline step) gave words source/before/after of status 636/327/251, proposal 608/688/586, design 660/996/926.
- An earlier version of this branch put the request in the first paragraph of every type. The owner rejected it, because it breaks the standard structure of design docs and proposals. Its 3-bullet scores were status 10, proposal 5, design 10.

## Result 4: rerun after the round 2 fixes

One run each of the design doc and the system design, with the fixes for request placement, the word budget, "state each fact once" and "do not fill gaps". Files: `results/round2/`. Word counts from `doc_check.py`.

| Check | Design doc | System design |
|---|---|---|
| Where the asks are | Section 7 of 7, "Open questions and decisions needed" (before: section 2) | One "Decision needed" line in the executive summary, as the HLD template asks; the full list is in section 15 of 16 |
| Word budget in the outline | About 900 | About 3,500 |
| Words in the draft | 808 (source 660) | 3,597 (source 2,173) |
| Within budget | Yes | No: 97 words over (3%). The agent reported 3,500 and did not flag it |
| Values marked "proposed" | 0 | 1 (before: 16) |
| RPO and RTO stated in full | Not in this doc | 3 times: page 1 table, section 2.5, section 11.4 (before: 4) |
| `doc_check.py` | No issues; 2 terms to define (p95, SHA) | No issues; 13 terms to define (KYC, OTP, BRD, FRD, SMS, POJK, MFA, PDP, UU, UAT, CI, CD, QR) |

Problems left:

- Both drafts are still longer than their sources. The design doc outline said "shorter than the source" but set a budget of 900 words for a 660-word source.
- The system design agent said the source had "about 3,000 words". It had 2,173. The agent should take the source count from `doc_check.py`.

## Result 5: Codex (codex-cli 0.177.4)

1. Install: `npx skills add <this repo> --agent codex -y` in an empty project. It copied both skills, with `references/templates/` and `scripts/`, to `.agents/skills/`.
2. Turn 1: "Rewrite status.md as a client status update email for Pak Hendra, the client sponsor at Northwind Bank. He is busy and decides." The prompt did not name the skill.
   - Codex found write-document by itself and read SKILL.md.
   - It read only the status report template in `templates/governance.md`.
   - It showed a 5-line outline, led with the request, and asked "Is this good enough for you?".
3. Turn 2: "Yes, that is good. Write it."
   - Codex wrote a 142-word email (source 636 words) and ran `doc_check.py` and `summary_test.py`.
   - The email is in `results/codex/status.md`. Its first line asks Pak Hendra to escalate the service account request by 23 December.

Problem seen: the outline Codex showed used em dashes. The email itself has none.

## Not tested

- Human readers.
- review-document end to end. Its new parts (the AI summary pass, the `doc_check.py` checks) were run by hand on the samples.
- Cursor: not installed on the test machine, so not tested.
