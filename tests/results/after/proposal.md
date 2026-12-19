# Proposal: Automate shipping-document entry for Lumen Logistics

Mei Lin: please sign the agreement by 20 January, so devx can start in the first week of February. The project costs SGD 148,000 over 12 weeks. It aims to cut manual data entry by about 60%, but this depends on how many live documents pass without review. A test on 600 of your past documents passed 71% without review.

## The problem: manual entry costs time and money

Lumen's 14 data entry staff key in about 9,000 shipping documents a month. The documents are bills of lading, commercial invoices and customs declarations. Each document takes 11 minutes, which is about 1,650 staff hours a month (9,000 × 11 minutes).

About 4% of documents have errors. Errors cause customs delays and rework. Last quarter, delays from data errors cost Lumen about SGD 38,000 in demurrage (port storage charges) and penalties.

## The proof: a test on 600 of your documents

In October, devx ran the pipeline on 600 of Lumen's historical documents.

| Result | Value |
|---|---|
| Field-level accuracy | 96.5% |
| Documents that passed all checks with no human review | 71% |

**Limit:** the test used historical documents only. Accuracy on live documents may differ, especially for handwritten customs forms. Phase 3 measures this on live documents before cutover.

## What we propose

We build a pipeline that reads each incoming document and extracts the key fields. It checks the fields against business rules and reference data. It then sends valid data to your TMS (transport management system) through its existing API.

A person reviews a document when the model has low confidence or a check fails. Reviewers use a simple review screen.

## Cost

| Item | Amount (SGD) |
|---|---|
| Phase 1 (weeks 1–4) | 52,000 |
| Phase 2 (weeks 5–8) | 48,000 |
| Phase 3 (weeks 9–12) | 48,000 |
| **Total, 12 weeks** | **148,000** |
| Running cost after go-live (cloud and model usage, at current volumes) | 2,100 a month |

We estimate that the solution cuts manual data entry effort by about 60%. This estimate depends on the live straight-through rate, which is the share of live documents that pass without review. We have not measured that rate yet.

## Plan

| Phase | Weeks | Scope |
|---|---|---|
| 1 | 1–4 | Bills of lading and commercial invoices |
| 2 | 5–8 | Customs declarations and the review screen |
| 3 | 9–12 | Parallel run: the pipeline runs beside the manual team. Then cutover. |

## What we need from Lumen

1. **Signed agreement by 20 January.** Owner: Lumen (Mei Lin decides). This sets a start in the first week of February.
2. **TMS API sandbox by the start of week 1.** Owner: Lumen. We cannot start Phase 1 without it.
3. **A named operations lead who signs off each phase.** Owner: Lumen.

## How it works (technical detail)

This section is for Lumen's CTO.

**Pipeline.** Three steps run in order:

1. OCR (optical character recognition) turns each document image into text.
2. A large language model extracts the key fields from the text.
3. Rule-based checks validate the fields against business rules and reference data.

The pipeline writes valid data to the TMS through its existing API. It sends a document to the human review screen when model confidence is low or a check fails.

**Test setup.** The October test used 600 historical Lumen documents. We measured accuracy per field: 96.5% of fields were extracted correctly. 71% of documents passed every check with no review.

**What the test did not cover:**

- Live documents. The test used historical documents only.
- Handwritten customs forms. Accuracy on these may be lower.
- The review rate on customs declarations, which Phase 2 adds.

**How we reduce this risk.** Phase 3 runs the pipeline beside the manual team on live documents. Lumen sees the live straight-through rate before cutover.

**Not yet specified.** This proposal does not state the model and OCR product, the hosting location, data handling, or the confidence threshold for review.
