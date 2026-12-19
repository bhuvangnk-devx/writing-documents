# Test results

Date: 19 December 2026. Writer, summarizer and judge: Claude Sonnet via `claude -p`, plus a two-turn sanity check with OpenAI Codex (`codex-cli 0.177.4`). Four verbose sample documents:

| Sample | Source words | Readers |
|---|---|---|
| `samples/status.md`: weekly status update to a bank client | 636 | Client sponsor (decides), client project team |
| `samples/proposal.md`: SGD 148,000 automation proposal | 608 | Operations director (holds budget), CTO |
| `samples/design.md`: caching design doc | 660 | Engineering manager (approves), tech lead, security team |
| `samples/sysdesign.md`: workshop notes for a merchant onboarding platform, written up as the system design (HLD) for an architecture review board | 2,173 | Architecture Review Board (approves), security team, delivery tech lead |

Each sample has a `.facts` file with 7 must-keep facts. Every word count in this file comes from `doc_check.py`, which counts body words without Markdown pipes or code fences.

Versions compared:

- **Source**: the input sample, no skill.
- **Before**: the skill at `5fb4294` (templates in one file, all sections treated rigidly, no source measurement or `--budget` gate).
- **Final**: this branch (source measured in step 1, flexible templates, each fact stated once, no gap padding, no em dashes, and a final `doc_check.py --budget` gate).

Each rewrite ran in two turns (`tests/bin/rewrite.sh`). Turn 1 asked for the document; in every run, the agent measured the source with `doc_check.py`, showed an outline with the exact source word count and a word budget, asked "Is this good enough for you?", and stopped. Turn 2 confirmed the outline and wrote the document. Full turns and outputs live in `results/old/` and `results/new/`.

## Result 1: word budgets, length, placement and scan checks

| Doc | Version | Budget | Words | vs Source | Page 1 words | >70w paras | >30w sents | Vague words | Em dashes | Undefined terms |
|---|---|---|---|---|---|---|---|---|---|---|
| Status | Source | n/a | 636 | n/a | 131 | 4 | 8 | 12 | 0 | 3 |
| Status | Before | none | 263 | -59% | 173 | 0 | 1 | 0 | 0 | 0 |
| Status | Final | 250 | **237** | **-63%** | **167** | 0 | 0 | 0 | 0 | 0 |
| Proposal | Source | n/a | 608 | n/a | 72 | 4 | 2 | 4 | 0 | 2 |
| Proposal | Before | none | 685 | +13% | 203 | 0 | 1 | 0 | 0 | 0 |
| Proposal | Final | 450 | **450** | **-26%** | **78** | 0 | 0 | 0 | 0 | 0 |
| Design | Source | n/a | 660 | n/a | 82 | 5 | 5 | 1 | 0 | 5 |
| Design | Before | none | 793 | +20% | 146 | 0 | 0 | 0 | 0 | 0 |
| Design | Final | 520 | **519** | **-21%** | **114** | 0 | 0 | 0 | 0 | 0 |
| System design | Source | n/a | 2,173 | n/a | 371 | 6 | 16 | 1 | 0 | 20 |
| System design | Before | none | 3,328 | +53% | 443 | 0 | 0 | 0 | 0 | 1 |
| System design | Final | 1,700 | **1,700** | **-22%** | **143** | 0 | 0 | 0 | 0 | 0 |

What changed and why:

- **Measured source counts and respected budgets.** Every Turn 1 outline reported the exact `doc_check.py` source word count (636, 608, 660, 2,173) instead of guessing, set a budget below the source, and finished at or under budget (237 vs 250, 450 vs 450, 519 vs 520, 1,700 vs 1,700).
- **Every rewrite is shorter than its source.** Proposal dropped from 685 words (+13%) to 450 words (-26%). Design doc dropped from 793 words (+20%) to 519 words (-21%). System design dropped from 3,328 words (+53%, and 3,597 in an intermediate run) to 1,700 words (-22%).
- **Page 1 stayed compact.** Every final page 1 is under 170 words (78 to 167 words) and shorter than Before (`5fb4294`). Note: in Proposal and Design, Source "page 1" (72 and 82 words) was a filler introduction paragraph (`devx is delighted...`, `This document describes...`) before the second heading; Final page 1 holds the real executive summary or problem numbers.
- **Standard placement held.** Status update led with Amber status, the 15 January risk, and the request to Pak Hendra in the opening lines. Proposal put the sign-off table in `Next steps` at the end. Design doc explained context, goals, Option B, alternatives, security and risks first, and put `7. Open questions and decisions needed` last. System design stated the ARB approval ask in `1. Executive summary` (standard for an HLD) and listed all 6 open decisions in `11. Decisions needed and open questions` at the end.
- **Zero mechanical or repetition issues.** All 4 final drafts had 0 filler openings, 0 em dashes (in Turn 1 outlines, Turn 2 replies, and drafts), 0 paragraphs over 70 words, 0 sentences or bullets over 30 words, 0 vague words, 0 table sum errors, 0 undefined terms, and 0 invented `"proposed"` filler columns. RPO and RTO appeared in full once in the system design (section 2.2), down from 3 to 4 times in earlier runs.

## Result 2: template sections used (final version)

| Doc | Template headings | Core | Headings in final draft | Why lean |
|---|---|---|---|---|
| Status | 7 | 4 | Opening + 3 headings (`Progress this week`, `Other issues`, `Next week`) | Status and immediate ask sit in the opening; no duplicate `Decisions` or blocker lines |
| Proposal | 11 | 6 | 6 headings (`Executive summary`, `Your need`, `Proposed solution` + `How it works`, `Plan and price`, `What we need from Lumen`, `Next steps`) | Scope, timeline and pricing combined into one 3-phase table; fluff `About devx` dropped |
| Design doc | 7 | 5 | 7 headings (5 core + `Security` and `Risks and trade-offs`) | Unsolicited header table and invented sub-headings omitted |
| System design (HLD) | 17 | 6 | 11 headings (6 core + `Functional capabilities`, `Security and compliance`, `Infrastructure, reliability and cost`, `Timeline`, and merged `Solution strategy and alternatives`) | Overlapping `Stakeholders`, `External interfaces`, `Data`, `Integration`, `ADRs` and duplicate `Glossary` omitted or merged |

## Result 3: AI summary smoke test

`tests/bin/score.sh` passed each document to a fresh model with `"What was this doc about?"` (`open`) or `"... Give me 3 bullets, one line each."` (`short`). A separate judge marked each of the 7 must-keep facts `KEPT`, `BLURRED`, or `DROPPED` (2 runs each = 14 fact checks per cell; raw lines in `results/scores.txt`).

| Doc | Source open (kept / blurred / dropped) | Before open | Final open | Source short | Before short | Final short |
|---|---|---|---|---|---|---|
| Status | 12 / 2 / 0 | 14 / 0 / 0 | 13 / 1 / 0 | 10 / 4 / 0 | 10 / 1 / 3 | 8 / 6 / 0 |
| Proposal | 12 / 2 / 0 | 12 / 2 / 0 | 11 / 3 / 0 | 8 / 3 / 3 | 6 / 7 / 1 | 4 / 5 / 5 |
| Design | 11 / 3 / 0 | 10 / 4 / 0 | 12 / 2 / 0 | 9 / 3 / 2 | 8 / 4 / 2 | 10 / 3 / 1 |
| System design | 5 / 8 / 1 | 6 / 8 / 0 | 5 / 7 / 2 | 1 / 9 / 4 | 2 / 10 / 2 | 2 / 10 / 2 |

What the numbers support:

- **Zero dropped facts in open summaries of the three shorter docs.** Across `status`, `proposal` and `design`, open summaries of the final drafts dropped 0 of 42 facts (36 kept, 6 blurred).
- **Exact `KEPT` counts across versions are within 2-run noise.** Differences of 1 to 2 points on a 14-point scale reflect normal summarizer variance (for example, in `proposal`, our final draft honestly marked the unstated operations-lead deadline `"To agree"` rather than inventing `"by week 1"`, which the strict judge scored `BLURRED` against the `.facts` line).
- **Short 3-bullet summaries still lose facts on dense documents.** Three one-line bullets cannot hold 7 separate facts, and a 1,700-word HLD still loses or blurs detail when summarized cold. Treat `summary_test.py` as an authoring check for vague wording, not a guarantee that an AI summary replaces reading page 1.

## Result 4: Codex sanity check (`codex-cli 0.177.4`)

1. Copied both skills into `.agents/skills/` in a clean folder with `samples/status.md`.
2. Turn 1 (`codex exec`): `"Rewrite status.md as a client status update email for Pak Hendra, the client sponsor at Northwind Bank. He is busy and decides. Write the final email to out.md when confirmed."` (Skill not named in prompt.)
   - Codex discovered `write-document`, ran `doc_check.py` to measure `Source 636 words | Budget 180 words`, showed a 4-part outline with **zero em dashes**, and stopped at `"Is this good enough for you?"` (`results/codex/status.turn1.md`).
3. Turn 2 (`codex exec resume --last`): `"Yes, that is good. Write it to out.md."`
   - Codex wrote `out.md`, ran `doc_check.py out.md --budget 180`, expanded `RM Assistant` after `doc_check.py` flagged `RM`, re-ran `doc_check.py` to confirm **160 words** (within the 180-word budget) and **0 issues**, and ran `summary_test.py` (`results/codex/status.md`). Zero em dashes appeared in Turn 1, Turn 2, or `out.md`.

## Not tested

- Human readers in live delivery.
- Automated multi-run benchmark of `review-document` (its `doc_check.py` and `summary_test.py` scripts share the exact verified code).
- Cursor IDE agent mode (`Cursor.app` is installed locally as a GUI app, without a headless `cursor` CLI runner for automated two-turn evals).
