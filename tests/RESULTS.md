# Test results

Date: 19 December 2026. No human reader test has been run. All results below come from AI model and script checks only:

- **Standard 4-sample suite:** Claude Sonnet (`claude -p --model sonnet`), matching the `5fb4294` baseline.
- **Small-model edge cases:** Claude Haiku (`claude -p --model haiku`).
- **Cross-agent check:** OpenAI Codex (`codex-cli 0.177.4`).

## Samples and setup

| Sample | Source words | Readers |
|---|---:|---|
| `samples/status.md`: weekly bank status update | 636 | Client sponsor (decides), project team |
| `samples/proposal.md`: SGD 148,000 automation proposal | 608 | Operations director (holds budget), CTO |
| `samples/design.md`: caching design doc | 660 | Engineering manager (approves), tech lead, security team |
| `samples/sysdesign.md`: merchant onboarding workshop notes for a high-level design (HLD) | 2,173 | Architecture Review Board (ARB), security team, tech lead |

All word counts come from `doc_check.py` (body words). Each rewrite ran in two turns (`tests/bin/rewrite.sh`): Turn 1 confirmed the outline and budget; Turn 2 wrote the draft (`results/old/` for `5fb4294`, `results/new/` for this branch).

## Result 1: length, budgets, scan checks and source coverage (`sonnet`)

| Doc | Version | Budget | Words | vs Source | Page 1 | >70w paras | >30w sents | Vague | Em dashes | Undefined terms |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Status | Source | n/a | 636 | n/a | 131 | 4 | 8 | 12 | 0 | 3 |
| Status | Before | none | 263 | -59% | 173 | 0 | 1 | 0 | 0 | 0 |
| Status | Final | 250 | **242** | **-62%** | **168** | 0 | 1 (31w) | 0 | 0 | 0 |
| Proposal | Source | n/a | 608 | n/a | 72 | 4 | 2 | 4 | 0 | 2 |
| Proposal | Before | none | 685 | +13% | 203 | 0 | 1 | 0 | 0 | 0 |
| Proposal | Final | 480 (+61 flagged) | **541** | **-11%** | **142** | 0 | 0 | 0 | 0 | 0 |
| Design | Source | n/a | 660 | n/a | 82 | 5 | 5 | 1 | 0 | 5 |
| Design | Before | none | 793 | +20% | 146 | 0 | 0 | 0 | 0 | 0 |
| Design | Final | 620 | **598** | **-9%** | **117** | 0 | 0 | 0 | 0 | 0 |
| System design | Source | n/a | 2,173 | n/a | 371 | 6 | 16 | 1 | 0 | 20 |
| System design | Before | none | 3,328 | +53% | 443 | 0 | 0 | 0 | 0 | 1 |
| System design | Final | 2,400 | **2,272** | **+5%** | **304** | 0 | 0 | 0 | 0 | 0 |

**Verbose drafts shrank; dense HLD notes kept full coverage.** Status (-62%), Proposal (-11%) and Design (-9%) are shorter than their sources. System design dropped 1,056 words from Before (3,328 to 2,272 words, inside its 2,400-word budget). Proposal flagged its +61-word table variance in Turn 2 instead of deleting source numbers.

**Quick scan (30 seconds) shows purpose, impact, action, deadline and caveats.** Proposal page 1 keeps the 96.5% and 71% results beside the historical-only and handwritten customs caveat. System design page 1 names Bank Nusantara and states the June 2027 VeriData contract expiry and 28 February API risk beside the August pilot.

**Three-minute skim shows rationale, trade-offs, dependencies and next steps.** Design keeps Option C's upside ("could give the best latency") beside its 60% calendar flaw. System design maps Option B to the three 2023 WebSphere failure causes, and lists the 28 February and June dates above the August pilot.

**Actual omissions vs source:**

- `status`: cut greeting, September kick-off history and closing thanks (noted in Turn 2).
- `proposal`: cut uncheckable praise in `About devx` and `Why devx` (noted in Turn 1 and Turn 2).
- `design`: 0 substantive source details omitted.
- `sysdesign`: 0 architectural, security, cost, risk, assumption, dependency or timeline facts omitted; Turn 2 noted the two cut `Misc` lines (`Merchant Go` nickname and parked GenAI question).

## Result 2: AI summary smoke test (`sonnet`, 2 runs = 14 checks per cell)

`tests/bin/score.sh` asked a fresh model `"What was this doc about?"` (`open`) or `"... 3 bullets, one line each"` (`short`). Raw lines live in `results/scores.txt`.

| Doc | Source open (kept / blurred / dropped) | Before open | Final open | Source short | Before short | Final short |
|---|---|---|---|---|---|---|
| Status | 12 / 2 / 0 | 14 / 0 / 0 | 13 / 1 / 0 | 10 / 4 / 0 | 10 / 1 / 3 | 10 / 3 / 1 |
| Proposal | 12 / 2 / 0 | 12 / 2 / 0 | 9 / 5 / 0 | 8 / 3 / 3 | 6 / 7 / 1 | 6 / 6 / 2 |
| Design | 11 / 3 / 0 | 10 / 4 / 0 | 11 / 3 / 0 | 9 / 3 / 2 | 8 / 4 / 2 | 10 / 4 / 0 |
| System design | 5 / 8 / 1 | 6 / 8 / 0 | **8 / 4 / 2** | 1 / 9 / 4 | 2 / 10 / 2 | **4 / 8 / 2** |

Open summaries of `status`, `proposal` and `design` dropped 0 of 42 facts. In `proposal`, 2 blurred marks came from honestly writing `"To agree with devx"` for the operations-lead date (unstated in the source).

In `sysdesign`, putting the June 2027 contract expiry and 28 February API risk on page 1 raised open survival to 8 of 14 and 3-bullet survival to 4 of 14. Peak-load numbers (`4,000/day, 120 users`) sit in sections 2.1 and 2.2, so their absence in summaries is an AI compression loss, not a draft omission.

## Result 3: Small-model edge-case tests (`claude -p --model haiku`)

| Test | Input and constraint | Result on Claude Haiku |
|---|---|---|
| **Changed client template** | `samples/design.md` with mandatory 4-heading client order (`1. Problem and Cost`, `2. Proposed Cache Design`, `3. Options and Risks`, `4. Required Sign-offs`) | Passed. Confirmed the 4-heading outline first, wrote **515 words** (138 on page 1) in that exact order, kept all source facts, 0 em dashes, 0 `doc_check.py` issues. |
| **Tight hard word limit** | `samples/proposal.md` (608 words) with hard limit: `at most 220 words total` | Passed. Confirmed outline first, wrote **220 words** (68 on page 1), kept `96.5% field accuracy, on historical documents only`, the handwritten customs caveat, and the live straight-through condition, 0 `doc_check.py` issues, and listed every cut/merge in Turn 2. |
| **Short status update** | `samples/status.md` (636 words) as a short sponsor email | Passed. Confirmed outline first, wrote **175 words** on one screen without forced `##` headings, led with 15 January risk and 23 December ask, 0 `doc_check.py` issues. |
| **Review catches missing qualification** | `review-document` on a 195-word proposal draft claiming `96.5%` accuracy and `60%` effort cut without the historical-only / handwritten caveat | Passed. Ranked the missing qualification **#1 (`1. Blocks | CTO`)**, quoted the exact sentence, gave a replacement restoring both caveats, and separated a draft error on SGD 38,000 from AI summary losses. |

## Result 4: Codex sanity check (`codex-cli 0.177.4`)

Codex found `write-document` on its own and measured `Source 636 words | Budget 180 words`. It confirmed an outline with 0 em dashes (`results/codex/status.turn1.md`), then wrote a **160-word** email with 0 `doc_check.py` issues (`results/codex/status.md`). That ultra-short email omitted one secondary detail (`18 new relationship managers (RMs) from Jakarta Selatan`, keeping `43` total pilot users).

## Limitations and untested checks

- **No human reader test:** all checks used AI models (`sonnet`, `haiku`, `codex-cli`) and `doc_check.py`.
- **Cursor IDE:** `Cursor.app` has no headless CLI runner on this machine, so Cursor was not tested end-to-end.
- **Binary formats:** `.docx`, PDF and slides workflows were not run in the automated CLI suite.
