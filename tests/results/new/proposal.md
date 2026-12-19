# Proposal: AI document processing for Lumen Logistics

## Executive summary

Lumen's 14 data entry staff key in about 9,000 shipping documents a month. About 4% of them contain errors. Customs delays from data errors cost Lumen about SGD 38,000 last quarter.

devx proposes an AI pipeline that reads the documents, checks them and sends valid data to your TMS (transport management system). A person reviews only the documents the pipeline cannot validate. In a proof of concept, 71% of documents needed no human review.

The price is SGD 148,000 for 12 weeks. Running cost after go-live is about SGD 2,100 a month. One limit can change the result: the proof of concept used historical documents only. Live accuracy, especially on handwritten customs forms, may differ.

To start in the first week of February, devx needs a signed agreement by 20 January.

## Understanding of your need

Lumen processes about 9,000 shipping documents a month: bills of lading, commercial invoices and customs declarations. Today the process looks like this:

| Item | Today |
|---|---|
| Staff who key in fields to the TMS | 14 |
| Time for each document | 11 minutes on average |
| Error rate | About 4% |
| Cost of customs delays from data errors, last quarter | About SGD 38,000 (demurrage and penalties, as Mei Lin told us) |

Errors cause customs delays and rework.

## Proposed solution

The pipeline reads each incoming document, extracts the key fields, checks them and pushes the valid data into your TMS. It uses the existing TMS API.

### Approach and method (technical detail)

Each document goes through four steps:

1. **OCR** (optical character recognition) turns the document image into text.
2. **A large language model** extracts the key fields from the text.
3. **Rule-based validation** checks the fields against your business rules and reference data.
4. **TMS API push** sends the validated data to your TMS.

The pipeline sends a document to a human reviewer when the model has low confidence or a validation rule fails. The reviewer uses a simple review screen.

### Proof of concept result

In October, devx ran the pipeline on 600 of your historical documents:

| Measure | Result |
|---|---|
| Field-level accuracy | 96.5% |
| Documents that passed all checks with no human review | 71% |

This was a test on historical documents. It is not a result on live documents. Accuracy on live documents, especially handwritten customs forms, may differ. Phase 3 measures it (see the plan below).

## Scope and deliverables

devx delivers:

- Automatic extraction and validation for bills of lading and commercial invoices (Phase 1).
- The same for customs declarations, and the human review screen (Phase 2).
- A parallel run next to your manual team, then cutover (Phase 3).

This proposal covers these three document types only.

## Plan and timeline

The project takes 12 weeks in three phases. A named Lumen operations lead signs off each phase.

| Phase | Weeks | What devx delivers |
|---|---|---|
| 1 | 1–4 | Bills of lading and commercial invoices |
| 2 | 5–8 | Customs declarations and the review screen |
| 3 | 9–12 | Parallel run with the manual team, then cutover |

## Pricing

| Item | Price (SGD) |
|---|---|
| Phase 1 | 52,000 |
| Phase 2 | 48,000 |
| Phase 3 | 48,000 |
| **Total, 12 weeks** | **148,000** |

Running cost after go-live is about SGD 2,100 a month for cloud and model usage at current volumes.

devx estimates the solution can reduce manual data entry effort by about 60%. This depends on the live straight-through rate (the share of documents that need no human review). The proof of concept gave 71% on historical documents.

## Assumptions and dependencies

The dates depend on two items from Lumen:

- A TMS API sandbox, ready by the start of week 1.
- One named operations lead, who signs off each phase.

## Risks

**Live accuracy may be lower than the proof of concept.** The proof of concept used historical documents. Handwritten customs forms are the main concern. Phase 3 runs the pipeline next to the manual team before cutover, so Lumen sees live results first. A lower live straight-through rate lowers the 60% effort reduction.

## Next steps

| Who | What | By when |
|---|---|---|
| Mei Lin (Lumen) | Sign the agreement | 20 January |
| Lumen | Give the TMS API sandbox | Start of week 1 (first week of February) |
| Lumen | Name the operations lead | Before week 1 (proposed) |
