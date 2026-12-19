# Proposal: AI document processing for Lumen Logistics

## Executive summary

Manual data entry errors cost Lumen about SGD 38,000 last quarter. We propose a pipeline that reads each document, checks the fields and enters them in your TMS (transport management system). The price is SGD 148,000 over 12 weeks. In a test on 600 of your past documents, 96.5% of fields were correct.

Mei Lin: please sign by 20 January for a start in the first week of February.

## Your need: 4% errors cause customs delays

- Lumen handles about 9,000 shipping documents a month: bills of lading, commercial invoices and customs declarations.
- 14 staff key the fields into the TMS by hand. Each document takes 11 minutes on average.
- About 4% of documents contain errors. These cause customs delays and rework.
- Customs delays from data errors cost roughly SGD 38,000 last quarter in demurrage (port storage charges) and penalties.

## Proposed solution: automatic entry, human review of exceptions

The pipeline extracts the key fields from each incoming document. It checks them against business rules and reference data. It then sends the valid data to your TMS through its existing API.

A reviewer sees any document with low model confidence or a failed rule on a simple review screen.

**Proof of concept:** we tested 600 of your historical documents in October. Field-level accuracy was 96.5%. 71% of documents passed all checks without human review. Live documents, especially handwritten customs forms, may give different accuracy.

### How it works (technical detail)

1. OCR (optical character recognition) turns each document into text.
2. A large language model extracts the fields from the text.
3. Rule-based validation checks each field against business rules and reference data.
4. Documents that pass go to the TMS through its existing API. Other documents go to the review screen.

## Plan and price: three phases, SGD 148,000

| Phase | Weeks | Scope | Price (SGD) |
|---|---|---|---|
| 1 | 1 to 4 | Bills of lading and commercial invoices | 52,000 |
| 2 | 5 to 8 | Customs declarations and the review screen | 48,000 |
| 3 | 9 to 12 | Parallel run beside the manual team, then cutover | 48,000 |
| Total | 12 | | 148,000 |

- Running cost after go-live: about SGD 2,100 a month for cloud and model usage, at current volumes.
- We estimate a 60% cut in manual data entry effort. This depends on the live rate of documents that pass without review.

## What we need from Lumen

- A TMS API sandbox by the start of week 1.
- A named operations lead to sign off each phase.

## Next steps

| Who | Action | By when |
|---|---|---|
| Mei Lin | Sign the agreement | 20 January |
| Lumen | Provide the TMS API sandbox | Start of week 1 (first week of February) |
| Lumen | Name the operations lead who signs off each phase | To agree |
