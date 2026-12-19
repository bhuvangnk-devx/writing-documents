# Before and after: four sample documents

Same source content, three versions of each: A is the source with no skill, B is the old skill (main, 60d8092), C is the new skill (this branch, final). The status, proposal and design C versions are from the final run. The system design sample shows outlines and page 1 only, because each version is about 3,300 to 3,700 words.

The new skill keeps the standard structure of each type and starts every outline from the type's template. The agent shows the outline, and the user confirms it before the draft. Only the status update leads with the status and the request.

AI summary test: a fresh model summarizes the document, and a judge checks 7 must-keep facts. 2 runs each, so the score is out of 14. "Open" asks "What was this doc about?". "3 bullets" asks for 3 one-line bullets. The final run compares the source, the skill before this round of changes (5fb4294) and the final branch. Full numbers are in `RESULTS.md`.

| Document | Words: source / before / final | Open summary: source / before / final | 3-bullet summary: source / before / final |
|---|---|---|---|
| Status update | 636 / 263 / 245 | 12 / 14 / 14 | 10 / 10 / 10 |
| Proposal | 608 / 685 / 690 | 12 / 12 / 12 | 8 / 6 / 6 |
| Design doc | 660 / 793 / 824 | 11 / 10 / 12 | 9 / 8 / 7 |
| System design (large source) | 2,173 / 3,328 / 3,725 | 5 / 6 / 8 | 1 / 2 / 4 |

Word counts come from `doc_check.py` (body words), the counter the skill uses for its length limits.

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

### RM Assistant, Week 14: amber, 15 January go-live at risk

**To:** Pak Hendra, Northwind Bank project team
**From:** Arjun
**Date:** 19 December 2026

**Status: amber.** The Phase 2 go-live on 15 January is at risk. The production data warehouse service account does not exist yet. It waits on a design review by Reza (infrastructure team). We need it by 23 December, because testing on production data takes about 3 weeks.

#### Decisions and help needed

- **Pak Hendra:** escalate the service account request to Reza's manager by 23 December.
- **Ibu Ratna's team:** review product recommendations before relationship managers (RMs) see them in production. Review date to agree.

#### Progress this week

- Holdings for all 4,200 pilot customers now load from the data warehouse.
- 18 RMs from Jakarta Selatan joined. The pilot has 43 RMs.
- Survey: average meeting preparation time fell from 35 to 12 minutes. Only 21 of 43 RMs answered.
- Compliance fears recommendations may count as financial advice under OJK (Indonesian financial regulator) guidelines. We will add a disclaimer.

#### Risks and issues

- **Service account** (owner: Reza): see the top of this update.
- **Foreign currency transactions** show wrongly in the transactions feed. Engineering is fixing it. No fix date yet.
- **AI model cost:** USD 1,850 in November against a USD 1,200 budget, because briefings are longer. Caching and shorter prompts should bring it within budget by January.

#### Next week

- Fix the foreign currency issue.
- Follow up on the service account.
- Draft the disclaimer text.
- Share updated cost projections.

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

### Proposal: AI document processing for Lumen Logistics

#### Executive summary

Lumen's 14 data entry staff key in about 9,000 shipping documents a month. About 4% of them contain errors. Customs delays from data errors cost Lumen about SGD 38,000 last quarter.

devx proposes an AI pipeline that reads the documents, checks them and sends valid data to your TMS (transport management system). A person reviews only the documents the pipeline cannot validate. In a proof of concept, 71% of documents needed no human review.

The price is SGD 148,000 for 12 weeks. Running cost after go-live is about SGD 2,100 a month. One limit can change the result: the proof of concept used historical documents only. Live accuracy, especially on handwritten customs forms, may differ.

To start in the first week of February, devx needs a signed agreement by 20 January.

#### Understanding of your need

Lumen processes about 9,000 shipping documents a month: bills of lading, commercial invoices and customs declarations. Today the process looks like this:

| Item | Today |
|---|---|
| Staff who key in fields to the TMS | 14 |
| Time for each document | 11 minutes on average |
| Error rate | About 4% |
| Cost of customs delays from data errors, last quarter | About SGD 38,000 (demurrage and penalties, as Mei Lin told us) |

Errors cause customs delays and rework.

#### Proposed solution

The pipeline reads each incoming document, extracts the key fields, checks them and pushes the valid data into your TMS. It uses the existing TMS API.

##### Approach and method (technical detail)

Each document goes through four steps:

1. **OCR** (optical character recognition) turns the document image into text.
2. **A large language model** extracts the key fields from the text.
3. **Rule-based validation** checks the fields against your business rules and reference data.
4. **TMS API push** sends the validated data to your TMS.

The pipeline sends a document to a human reviewer when the model has low confidence or a validation rule fails. The reviewer uses a simple review screen.

##### Proof of concept result

In October, devx ran the pipeline on 600 of your historical documents:

| Measure | Result |
|---|---|
| Field-level accuracy | 96.5% |
| Documents that passed all checks with no human review | 71% |

This was a test on historical documents. It is not a result on live documents. Accuracy on live documents, especially handwritten customs forms, may differ. Phase 3 measures it (see the plan below).

#### Scope and deliverables

devx delivers:

- Automatic extraction and validation for bills of lading and commercial invoices (Phase 1).
- The same for customs declarations, and the human review screen (Phase 2).
- A parallel run next to your manual team, then cutover (Phase 3).

This proposal covers these three document types only.

#### Plan and timeline

The project takes 12 weeks in three phases. A named Lumen operations lead signs off each phase.

| Phase | Weeks | What devx delivers |
|---|---|---|
| 1 | 1–4 | Bills of lading and commercial invoices |
| 2 | 5–8 | Customs declarations and the review screen |
| 3 | 9–12 | Parallel run with the manual team, then cutover |

#### Pricing

| Item | Price (SGD) |
|---|---|
| Phase 1 | 52,000 |
| Phase 2 | 48,000 |
| Phase 3 | 48,000 |
| **Total, 12 weeks** | **148,000** |

Running cost after go-live is about SGD 2,100 a month for cloud and model usage at current volumes.

devx estimates the solution can reduce manual data entry effort by about 60%. This depends on the live straight-through rate (the share of documents that need no human review). The proof of concept gave 71% on historical documents.

#### Assumptions and dependencies

The dates depend on two items from Lumen:

- A TMS API sandbox, ready by the start of week 1.
- One named operations lead, who signs off each phase.

#### Risks

**Live accuracy may be lower than the proof of concept.** The proof of concept used historical documents. Handwritten customs forms are the main concern. Phase 3 runs the pipeline next to the manual team before cutover, so Lumen sees live results first. A lower live straight-through rate lowers the 60% effort reduction.

#### Next steps

| Who | What | By when |
|---|---|---|
| Mei Lin (Lumen) | Sign the agreement | 20 January |
| Lumen | Give the TMS API sandbox | Start of week 1 (first week of February) |
| Lumen | Name the operations lead | Before week 1 (proposed) |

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

### Design: shared Redis cache for the Briefing Service

**For:** the engineering manager (approves), the tech lead (checks the design), the bank security team (confirms encryption and access).

#### 1. Context and scope: 14.2 s p95 latency and USD 1,850 LLM spend against a USD 1,200 budget

The Briefing Service writes the pre-meeting briefings that relationship managers (RMs) use. It is a Python FastAPI service. It reads customer data from the data warehouse and then calls an LLM (large language model) to write the briefing text.

The service has two problems:

- **Latency:** the p95 latency (the time within which 95% of requests finish) is 14.2 s.
- **Cost:** LLM spend in November was USD 1,850. The budget is USD 1,200.

The request logs show that 38% of briefing requests are for a customer who already had a briefing in the previous 24 hours. In 91% of those repeat requests, the customer data had not changed. We can serve those requests from a cache.

#### 2. Decisions needed

| # | Who | What | By when |
|---|---|---|---|
| 1 | Engineering manager | Approve Option B, the shared Redis cache (section 4). | Date to add |
| 2 | Security team | Confirm that the shared Redis cluster meets the bank's data-at-rest encryption standard. Define who can read the cache. | Date to add |
| 3 | Notifications team (Wei is the contact) | Formally approve use of their Redis cluster. Wei said informally that it should be fine. | Date to add |

We plan to start implementation on 6 January.

#### 3. Goals and non-goals

**Goals**

- Lower p95 latency and LLM cost for repeat requests.
- Never show an RM stale data. A cached briefing must be invalid when the customer's holdings or transactions change.

**Non-goal**

- Any change to the data warehouse. The data warehouse team cannot take new work before March.

#### 4. Design: a shared Redis cache keyed on customer ID plus a hash of the input data

**Request flow**

1. The service fetches the customer data from the warehouse, as it does today. This takes about 1.1 s.
2. The service computes a SHA-256 hash (a fixed-length fingerprint) of the normalized input data.
3. The service looks up the key `customer_id:hash` in Redis.
4. On a hit, the service returns the cached briefing.
5. On a miss, the service calls the LLM, stores the briefing in Redis with a TTL (time to live) of 24 hours, and returns it.

**Why stale data cannot be served.** The key contains the hash of the input data. If the holdings or transactions change, the hash changes, and the old entry is not found.

**Expected results (estimates, not measured)**

| Measure | Today | Expected |
|---|---|---|
| Hit rate | none | about 35% (38% repeat requests × 91% unchanged data) |
| LLM cost | USD 1,850 a month (November) | about USD 1,200 a month, a fall of about 35% |
| p95 latency on a hit | 14.2 s | about 1.3 s |
| p95 latency on a miss | 14.2 s | 14.2 s (no change) |

**Limits that can change the decision**

- The service still calls the warehouse on every request, so a hit cannot be faster than about 1.1 s.
- About 65% of requests are misses. We expect the overall p95 to stay close to 14.2 s. The 1.3 s figure applies to hits only.
- The expected cost of about USD 1,200 equals the budget. It leaves no margin.

**Where it runs.** We will use the existing Redis cluster of the notifications team. It has spare capacity.

#### 5. Alternatives considered

| Option | Why we did not choose it |
|---|---|
| A: in-memory cache in each service instance | The service runs on 4 instances. Each instance has its own cache, so the hit rate is lower and memory is duplicated. |
| C: precompute briefings overnight for customers with meetings the next day | CRM (customer relationship management system) meeting calendars are only 60% complete. Many requests would still miss. The job would also build briefings that no one uses. It could give the best latency. |

Option B (this design) gives one shared hit rate across the 4 instances. It handles invalidation through the hash.

#### 6. Security (for the security team)

- **What is stored:** the cached briefings contain customer financial data.
- **Encryption at rest:** the Redis cluster must meet the bank's data-at-rest encryption standard. We have not confirmed this with the security team.
- **Access:** the cluster is shared with the notifications team. Who can read the cached briefings is not yet defined. Security team: please state the access rule you require.

#### 7. Risks and trade-offs

| Risk | Effect | Handling |
|---|---|---|
| The hit rate is below 35% because RM usage patterns change. | Less saving in cost and latency. | Proposed: measure the hit rate after release. |
| The notifications team needs its capacity back. | We need our own Redis cluster at about USD 180 a month. With the USD 1,200 LLM estimate, the total is about USD 1,380 a month, above the USD 1,200 budget. | Proposed: decide on a cluster before release. Owner to add. |
| A prompt change makes all cached briefings invalid. | The hit rate drops until the cache refills. | We accept this. |


---

# System design from a large source (HLD template: core headings plus the ones the readers need)

Source: `samples/sysdesign.md`, 2,173 words of workshop notes for a merchant onboarding platform. Readers: the bank's Architecture Review Board (approves), the security team, the delivery tech lead. The test ran in two turns: turn 1 asked for the document, the agent showed an outline and stopped; turn 2 answered "Yes, that is good. Write it."

## System design: outline the new skill showed (turn 1)

**Who it is for and what they must do:** The ARB decides whether to approve the target architecture by 15 January 2027, so build can start on 1 February. Pak Yusuf's security team checks the security design. The delivery tech lead builds from it.

**Outline: Merchant Onboarding Platform (MOP) system design** (HLD for the ARB; layered depth, about 3,000 words in total, page 1 about 400 words)

Document control: version, status, authors, reviewers, approvers.

1. **Executive summary: approval requested by 15 January 2027**
   - What MOP does, the choice of Option B (new services on OpenShift with Camunda 8), and the target of under 2 business days against 9 today.
   - The key numbers (USD 18,400 a month against the USD 20,000 cap) and the three decisions the ARB must make.
2. **Introduction and goals**
   - 2.1 Purpose and scope: what is in phase 1. Out of scope: credit limits, core banking changes, QRIS switching, and migrating the 260,000 existing merchants.
   - 2.2 Business drivers: 9-day onboarding, roughly 30% of merchants lost, digital-bank competitors.
   - 2.3 Goals and non-goals.
   - 2.4 Readers and what each needs: ARB, security team, tech lead. This points each reader to their sections.
   - 2.5 Quality goals with measures: availability, p95 under 800 ms, 4,000 applications a day, RPO 15 minutes, RTO 4 hours.
3. **Requirements summary**
   - 3.1 Key capabilities, as a short table.
   - 3.2 Non-functional requirements with targets, including 10-year retention and audit logging.
4. **Constraints, assumptions and dependencies**
   - 4.1 Constraints: bank private OpenShift, OJK data residency, Kong and ESB only, Entra ID with MFA, HSM keys, Java 17 with Spring Boot, no Node.js in production, cost cap.
   - 4.2 Assumptions: each with an owner and what changes if it is false (for example VeriData rate limit, MMS 7.2 upgrade, pen test vendor in May).
   - 4.3 Dependencies: what we need, from whom, by when (core banking API by 28 February 2027, owner Rina Wijaya).
5. **Context and scope**
   - 5.1 System context diagram: merchants, RMs, back office, and the external systems.
   - 5.2 External interfaces table: system, direction, data, protocol, owner.
6. **Solution strategy and alternatives considered**
   - Why Option B. Why not Option A (USD 410,000, 9-month lead time, no mobile capture) or Option C (no Indonesian private-cloud hosting).
   - Why Camunda rather than Temporal.
7. **Architecture overview** (for the tech lead)
   - 7.1 Container view: channels, BFF, orchestrator, domain services, Kafka, data stores.
   - 7.2 Key flows: the happy path (low risk, under 15 minutes of system time) and the failure case (core banking available only 05:00 to 23:00, three retries, then a human task).
8. **Data architecture**: stores, data classification, 10-year retention, residency including backups.
9. **Integration and APIs**: Kong and ESB rules, events, idempotency, error handling and retries.
10. **Infrastructure and deployment**: Jakarta production, DR site (undecided), environments, reuse of the loan origination Camunda patterns.
11. **Cross-cutting concerns**
    - 11.1 Security (for Pak Yusuf's team): identity, encryption and keys, document access, offline tablet storage with 72-hour wipe, OTP flow, threat model status and open items.
    - 11.2 Privacy and compliance: PDP Law, POJK 11/2022.
    - 11.3 Reliability and disaster recovery: how the DR site choice affects RPO.
    - 11.4 Performance and scalability: peak load, the Kafka quota risk, the load test.
    - 11.5 Cost: the running cost table and non-production cost.
12. **Risks**: a table with ID, risk, likelihood, impact, mitigation and owner.
    - The source has not scored the risks. I will mark the likelihood and impact values as "proposed".
13. **Implementation and timeline**: build from 1 February, SIT in June, UAT in July, pen test in May, pilot in Jakarta and Surabaya from August 2027.
14. **Decisions and approvals needed**: each with an owner and a due date.
    - ARB: approve the target architecture and choose the DR site (Batam or Surabaya).
    - Who owns the VeriData renewal (contract ends June 2027).
    - Web form hosting: public CDN or the bank's own servers.
    - Whether OCR-extracted fields follow the 10-year retention rule.
    - Whether iOS is needed in phase 1.
15. **Glossary**: KYC, PEP, QRIS, BFF, RPO, RTO, and the others.
- **Appendix A**: capacity and cost calculation.
- **Appendix B**: assumptions and sources.

**What I will cut:** the 2023 failure story (one line only, as the reason for loose coupling and clear ownership), the stakeholder sentiment notes, the GenAI parking-lot item, the March demo, and the naming note.

**What I assumed about the readers:**
- The ARB wants evidence that the design meets the bank's own constraints and that the open items have owners.
- The security team is sceptical until it sees the threat model status and the offline-storage controls.
- The tech lead needs exact values.

**Gaps and conflicts in the source:**
- Nobody owns the DR choice or the VeriData renewal. I will list both as decisions, not pick an owner.
- The RPO of 15 minutes depends on the DR site, which is not chosen.
- The core banking API date (28 February) falls after build starts (1 February). I will flag it as a critical-path dependency.

Is this good enough for you? Tell me what to add, drop or move. I will draft after you confirm.

## System design: section headings, before (5fb4294) and final

Before: 13 top-level sections, 3,328 words. Final: 15 top-level sections and 1 appendix, 3,725 words.

Before:

- 1. Executive summary and decisions needed
- 2. Introduction and goals
  - 2.1 Purpose, scope and non-goals
  - 2.2 Business context
  - 2.3 Stakeholders and what each needs
  - 2.4 Quality goals
- 3. Constraints, assumptions and dependencies
  - 3.1 Constraints
  - 3.2 Assumptions
  - 3.3 Dependencies
- 4. Solution strategy: new microservices with a workflow engine
- 5. Architecture overview
  - 5.1 System context
  - 5.2 Container view (technical detail)
  - 5.3 Key flows
- 6. Data architecture
- 7. Infrastructure and cost
- 8. Security and compliance (for the security team)
- 9. Reliability, performance and capacity
- 10. Risks: VeriData renewal and the core banking API decide the 2-day target
- 11. Delivery plan (indicative)
- 12. Open questions and decisions needed
- 13. Glossary and references

Final:

- 1. Executive summary: ARB approval requested by 15 January 2027
- 2. Introduction and goals
  - 2.1 Purpose and scope
  - 2.2 Business drivers
  - 2.3 Goals and non-goals
  - 2.4 Readers and what each needs
  - 2.5 Quality goals
- 3. Requirements summary
  - 3.1 Key capabilities
  - 3.2 Non-functional requirements
- 4. Constraints, assumptions and dependencies
  - 4.1 Constraints
  - 4.2 Assumptions
  - 4.3 Dependencies
- 5. Context and scope
  - 5.1 Users and external systems
  - 5.2 External interfaces
- 6. Solution strategy and alternatives considered
- 7. Architecture overview
  - 7.1 Container view (technical detail)
  - 7.2 Key flows
- 8. Data architecture
- 9. Integration and APIs
- 10. Infrastructure and deployment
  - 10.1 Deployment view
  - 10.2 DR site decision
- 11. Cross-cutting concerns
  - 11.1 Security (for Pak Yusuf's team)
  - 11.2 Privacy and compliance
  - 11.3 Reliability and disaster recovery
  - 11.4 Performance and scalability
  - 11.5 Cost
- 12. Risks
- 13. Implementation and timeline
- 14. Decisions and approvals needed
- 15. Glossary
- Appendix A: Sources and handling of open items

## System design: page 1, before (5fb4294)

### Merchant Onboarding Platform (MOP): System Design for the Architecture Review Board

| | |
|---|---|
| Version and status | Draft for ARB review, based on working notes v0.7 |
| System names | "MOP" (bank, internal). "Merchant Go" (business). |
| Authors, reviewers, approvers | To add: names of the solution team and the ARB approvers |
| Review date | ARB meeting, 15 January 2027 |
| Change history | v0.7 working notes (4 workshops, 11 to 22 November) to this draft |

#### 1. Executive summary and decisions needed

MOP replaces the paper-based onboarding of merchants at the SME (small and medium enterprise) banking unit of Bank Nusantara. Today a merchant needs 9 business days from first visit to an active QRIS (the national QR payment standard) account and business current account. The target is under 2 business days for straightforward cases.

The design is a set of new Spring Boot microservices on the bank's private OpenShift platform in the Jakarta data centre. A self-managed Camunda 8 workflow engine controls each application. Kafka carries events between services. A low-risk application takes under 15 minutes of system time. A medium-risk application goes to a back-office queue, and the 2-day target allows for it.

| Item | Figure |
|---|---|
| Production running cost | About USD 18,400 a month, against a cap of USD 20,000 |
| Peak load | 4,000 applications a day, 120 concurrent users, 2x headroom |
| Availability | 99.5% in business hours (07:00 to 22:00 WIB, Western Indonesia Time), 99% otherwise |
| Recovery | RPO (recovery point objective) 15 minutes, RTO (recovery time objective) 4 hours. DR means disaster recovery. The RPO depends on the DR site (section 7). |

**We ask the ARB for the following.**

| # | Decision | Needed from | By |
|---|---|---|---|
| 1 | Approve the target architecture (Option B, section 4) so build starts on 1 February 2027 | ARB | 15 January 2027 |
| 2 | Choose the disaster recovery (DR) site: Batam or Surabaya | ARB and the bank's infrastructure team | 15 January 2027 |
| 3 | Decide where the merchant web form runs: public CDN (needs a separate public cloud approval) or the bank's own web servers | ARB and the bank's security team | Date to set by ARB |
| 4 | Name the bank owner of the VeriData contract renewal. The contract ends in June 2027. | SME unit and procurement (each says the other owns it) | Date to set by ARB |

**Limits that can change the decision:**

- The core banking team must expose an account API on Kong (the bank's API gateway) by 28 February 2027. Without it, system integration testing (SIT) slips.
- If the VeriData eKYC (electronic know-your-customer) contract lapses in June 2027, every application goes to manual review. The 2-day target then fails.
- The threat model is a draft. Two items are open: offline storage on tablets and the merchant OTP (one-time password) flow.

## System design: page 1, final

### Merchant Onboarding Platform (MOP): System Design for the Architecture Review Board

| | |
|---|---|
| Version and status | Draft for ARB review on 15 January 2027 |
| Authors | MOP solution team |
| Approvers | Architecture Review Board (ARB) |
| Other reviewers | Pak Yusuf's security team; delivery tech lead |
| Source | Architecture workshops 1 to 4 (11 to 22 November), sizing sheet v3 |

#### 1. Executive summary: ARB approval requested by 15 January 2027

MOP is a new platform for the small and medium enterprise (SME) banking unit of Bank Nusantara. A relationship manager (RM) or a merchant submits an application. MOP checks identity and risk, opens the customer account and the merchant record, and tells the merchant. Today this takes 9 business days. The target is under 2 business days for straightforward cases.

The design is a set of Spring Boot services on the bank's private OpenShift platform in the Jakarta data centre. Camunda 8 runs the onboarding workflow. Kafka carries events. All customer data stays in Indonesia.

| Item | Value |
|---|---|
| Time to an active account | 9 business days today; under 2 business days target |
| Peak load | 4,000 applications a day; 120 concurrent users |
| Production running cost | USD 18,400 a month; the cap is USD 20,000 |
| Availability | 99.5% from 07:00 to 22:00 WIB; 99% otherwise |
| Recovery | RPO 15 minutes; RTO 4 hours |

**We ask the ARB for three things:**

1. Approve the target architecture on 15 January 2027, so build starts on 1 February 2027.
2. Choose the disaster recovery (DR) site: Batam or Surabaya. The RPO of 15 minutes depends on this choice (section 10.2).
3. Name an owner for the VeriData renewal (SME unit or procurement). The contract ends in June 2027 (section 12).

**Limit that can change the decision:** the core banking API on Kong is due on 28 February 2027. Build starts four weeks earlier. If the API is late, system integration test (SIT) in June slips (section 4.3).
