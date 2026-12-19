# Proposal: AI document processing for Lumen Logistics

## 1. Executive summary

Lumen's team keys in 9,000 shipping documents a month by hand. Data errors cost about SGD 38,000 last quarter. devx proposes an AI pipeline that reads the documents, checks them and sends them to your TMS (transport management system). A person reviews only the documents the pipeline doubts.

- **Price:** SGD 148,000 for 12 weeks. Running cost is about SGD 2,100 a month at current volumes.
- **Result we expect:** about 60% less manual data entry. This depends on the live straight-through rate (the share of documents that need no human review).
- **Proof:** on 600 historical documents, 96.5% of fields were correct and 71% passed all checks. Live results, especially for handwritten customs forms, may differ.
- **Decision needed:** Lumen signs the agreement by 20 January. Work then starts in the first week of February.

## 2. Understanding of your need

Lumen processes about 9,000 shipping documents a month: bills of lading, commercial invoices and customs declarations. Today 14 data entry staff key the fields into the TMS by hand.

| Measure | Today |
|---|---|
| Time per document | 11 minutes (average) |
| Error rate | About 4% |
| Cost of customs delays from data errors, last quarter | About SGD 38,000 (demurrage and penalties) |

Demurrage is the fee a carrier charges when cargo waits too long. Mei Lin gave us this figure.

## 3. Proposed solution

### 3.1 What the pipeline does

1. It extracts the key fields from each incoming document.
2. It checks the fields against business rules and reference data.
3. It pushes valid data into your TMS through its existing API (application programming interface).
4. It sends a document to a human reviewer when the model has low confidence or a check fails.

### 3.2 How it works (technical detail)

The pipeline combines three parts:

- **OCR** (optical character recognition) turns each scanned page into text.
- **A large language model (LLM)** extracts the fields from that text.
- **Rule-based validation** checks each field against your business rules and reference data.

The pipeline writes to the TMS only through its existing API. We need a sandbox copy of that API to build and test (section 5).

### 3.3 Proof of concept and its limit

In October we ran the pipeline on 600 of your historical documents.

- Field-level accuracy was 96.5%.
- 71% of documents passed all checks without human review.

These results come from historical documents only. Live documents may score differently, especially handwritten customs forms.

## 4. Phases, timeline and price

| Phase | Weeks | What we deliver | Price (SGD) |
|---|---|---|---|
| 1 | 1 to 4 | Bills of lading and commercial invoices | 52,000 |
| 2 | 5 to 8 | Customs declarations and the review screen | 48,000 |
| 3 | 9 to 12 | Parallel run (pipeline alongside the manual team), then cutover | 48,000 |
| **Total** | **12** | | **148,000** |

Running cost after go-live is estimated at SGD 2,100 a month for cloud and model usage, at current volumes. The 60% effort reduction is our estimate. It depends on the live straight-through rate.

## 5. What we need from Lumen, and next steps

| What we need | From | By when |
|---|---|---|
| Signed agreement | Lumen | 20 January |
| TMS API sandbox | Lumen | Start of week 1 |
| Named operations lead to sign off each phase | Lumen | To agree with devx |

With a signed agreement by 20 January, we start in the first week of February.
