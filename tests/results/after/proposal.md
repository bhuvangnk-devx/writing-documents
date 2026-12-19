# Proposal: Automated shipping-document entry for Lumen Logistics

**To:** Mei Lin, Operations Director, Lumen Logistics (cc: Lumen CTO)
**From:** devx

## Executive summary

Lumen's 14 data entry staff key in about 9,000 shipping documents a month. Each document takes 11 minutes, and about 4% contain errors. Data errors cost Lumen about SGD (Singapore dollars) 38,000 in demurrage and penalties last quarter.

devx proposes a pipeline that reads each document, checks the fields, and sends clean data to your transport management system (TMS). A person reviews only the documents that fail a check. On 600 of your historical documents, the pipeline read 96.5% of fields correctly. It passed 71% of documents with no human review.

| Item | Value |
|---|---|
| Duration | 12 weeks, 3 phases |
| Price | SGD 148,000 |
| Running cost after go-live | About SGD 2,100 a month at current volume |
| Start | First week of February, if Lumen signs by 20 January |

## Your current process

| Measure | Today |
|---|---|
| Documents a month | About 9,000 (bills of lading, commercial invoices, customs declarations) |
| Staff who key in fields to the TMS | 14 |
| Time for each document | 11 minutes on average |
| Error rate | About 4% |
| Cost of customs delays from data errors | About SGD 38,000 last quarter |

## Proposed solution and how it works

The pipeline has four steps:

1. **OCR** (optical character recognition) turns each scanned document into text.
2. A **large language model** extracts the key fields from the text.
3. **Rules and reference data** validate each field.
4. The pipeline pushes validated data into the TMS through its existing API.

If the model has low confidence in a field, or a validation rule fails, the document goes to a person on a review screen. The person corrects it, and then the data goes to the TMS.

### Proof of concept results

| Measure | Result |
|---|---|
| Test set | 600 of Lumen's historical documents, run in October |
| Field-level accuracy | 96.5% |
| Documents with no human review | 71% |

**Limit:** the test used historical documents only. Accuracy on live documents may differ, especially on handwritten customs forms. The Phase 3 parallel run tests live accuracy.

### Open technical points for Lumen's CTO

These points are not yet fixed. We propose to agree them with Lumen's technical team in week 1:

- Which model, and where Lumen's documents are processed and stored.
- The confidence threshold that sends a document to review.
- The TMS API sandbox: who provides it, and its limits.

## Scope and timeline

| Phase | Weeks | Scope | Price (SGD) |
|---|---|---|---|
| 1 | 1–4 | Bills of lading and commercial invoices | 52,000 |
| 2 | 5–8 | Customs declarations and the review screen | 48,000 |
| 3 | 9–12 | Parallel run: the pipeline runs beside the manual team. Then cutover. | 48,000 |
| Total | 12 | | 148,000 |

A named Lumen operations lead signs off each phase.

## Investment and expected benefit

- **Project price:** SGD 148,000 (52,000 + 48,000 + 48,000).
- **Running cost after go-live:** about SGD 2,100 a month for cloud and model usage, at current volume.
- **Effort saved:** we estimate manual data entry effort falls by about 60%.
- **Condition:** this depends on the live rate of documents that need no review. The proof of concept rate was 71%.

## Team and relevant experience

devx is a generative AI consultancy. We have delivered AI projects for clients in banking, insurance, retail and logistics.

## What we need from Lumen

| Who | What | By when |
|---|---|---|
| Mei Lin | Sign the agreement | 20 January |
| Lumen (owner to name) | Provide the TMS API sandbox | Start of week 1 |
| Mei Lin | Name the operations lead who signs off each phase | Before week 1 (proposed) |

If Lumen signs by 20 January, work starts in the first week of February.
