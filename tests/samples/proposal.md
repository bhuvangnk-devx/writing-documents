# Proposal: AI-Powered Document Processing for Lumen Logistics

## Introduction

devx is delighted to present this proposal to Lumen Logistics. In today's rapidly evolving business landscape, organizations are increasingly looking to leverage the transformative power of artificial intelligence to drive efficiency, reduce costs, and unlock new value. We believe that Lumen Logistics is uniquely positioned to benefit from these advancements, and we are excited about the opportunity to partner with you on this journey.

## About devx

devx is a technology consultancy specializing in generative AI solutions. Over the past several years, we have delivered AI projects for clients across banking, insurance, retail, and logistics. Our team combines deep technical expertise with a strong understanding of business processes, allowing us to deliver solutions that are not only technically sound but also aligned with business outcomes.

## Understanding Your Needs

Based on our discussions with your operations team, we understand that Lumen currently processes approximately 9,000 shipping documents per month, including bills of lading, commercial invoices, and customs declarations. These documents are currently processed manually by a team of 14 data entry staff, who key in the relevant fields into your TMS. This process takes an average of 11 minutes per document and has an error rate of around 4%, which leads to customs delays and rework. Your operations director, Mei Lin, mentioned that customs delays caused by data errors cost Lumen roughly SGD 38,000 last quarter in demurrage and penalties.

## Our Proposed Solution

We propose to build an AI document processing pipeline that will automatically extract the key fields from incoming shipping documents, validate them against business rules and reference data, and push the validated data into your TMS via its existing API. Documents where the model has low confidence, or where a validation rule fails, will be routed to a human reviewer through a simple review screen. Our approach uses a combination of OCR, a large language model for field extraction, and rule-based validation. In a proof of concept we ran on 600 of your historical documents in October, the pipeline extracted fields with 96.5% field-level accuracy, and 71% of documents passed all checks without needing human review. We note that the proof of concept used historical documents only, and accuracy on live documents, especially handwritten customs forms, may differ.

## Approach and Timeline

The project would be delivered in three phases over 12 weeks. Phase 1 (weeks 1–4) would cover bills of lading and commercial invoices. Phase 2 (weeks 5–8) would add customs declarations and the review screen. Phase 3 (weeks 9–12) would be a parallel run, where the pipeline runs alongside the manual team, followed by cutover. We would need Lumen to provide a TMS API sandbox by the start of week 1, and a named operations lead to sign off each phase.

## Investment

The total investment for the 12-week engagement is SGD 148,000, made up of SGD 52,000 for Phase 1, SGD 48,000 for Phase 2, and SGD 48,000 for Phase 3. Running costs after go-live are estimated at SGD 2,100 per month for cloud and model usage at current volumes. We estimate that the solution could reduce the manual data entry effort by around 60%, though this depends on the live straight-through rate.

## Why devx

We bring a proven track record, a collaborative approach, and a commitment to excellence. We look forward to the opportunity to work together and are confident that this partnership will deliver significant value to Lumen Logistics.

## Next Steps

If this proposal is of interest, we would welcome the opportunity to discuss it further. To start in the first week of February, we would need a signed agreement by 20 January.
