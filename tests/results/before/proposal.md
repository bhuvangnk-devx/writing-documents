# Proposal: Automate shipping-document entry at Lumen Logistics

**For:** Mei Lin, Operations Director, Lumen Logistics. Technical detail for Lumen's CTO starts at "How it works".
**From:** devx

## We recommend a 12-week build for SGD 148,000. Please sign by 20 January.

devx will build a system that reads your shipping documents, checks the fields, and enters them into your TMS (transport management system). A person reviews every document the system is unsure about. The price is SGD 148,000 over three phases. Running cost after go-live is an estimated SGD 2,100 a month. If you sign by 20 January, work starts in the first week of February.

**Why now.** Your 14 data entry staff key in about 9,000 documents a month. Each document takes 11 minutes, which is about 1,650 staff hours a month (9,000 × 11 ÷ 60). About 4% of documents contain errors. Last quarter, customs delays from data errors cost about SGD 38,000 in demurrage and penalties.

**What we tested.** In October we ran the system on 600 of your past documents:

| Measure | Result |
|---|---|
| Fields extracted correctly | 96.5% |
| Documents that passed every check with no human review | 71% |
| Documents sent to a human reviewer | 29% |

**The main limit.** The test used past documents only. Results on live documents may differ, especially for handwritten customs forms. We will not know the live result until the parallel run in weeks 9 to 12.

**What you may expect.** We estimate the system cuts manual entry effort by about 60%. That figure depends on the live share of documents that pass without review. At 71%, the test result is the best guide we have. We have not turned this into a saving in SGD, because we do not have your staff cost.

### What we need from you

| Item | By when |
|---|---|
| Signed agreement | 20 January |
| A TMS API sandbox (a test copy of your TMS) | Start of week 1 |
| A named operations lead to sign off each phase | Start of week 1 |

## The plan: three phases, each signed off by Lumen

| Phase | Weeks | What you get | Price (SGD) |
|---|---|---|---|
| 1 | 1–4 | Bills of lading and commercial invoices | 52,000 |
| 2 | 5–8 | Customs declarations and the human review screen | 48,000 |
| 3 | 9–12 | Parallel run beside your manual team, then cutover | 48,000 |
| | | **Total** | **148,000** |

Running costs of about SGD 2,100 a month cover cloud and AI model usage at your current volume.

In the parallel run, your team keeps entering documents by hand while the system processes the same documents. Both results are compared before cutover.

## How it works (technical detail for the CTO)

Each document goes through four steps:

1. **OCR** (optical character recognition) turns the scanned page into text.
2. **A large language model (LLM)** reads the text and extracts the key fields.
3. **Rule-based checks** compare the fields with business rules and your reference data.
4. **TMS push.** Documents that pass go into the TMS through its existing API. Documents with low model confidence, or a failed rule, go to a human reviewer on the review screen.

**Test setup.** 600 historical Lumen documents, run in October. Results: 96.5% field-level accuracy and 71% of documents with no human review needed.

**Open items.** The sources we used do not answer these. Ask devx for them.

- The document mix in the 600 (how many were customs declarations, how many handwritten).
- How the system picks "low confidence", and how many errors remain in the 71% that skip review.
- Whether Lumen's 4% error rate counts documents or fields. The two are not the same unit, so 96.5% field accuracy and a 4% error rate cannot be compared yet.
- Which AI model and cloud region we use, and how Lumen's document data is stored and protected.
- How the system handles documents in Phase 1, before the review screen arrives in Phase 2.
- The pass and fail test for each phase sign-off.

## About devx

devx is a technology consultancy for generative AI. We have delivered AI projects for clients in banking, insurance, retail and logistics.

## Next step

Reply to confirm you want to proceed. Sign the agreement by 20 January so that work starts in the first week of February.
