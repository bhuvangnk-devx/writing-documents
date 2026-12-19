# Before and after: three sample documents

Same source content, three versions of each: A is the source with no skill, B is the old skill (main, 60d8092), C is the new skill (this branch).

The new skill keeps the standard structure of each type. Only the status update leads with the status and the request. The proposal and the design doc explain first and put the requests at the end, in their own section.

AI summary test: a fresh model summarizes the document, and a judge checks 7 must-keep facts. 2 runs each, so the score is out of 14. "Open" asks "What was this doc about?". "3 bullets" asks for 3 one-line bullets.

| Document | Words (A / B / C) | Open summary, facts kept | 3-bullet summary, facts kept |
|---|---|---|---|
| Status update | 636 / 327 / 251 | Source 13, old 11, new 11 | Source 5 of 7 in 1 valid run, old 9, new 12 |
| Proposal | 608 / 688 / 586 | Source 11, old 11, new 12 | Source 8, old 6, new 6 |
| Design doc | 660 / 996 / 926 | Source 12, old 12, new 11 | Source 7, old 9, new 6 |

Word counts are body words from `doc_check.py`.


---

# Status update (lead with the point: the norm for this type)


## Status: A. Source, no skill

### Weekly Project Update – Week 14

Hi team,

I hope everyone had a great week! As we continue our journey on the Northwind Bank RM Assistant engagement, I wanted to take a moment to share a comprehensive overview of where things stand across the various workstreams, along with some reflections on the progress we have made and the road ahead.

#### Background

As you may recall, the RM Assistant project kicked off in early September with the goal of helping relationship managers prepare for client meetings more efficiently by pulling together portfolio data, recent transactions, and product recommendations into a single briefing. The project is structured into three phases, and we are currently in Phase 2, which focuses on integrating with the core banking data warehouse and expanding the pilot to more users.

#### Progress This Week

The team has been working very hard this week and I am pleased to report that we made significant progress on a number of fronts. On the data integration side, the engineering team completed the connection to the portfolio holdings tables in the data warehouse, and we are now able to pull holdings for all 4,200 pilot customers. The transactions feed is also mostly working, although there are still some issues with the way certain foreign currency transactions are being represented, which the team is looking into.

On the pilot side, we onboarded 18 additional relationship managers from the Jakarta Selatan branch, bringing the total number of pilot users to 43. Feedback has been generally positive, with RMs telling us that the briefings save them time. In the survey we ran last Friday, the average reported time to prepare for a client meeting dropped from 35 minutes to 12 minutes, which is a really encouraging result, although we should note that only 21 of the 43 RMs responded to the survey so far.

We also had a productive session with the compliance team regarding the product recommendation feature. They raised some concerns about whether the recommendations could be considered financial advice under the OJK guidelines, and it was agreed that we would add a disclaimer and that the recommendations would need to be reviewed by Ibu Ratna's team before they are shown to RMs in production.

#### Challenges and Risks

As with any project of this complexity, there have been some challenges along the way. The biggest issue at the moment is that the service account we need to access the production data warehouse has still not been created. This has been pending for some time now, and it is currently waiting on a design review from Reza on the infrastructure team. Without this service account, we cannot move the pilot onto production data, and the Phase 2 go-live date of 15 January could be at risk if the account is not created by 23 December, because the team needs about three weeks of testing on production data before go-live.

Another smaller point is that the LLM costs have been somewhat higher than we originally estimated, at roughly USD 1,850 for November versus the USD 1,200 we had budgeted, mostly because of longer briefings. We are looking at some options to bring this down, such as caching and shorter prompts, and we think we can get back within budget by January.

#### Next Steps

Going forward, the team will continue working on the foreign currency transaction issue, will follow up on the service account, and will start preparing the compliance disclaimer text. We would also really appreciate it if Pak Hendra could help us escalate the service account request with Reza's manager, as this is now the critical path item. We will also share the updated cost projections next week.

Thank you all for your continued support, and please don't hesitate to reach out if you have any questions or concerns!

Best regards,
Arjun


## Status: B. Old skill (main)

### RM Assistant, Week 14: Phase 2 go-live on 15 January is at risk

**Pak Hendra, we need your help by 23 December.** The service account for the production data warehouse is not created yet. It waits for a design review by Reza (infrastructure team). The team needs about three weeks of testing on production data before go-live. If the account does not exist by 23 December, the 15 January go-live date is at risk. Please ask Reza's manager to speed up the review. Other work continues. One smaller issue: the cost of the AI language model (LLM) was USD 1,850 in November against a budget of USD 1,200.

#### What we need from you

| Request | By |
|---|---|
| Escalate the service account request to Reza's manager | 23 December |

#### Progress this week

| Area | Result |
|---|---|
| Pilot users | 43 relationship managers (RMs), up by 18 from the Jakarta Selatan branch |
| Meeting preparation time | Average fell from 35 to 12 minutes (survey: 21 of 43 RMs answered) |
| Holdings data | Connected for all 4,200 pilot customers |
| Transactions data | Mostly working. Some foreign currency transactions show wrongly. The team is fixing this. |
| Compliance | Agreed: add a disclaimer, and Ibu Ratna's team reviews recommendations before RMs see them in production |

Only about half of the pilot users answered the survey. Treat the 12-minute figure as early.

#### Risks

**Service account (critical path).** Without it, the pilot cannot move to production data. This is the only item that can move the go-live date.

**LLM cost.** November cost was USD 1,850, which is USD 650 over budget. Briefings are longer than we planned. We will try caching and shorter prompts. We expect to be back within budget by January. This is an estimate, not a result. We will send updated cost projections next week.

#### Next steps for the project team

1. Fix the foreign currency transaction display.
2. Follow up on the service account with Reza.
3. Write the compliance disclaimer text.
4. Share updated cost projections next week.

Arjun


## Status: C. New skill (this branch)

### Northwind Bank RM Assistant, Week 14: Phase 2 go-live on 15 January is at risk

**To:** Pak Hendra and the Northwind Bank project team
**From:** Arjun

**Status: at risk.** The production service account is not created. It waits on Reza's infrastructure design review. The team needs three weeks of testing on production data before go-live. If the account does not exist by 23 December, the 15 January go-live date is at risk.

**Ask:** Pak Hendra, please escalate the service account request to Reza's manager. We need the account by 23 December.

#### Progress: pilot grows to 43 RMs, time saved
- **Data:** We pull portfolio holdings for all 4,200 pilot customers.
- **Pilot:** 18 new relationship managers (RMs, who use the assistant) from Jakarta Selatan joined. The pilot now has 43 RMs.
- **Time saved:** In the survey, average meeting preparation fell from 35 to 12 minutes. Only 21 of 43 RMs have answered.
- **Compliance:** Ibu Ratna's team will review product recommendations before RMs see them in production. We add a disclaimer, because the regulator OJK may treat recommendations as financial advice.

#### Risks: foreign currency data and LLM cost
- **Foreign currency transactions:** The transactions feed shows some of them wrongly. The team is fixing it.
- **Cost of the large language model (LLM):** November cost USD 1,850 against a budget of USD 1,200. We will use caching and shorter prompts to return to budget by January.

#### Next
- **Arjun's team:** Fix the foreign currency issue and write the disclaimer text.
- **Arjun:** Send updated cost projections next week.


---

# Proposal (standard proposal order: executive summary first, request in "What we need from Lumen" at the end)


## Proposal: A. Source, no skill

### Proposal: AI-Powered Document Processing for Lumen Logistics

#### Introduction

devx is delighted to present this proposal to Lumen Logistics. In today's rapidly evolving business landscape, organizations are increasingly looking to leverage the transformative power of artificial intelligence to drive efficiency, reduce costs, and unlock new value. We believe that Lumen Logistics is uniquely positioned to benefit from these advancements, and we are excited about the opportunity to partner with you on this journey.

#### About devx

devx is a technology consultancy specializing in generative AI solutions. Over the past several years, we have delivered AI projects for clients across banking, insurance, retail, and logistics. Our team combines deep technical expertise with a strong understanding of business processes, allowing us to deliver solutions that are not only technically sound but also aligned with business outcomes.

#### Understanding Your Needs

Based on our discussions with your operations team, we understand that Lumen currently processes approximately 9,000 shipping documents per month, including bills of lading, commercial invoices, and customs declarations. These documents are currently processed manually by a team of 14 data entry staff, who key in the relevant fields into your TMS. This process takes an average of 11 minutes per document and has an error rate of around 4%, which leads to customs delays and rework. Your operations director, Mei Lin, mentioned that customs delays caused by data errors cost Lumen roughly SGD 38,000 last quarter in demurrage and penalties.

#### Our Proposed Solution

We propose to build an AI document processing pipeline that will automatically extract the key fields from incoming shipping documents, validate them against business rules and reference data, and push the validated data into your TMS via its existing API. Documents where the model has low confidence, or where a validation rule fails, will be routed to a human reviewer through a simple review screen. Our approach uses a combination of OCR, a large language model for field extraction, and rule-based validation. In a proof of concept we ran on 600 of your historical documents in October, the pipeline extracted fields with 96.5% field-level accuracy, and 71% of documents passed all checks without needing human review. We note that the proof of concept used historical documents only, and accuracy on live documents, especially handwritten customs forms, may differ.

#### Approach and Timeline

The project would be delivered in three phases over 12 weeks. Phase 1 (weeks 1–4) would cover bills of lading and commercial invoices. Phase 2 (weeks 5–8) would add customs declarations and the review screen. Phase 3 (weeks 9–12) would be a parallel run, where the pipeline runs alongside the manual team, followed by cutover. We would need Lumen to provide a TMS API sandbox by the start of week 1, and a named operations lead to sign off each phase.

#### Investment

The total investment for the 12-week engagement is SGD 148,000, made up of SGD 52,000 for Phase 1, SGD 48,000 for Phase 2, and SGD 48,000 for Phase 3. Running costs after go-live are estimated at SGD 2,100 per month for cloud and model usage at current volumes. We estimate that the solution could reduce the manual data entry effort by around 60%, though this depends on the live straight-through rate.

#### Why devx

We bring a proven track record, a collaborative approach, and a commitment to excellence. We look forward to the opportunity to work together and are confident that this partnership will deliver significant value to Lumen Logistics.

#### Next Steps

If this proposal is of interest, we would welcome the opportunity to discuss it further. To start in the first week of February, we would need a signed agreement by 20 January.


## Proposal: B. Old skill (main)

### Proposal: Automate shipping-document entry at Lumen Logistics

**For:** Mei Lin, Operations Director, Lumen Logistics. Technical detail for Lumen's CTO starts at "How it works".
**From:** devx

#### We recommend a 12-week build for SGD 148,000. Please sign by 20 January.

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

##### What we need from you

| Item | By when |
|---|---|
| Signed agreement | 20 January |
| A TMS API sandbox (a test copy of your TMS) | Start of week 1 |
| A named operations lead to sign off each phase | Start of week 1 |

#### The plan: three phases, each signed off by Lumen

| Phase | Weeks | What you get | Price (SGD) |
|---|---|---|---|
| 1 | 1–4 | Bills of lading and commercial invoices | 52,000 |
| 2 | 5–8 | Customs declarations and the human review screen | 48,000 |
| 3 | 9–12 | Parallel run beside your manual team, then cutover | 48,000 |
| | | **Total** | **148,000** |

Running costs of about SGD 2,100 a month cover cloud and AI model usage at your current volume.

In the parallel run, your team keeps entering documents by hand while the system processes the same documents. Both results are compared before cutover.

#### How it works (technical detail for the CTO)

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

#### About devx

devx is a technology consultancy for generative AI. We have delivered AI projects for clients in banking, insurance, retail and logistics.

#### Next step

Reply to confirm you want to proceed. Sign the agreement by 20 January so that work starts in the first week of February.


## Proposal: C. New skill (this branch)

### Proposal: Automated shipping-document entry for Lumen Logistics

**To:** Mei Lin, Operations Director, Lumen Logistics (cc: Lumen CTO)
**From:** devx

#### Executive summary

Lumen's 14 data entry staff key in about 9,000 shipping documents a month. Each document takes 11 minutes, and about 4% contain errors. Data errors cost Lumen about SGD (Singapore dollars) 38,000 in demurrage and penalties last quarter.

devx proposes a pipeline that reads each document, checks the fields, and sends clean data to your transport management system (TMS). A person reviews only the documents that fail a check. On 600 of your historical documents, the pipeline read 96.5% of fields correctly. It passed 71% of documents with no human review.

| Item | Value |
|---|---|
| Duration | 12 weeks, 3 phases |
| Price | SGD 148,000 |
| Running cost after go-live | About SGD 2,100 a month at current volume |
| Start | First week of February, if Lumen signs by 20 January |

#### Your current process

| Measure | Today |
|---|---|
| Documents a month | About 9,000 (bills of lading, commercial invoices, customs declarations) |
| Staff who key in fields to the TMS | 14 |
| Time for each document | 11 minutes on average |
| Error rate | About 4% |
| Cost of customs delays from data errors | About SGD 38,000 last quarter |

#### Proposed solution and how it works

The pipeline has four steps:

1. **OCR** (optical character recognition) turns each scanned document into text.
2. A **large language model** extracts the key fields from the text.
3. **Rules and reference data** validate each field.
4. The pipeline pushes validated data into the TMS through its existing API.

If the model has low confidence in a field, or a validation rule fails, the document goes to a person on a review screen. The person corrects it, and then the data goes to the TMS.

##### Proof of concept results

| Measure | Result |
|---|---|
| Test set | 600 of Lumen's historical documents, run in October |
| Field-level accuracy | 96.5% |
| Documents with no human review | 71% |

**Limit:** the test used historical documents only. Accuracy on live documents may differ, especially on handwritten customs forms. The Phase 3 parallel run tests live accuracy.

##### Open technical points for Lumen's CTO

These points are not yet fixed. We propose to agree them with Lumen's technical team in week 1:

- Which model, and where Lumen's documents are processed and stored.
- The confidence threshold that sends a document to review.
- The TMS API sandbox: who provides it, and its limits.

#### Scope and timeline

| Phase | Weeks | Scope | Price (SGD) |
|---|---|---|---|
| 1 | 1–4 | Bills of lading and commercial invoices | 52,000 |
| 2 | 5–8 | Customs declarations and the review screen | 48,000 |
| 3 | 9–12 | Parallel run: the pipeline runs beside the manual team. Then cutover. | 48,000 |
| Total | 12 | | 148,000 |

A named Lumen operations lead signs off each phase.

#### Investment and expected benefit

- **Project price:** SGD 148,000 (52,000 + 48,000 + 48,000).
- **Running cost after go-live:** about SGD 2,100 a month for cloud and model usage, at current volume.
- **Effort saved:** we estimate manual data entry effort falls by about 60%.
- **Condition:** this depends on the live rate of documents that need no review. The proof of concept rate was 71%.

#### Team and relevant experience

devx is a generative AI consultancy. We have delivered AI projects for clients in banking, insurance, retail and logistics.

#### What we need from Lumen

| Who | What | By when |
|---|---|---|
| Mei Lin | Sign the agreement | 20 January |
| Lumen (owner to name) | Provide the TMS API sandbox | Start of week 1 |
| Mei Lin | Name the operations lead who signs off each phase | Before week 1 (proposed) |

If Lumen signs by 20 January, work starts in the first week of February.


---

# Design doc (Google design doc order: context and scope first, open questions and approvals at the end)


## Design: A. Source, no skill

### Design Document: Caching Layer for the Briefing Service

#### 1. Overview

This document describes the proposed design for introducing a caching layer into the Briefing Service. The Briefing Service is responsible for generating the pre-meeting briefings that relationship managers use. It is a Python FastAPI service that calls the data warehouse for customer data and then calls an LLM to generate the briefing text. This document will go through the background, the requirements, the options we considered, the proposed design, and the risks.

#### 2. Background

Over the last month, we have observed that the Briefing Service has experienced increasing latency and cost. The p95 latency of a briefing request is currently 14.2 seconds, and our LLM spend in November was USD 1,850 against a budget of USD 1,200. Analysis of the request logs shows that 38% of briefing requests are for a customer who already had a briefing generated in the previous 24 hours, and the underlying data had not changed in 91% of those cases. This suggests there is a significant opportunity for caching.

#### 3. Requirements

The caching layer should reduce latency and cost while ensuring that RMs never see stale data. Specifically, a cached briefing must be invalidated when the customer's holdings or transactions change. The solution should also not require any changes to the data warehouse, as the data warehouse team has said they cannot take on new work before March.

#### 4. Options Considered

We looked at three options. Option A is an in-memory cache in each service instance. This is simple but the service runs on 4 instances, so the hit rate would be lower and memory would be duplicated. Option B is a shared Redis cache keyed on customer ID plus a hash of the input data. This gives a shared hit rate and handles invalidation naturally because any change in the input data changes the hash. Option C is to precompute briefings overnight for all customers with meetings the next day. This could give the best latency, but meeting calendars are only 60% complete in the CRM, so it would miss many requests, and it would generate briefings that are never used.

#### 5. Proposed Design

We propose Option B. On each request, the service fetches the customer data from the warehouse as it does today (this takes about 1.1 seconds), computes a SHA-256 hash of the normalized input, and looks up the key customer_id:hash in Redis. On a hit, it returns the cached briefing. On a miss, it calls the LLM, stores the result with a TTL of 24 hours, and returns it. Because the key includes the hash of the input data, stale data cannot be served. We estimate the hit rate at about 35% (38% repeat requests times 91% unchanged data). Based on that, LLM cost would fall by about 35% to roughly USD 1,200 per month, and p95 latency for cache hits would be about 1.3 seconds. Misses keep the current latency. We will use the existing Redis cluster that the notifications team runs, which has spare capacity; we need their approval, and Wei from that team has said informally that it should be fine.

#### 6. Risks

There is a risk that the hit rate is lower than estimated if RMs' usage patterns change. There is also a risk around the shared Redis cluster: if the notifications team needs the capacity, we may need our own cluster, which would cost about USD 180 per month. Prompt changes would also invalidate the cache, which is acceptable. Finally, the cached briefings contain customer financial data, so the Redis cluster must meet the bank's data-at-rest encryption standard; we have not yet confirmed this with the security team.

#### 7. Next Steps

We would like reviewers to approve Option B. We also need the security team to confirm whether the shared Redis cluster meets the encryption standard, and the notifications team to formally approve use of their cluster. We aim to start implementation on 6 January.


## Design: B. Old skill (main)

### Briefing Service cache: approve a shared Redis cache, after the security check

**For:** the engineering manager (approves), the tech lead (builds), the bank security team (checks data protection).

#### Decision needed

Approve Option B: a shared Redis cache for briefings. Redis is an in-memory data store. Implementation starts on 6 January if you approve and the two checks below pass.

The Briefing Service writes the pre-meeting briefings that relationship managers (RMs) use. It costs too much and is slow. In November the LLM (large language model) spend was USD 1,850 against a budget of USD 1,200. The p95 latency (95% of requests finish faster than this) is 14.2 seconds.

The request logs show that 38% of requests are for a customer who had a briefing in the previous 24 hours. In 91% of those cases the data had not changed. The cache serves these requests without a new LLM call.

| | Today | With the cache (our estimate) |
|---|---|---|
| Share of requests served from cache | 0% | about 35% (38% x 91%) |
| LLM cost per month | USD 1,850 (November) | about USD 1,200 |
| Latency of a request served from cache | 14.2 s (p95) | about 1.3 s |
| Latency of a request not served from cache | 14.2 s (p95) | unchanged |

**Limits you must know:**

- The cost estimate lands on the budget with no margin. A lower hit rate means we stay over budget.
- About 65% of requests still call the LLM. We infer that the overall p95 stays close to 14.2 seconds. We did not measure this.
- The design stores customer financial data in Redis. We have not confirmed that the cluster meets the bank's data-at-rest encryption standard. Implementation does not start before the security team confirms this.

#### What we need from you

| Who | What | When |
|---|---|---|
| Engineering manager | Approve Option B | Before 6 January (date to agree) |
| Security team | Confirm the shared Redis cluster meets the data-at-rest encryption standard, and answer the questions in "Data protection" | Before 6 January (date to agree) |
| Notifications team (owns the Redis cluster) | Approve our use of the cluster in writing. Wei said informally that it should be fine. | Before 6 January (date to agree) |

#### Why Option B

The data warehouse team cannot take new work before March. So the solution must not change the warehouse. A cached briefing must also be invalid when the customer's holdings or transactions change.

| Option | Result | Reason |
|---|---|---|
| A. In-memory cache in each instance | Rejected | The service runs on 4 instances. Each instance has its own cache. The hit rate is lower and memory is duplicated. |
| **B. Shared Redis cache, keyed on customer ID and a hash of the input data** | **Proposed** | All instances share one hit rate. Any change in the input data changes the hash, so invalidation is automatic. |
| C. Precompute briefings overnight for customers with meetings the next day | Rejected | Meeting calendars in the CRM (customer relationship management system) are only 60% complete, so many requests are missed. It also generates briefings nobody uses. |

Option C could give the best latency. We rejected it because of the calendar gap.

#### How it works (technical detail)

For each request, the service does these steps:

1. Fetch the customer data from the warehouse, as it does today (about 1.1 seconds).
2. Normalize the input and compute its SHA-256 hash (a fixed-length fingerprint of the data).
3. Look up the key `customer_id:hash` in Redis.
4. On a hit, return the cached briefing.
5. On a miss, call the LLM, store the briefing with a TTL (time to live) of 24 hours, and return it.

The key holds a hash of the input. When holdings or transactions change, the hash changes and the lookup misses. The service cannot return a briefing built from old data. No change to the warehouse is needed.

The cache uses the existing Redis cluster of the notifications team. They have spare capacity.

**Open point on prompt changes.** The earlier draft of this design says a prompt change also invalidates the cache. With the key above, it does not. The key holds only the customer ID and the input hash. After a prompt change, the cache would serve briefings from the old prompt for up to 24 hours. The tech lead must choose: add a prompt version to the key (our suggestion), or accept the delay.

#### Data protection (for the security team)

| Question | Answer from the design |
|---|---|
| What is stored in Redis? | The generated briefing text. It contains customer financial data. |
| What is the key? | `customer_id:hash`. It holds the customer ID. |
| How long is data kept? | 24 hours (TTL). |
| Who else uses the cluster? | The notifications team. |
| Does the cluster meet the bank's data-at-rest encryption standard? | **Not confirmed.** This is the main open item. |

The design does not answer the questions below. We ask them because the data is financial:

- Is traffic between the service and Redis encrypted in transit?
- Who can read our keys and values? Can the notifications team, or other users of the cluster, read them?
- Does the cluster write snapshots or backups to disk? Would they keep briefings longer than 24 hours?
- Can we delete the briefings of one customer on request?

If the shared cluster does not meet the standard, we need our own cluster.

#### Risks

| Risk | Effect | What we do |
|---|---|---|
| The hit rate is below 35%, for example if RM usage changes | Less cost saved. Spend stays above budget. | Measure the hit rate after release. |
| The notifications team needs the capacity | We need our own Redis cluster, about USD 180 per month. | Agree a capacity limit with them in writing. |
| The shared cluster fails the encryption standard | We need our own cluster, or the design changes. | Get the security answer before implementation. |
| Prompt change does not invalidate the cache | RMs see briefings from the old prompt for up to 24 hours. | Decide on the key (see "Open point on prompt changes"). |

An own cluster would cut the monthly saving of about USD 650 to about USD 470. We calculated this from the figures above.


## Design: C. New skill (this branch)

### Design Document: Caching Layer for the Briefing Service

#### 1. Context and scope

The Briefing Service writes the pre-meeting briefings that relationship managers (RMs) read. It is a Python FastAPI service. For each request it reads customer data from the data warehouse and then calls an LLM (large language model) to write the briefing text.

The service now costs too much and runs too slowly:

| Measure | Now | Target |
|---|---|---|
| p95 latency of a briefing request (95% of requests are faster) | 14.2 s | not set |
| LLM spend, November | USD 1,850 | USD 1,200 a month (budget) |

The request logs show a way to save both. 38% of briefing requests are for a customer who already had a briefing in the previous 24 hours. In 91% of those cases the customer data had not changed.

This document covers one change: a cache for finished briefings. It does not change the data warehouse.

#### 2. Goals and non-goals

**Goals**

1. Cut LLM spend to the USD 1,200 monthly budget.
2. Never show an RM a briefing built from old data. When a customer's holdings or transactions change, the cache must not return the old briefing.
3. Keep customer financial data in the cache at the bank's data-at-rest encryption standard.

**Constraint:** make no change to the data warehouse. The warehouse team cannot take new work before March.

**Non-goals:** lower the p95 latency of requests that miss the cache (see section 5); generate briefings before they are asked for.

#### 3. Proposed design: shared Redis cache keyed on the input data (Option B)

On each request, the service does these steps:

1. Fetch the customer data from the warehouse, as it does today. This takes about 1.1 s.
2. Normalize the data and compute its SHA-256 hash (a fixed-length fingerprint of the data).
3. Look up the key `customer_id:hash` in Redis.
4. On a hit, return the cached briefing.
5. On a miss, call the LLM, store the briefing with a TTL (time to live) of 24 hours, and return it.

The key holds a hash of the input data. If a holding or transaction changes, the hash changes and the lookup misses. The service cannot return a briefing built from old data. The source notes say a prompt change would also invalidate the cache and that this is acceptable.

The key above does not include a prompt version, so old entries would live until the 24-hour TTL ends. Open question 4 asks the team to settle this.

We will use the existing Redis cluster that the notifications team runs. It has spare capacity.

**Expected results**

| Item | Estimate | Basis |
|---|---|---|
| Hit rate | about 35% | 38% repeat requests x 91% unchanged data = 34.6% |
| LLM cost | about USD 1,200 a month, 35% less | USD 1,850 x 0.65 = USD 1,203 |
| p95 latency of a hit | about 1.3 s | includes the warehouse fetch of about 1.1 s |
| Latency of a miss | unchanged | same path as today |

These are estimates from the log analysis. We have not tested them in production.

#### 4. Alternatives considered

| Option | Why it lost |
|---|---|
| A. In-memory cache in each service instance | The service runs on 4 instances. Each instance has its own cache, so the hit rate is lower and the same briefings are stored 4 times. |
| C. Precompute briefings overnight for customers with a meeting the next day | Meeting calendars are only 60% complete in the CRM (the customer records system). Option C would miss many requests and would write briefings that nobody uses. |
| **B. Shared Redis cache (chosen)** | One hit rate for all 4 instances. The hash key handles invalidation without extra code. |

#### 5. Trade-offs and risks

- **Overall p95 will stay near 14.2 s.** About 65% of requests still miss the cache and keep today's latency.
  Only hits are fast. This is our reading of the numbers. A lower overall p95 needs a different change.
- **The cost target has no margin.** The estimate and the budget are both about USD 1,200.
  If the hit rate falls below 35%, spend stays over budget. The hit rate may fall if RM usage patterns change.
- **The shared cluster may not stay available.** If the notifications team needs the capacity, we need our own cluster.
  It costs about USD 180 a month. The USD 1,200 estimate does not include this cost.

#### 6. Security

The cache holds customer financial data. This section is for the bank security team.

| Item | Status |
|---|---|
| Data stored | Finished briefings, which contain customer financial data, for 24 hours (TTL) |
| Encryption at rest | **Not confirmed.** The cluster must meet the bank's data-at-rest encryption standard. We have not asked the security team yet. |
| Encryption in transit, access control and who else can read the cluster | Not covered in our sources. The shared cluster serves the notifications team too. We ask the security team to say what it requires. |

If the shared cluster does not meet the standard, we use our own cluster (USD 180 a month, see section 5).

#### 7. Open questions and approvals

We start implementation on **6 January**. We need these answers before that date.

| # | What we need | From | By |
|---|---|---|---|
| 1 | Approve Option B | Engineering manager and tech lead | before 6 January (proposed) |
| 2 | Confirm that the shared Redis cluster meets the data-at-rest encryption standard, and state any other requirement | Bank security team | before 6 January (proposed) |
| 3 | Approve use of the notifications team's Redis cluster, in writing | Notifications team. Wei said informally that it should be fine. | before 6 January (proposed) |
| 4 | Decide whether the cache key includes a prompt version, so that a prompt change invalidates old entries | Tech lead | before 6 January (proposed) |
