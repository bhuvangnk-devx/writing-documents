# Proposal: AI document processing for Lumen Logistics

**Prepared for:** Mei Lin, Operations Director, Lumen Logistics
**Prepared by:** devx

## 1. Executive summary: SGD 148,000 build to stop SGD 38,000 a quarter in error costs

Data errors on shipping documents cost Lumen about SGD 38,000 (Singapore dollars) in demurrage and penalties last quarter. Lumen keys in 9,000 documents a month by hand, with an error rate of about 4%.

devx proposes a 12-week build of a pipeline that reads these documents, checks the fields, and sends clean data to your TMS (transport management system). A human reviews each document the pipeline is not sure about.

- **Price:** SGD 148,000 for the 12-week build. Running cost after go-live is about SGD 2,100 a month at current volumes.
- **Proof, with its limit:** in a test on 600 of your historical documents, the pipeline read 96.5% of fields correctly, and 71% needed no human review. The test used historical documents only, so accuracy on live documents, especially handwritten customs forms, may differ.
- **Decision needed:** a signed agreement by 20 January, so work starts in the first week of February.
- **What we need from Lumen:** a TMS API sandbox and a named operations lead by the start of week 1.

## 2. Your need: manual entry costs time and causes customs delays

| Item | Today |
|---|---|
| Shipping documents a month | About 9,000 (bills of lading, commercial invoices, customs declarations) |
| Staff who key them into the TMS | 14 data entry staff |
| Time for each document | 11 minutes on average |
| Error rate | About 4% |
| Cost of data errors last quarter | About SGD 38,000 in demurrage and penalties (customs delays) |

## 3. Proposed solution: extract, check, send to the TMS, review the doubtful

The pipeline has four steps:

1. It reads each incoming document with OCR (optical character recognition, which turns scanned pages into text).
2. A large language model extracts the key fields.
3. Rules check the fields against your business rules and reference data.
4. It sends validated data to the TMS through the existing TMS API.

If the model has low confidence, or a rule fails, the document goes to a human reviewer on a simple review screen.

### 3.1 Technical detail (for the CTO)

- **Extraction:** OCR plus a large language model extracts the fields.
- **Validation:** rule-based checks against business rules and reference data.
- **Integration:** the pipeline uses the TMS API that exists today. It needs a sandbox first (section 6).
- **Routing:** low model confidence or a failed rule sends the document to the review screen.

### 3.2 Evidence from the proof of concept

We ran the pipeline in October on 600 of your historical documents.

| Measure | Result |
|---|---|
| Field-level accuracy | 96.5% |
| Documents that passed all checks with no human review | 71% |

**Limit:** this result comes from historical documents. Live documents, especially handwritten customs forms, may give different accuracy. Phase 3 runs the pipeline on live documents next to the manual team, before cutover.

## 4. Scope and phases

| Phase | Weeks | What it covers | Price (SGD) |
|---|---|---|---|
| 1 | 1–4 | Bills of lading and commercial invoices | 52,000 |
| 2 | 5–8 | Customs declarations and the review screen | 48,000 |
| 3 | 9–12 | Parallel run, where the pipeline runs next to the manual team, then cutover | 48,000 |
| **Total** | **12** | | **148,000** |

A named Lumen operations lead signs off each phase.

## 5. Pricing

- **Build:** SGD 148,000 in total, split by phase as in section 4.
- **Running cost after go-live:** about SGD 2,100 a month for cloud and model usage, at current volumes.
- **Expected saving:** about 60% less manual data entry effort.
- **Condition:** the saving depends on the live straight-through rate, the share of documents that need no human review. The proof of concept gave 71% on historical documents.

## 6. What we need from Lumen

| Item | Owner | By |
|---|---|---|
| TMS API sandbox | Lumen | Start of week 1 |
| Named operations lead, who signs off each phase | Lumen (Mei Lin to name) | Start of week 1 |

## 7. Next steps: sign by 20 January

| Action | Owner | By |
|---|---|---|
| Sign the agreement | Mei Lin | 20 January |
| Name the operations lead | Lumen | Start of week 1 |
| Provide the TMS API sandbox | Lumen | Start of week 1 |
| Start Phase 1 | devx | First week of February |
