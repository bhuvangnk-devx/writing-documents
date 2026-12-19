# Before and after: four sample documents

Same source content, three versions of each: A is the source with no skill, B is an earlier skill baseline (`60d8092` on `main` for status, proposal and design; `5fb4294` for system design), and C is the final verified skill on this branch (`results/new/`). The system design section shows the Turn 1 outline, section headings and page 1 (`results/new/sysdesign.md` holds the full 2,272-word document).

The final skill measures the source with `doc_check.py`, proposes a lean outline and word budget from the type's flexible template, waits for confirmation, keeps critical caveats right beside the claims they qualify, checks full source coverage, and enforces the budget at the end. Only the status update leads with the status and the request; proposals, design docs and HLDs keep their standard industry order.

AI summary smoke test (model checks only, no human reader test): a fresh model summarizes each document, and a judge marks 7 must-keep facts KEPT, BLURRED or DROPPED (2 runs each = 14 checks per cell). Full numbers and edge-case tests are in `RESULTS.md`.

| Document | Words: source / before (`5fb4294`) / final | Page 1 words: source / before / final | Open summary kept (of 14): source / before / final | 3-bullet summary kept (of 14): source / before / final |
|---|---|---|---|---|
| Status update | 636 / 263 / **242** | 131 / 173 / **168** | 12 / 14 / 13 (0 dropped) | 10 / 10 / 10 |
| Proposal | 608 / 685 / **541** | 72 / 203 / **142** | 12 / 12 / 9 (0 dropped) | 8 / 6 / 6 |
| Design doc | 660 / 793 / **598** | 82 / 146 / **117** | 11 / 10 / 11 (0 dropped) | 9 / 8 / 10 |
| System design (HLD) | 2,173 / 3,328 / **2,272** | 371 / 443 / **304** | 5 / 6 / **8** | 1 / 2 / **4** |

All word counts come from `doc_check.py` (body words).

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

## Status: C. Final skill (this branch, 242 words)

### RM Assistant, Week 14 update: amber

**Subject:** RM Assistant Week 14: go-live at risk, escalation needed by 23 December

**Status: amber.** The Phase 2 go-live on 15 January is at risk. The production data warehouse service account is not created. It waits on a design review by Reza (infrastructure team). The team needs about three weeks of testing on production data. The account must exist by 23 December.

**Request:** Pak Hendra, please escalate the service account request to Reza's manager by 23 December.

#### Progress this week

- **Data:** the portfolio holdings connection is complete. We pull holdings for all 4,200 pilot customers.
- **Pilot:** we added 18 relationship managers (RMs) from Jakarta Selatan. The pilot now has 43 users.
- **Time saved:** reported meeting preparation time fell from 35 to 12 minutes. Only 21 of 43 RMs answered the survey.
- **Compliance:** OJK (Indonesian financial regulator) guidelines may treat product recommendations as financial advice. We agreed to add a disclaimer. Ibu Ratna's team will review recommendations before RMs see them in production.

#### Other risks and issues

- **Foreign currency transactions:** the transactions feed mostly works. Some foreign currency transactions display wrongly. The engineering team is investigating.
- **Cost of the AI model (LLM):** November cost about USD 1,850 against a USD 1,200 budget, because briefings are longer.
  We will test caching and shorter prompts. We expect to be within budget by January.

#### Next week

- Fix the foreign currency issue.
- Draft the compliance disclaimer text.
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

## Proposal: C. Final skill (this branch, 541 words)

### Proposal: AI document processing for Lumen Logistics

#### 1. Executive summary

Lumen's team keys in 9,000 shipping documents a month by hand. Data errors cost about SGD 38,000 last quarter. devx proposes an AI pipeline that reads the documents, checks them and sends them to your TMS (transport management system). A person reviews only the documents the pipeline doubts.

- **Price:** SGD 148,000 for 12 weeks. Running cost is about SGD 2,100 a month at current volumes.
- **Result we expect:** about 60% less manual data entry. This depends on the live straight-through rate (the share of documents that need no human review).
- **Proof:** on 600 historical documents, 96.5% of fields were correct and 71% passed all checks. Live results, especially for handwritten customs forms, may differ.
- **Decision needed:** Lumen signs the agreement by 20 January. Work then starts in the first week of February.

#### 2. Understanding of your need

Lumen processes about 9,000 shipping documents a month: bills of lading, commercial invoices and customs declarations. Today 14 data entry staff key the fields into the TMS by hand.

| Measure | Today |
|---|---|
| Time per document | 11 minutes (average) |
| Error rate | About 4% |
| Cost of customs delays from data errors, last quarter | About SGD 38,000 (demurrage and penalties) |

Demurrage is the fee a carrier charges when cargo waits too long. Mei Lin gave us this figure.

#### 3. Proposed solution

##### 3.1 What the pipeline does

1. It extracts the key fields from each incoming document.
2. It checks the fields against business rules and reference data.
3. It pushes valid data into your TMS through its existing API (application programming interface).
4. It sends a document to a human reviewer when the model has low confidence or a check fails.

##### 3.2 How it works (technical detail)

The pipeline combines three parts:

- **OCR** (optical character recognition) turns each scanned page into text.
- **A large language model (LLM)** extracts the fields from that text.
- **Rule-based validation** checks each field against your business rules and reference data.

The pipeline writes to the TMS only through its existing API. We need a sandbox copy of that API to build and test (section 5).

##### 3.3 Proof of concept and its limit

In October we ran the pipeline on 600 of your historical documents.

- Field-level accuracy was 96.5%.
- 71% of documents passed all checks without human review.

These results come from historical documents only. Live documents may score differently, especially handwritten customs forms.

#### 4. Phases, timeline and price

| Phase | Weeks | What we deliver | Price (SGD) |
|---|---|---|---|
| 1 | 1 to 4 | Bills of lading and commercial invoices | 52,000 |
| 2 | 5 to 8 | Customs declarations and the review screen | 48,000 |
| 3 | 9 to 12 | Parallel run (pipeline alongside the manual team), then cutover | 48,000 |
| **Total** | **12** | | **148,000** |

Running cost after go-live is estimated at SGD 2,100 a month for cloud and model usage, at current volumes. The 60% effort reduction is our estimate. It depends on the live straight-through rate.

#### 5. What we need from Lumen, and next steps

| What we need | From | By when |
|---|---|---|
| Signed agreement | Lumen | 20 January |
| TMS API sandbox | Lumen | Start of week 1 |
| Named operations lead to sign off each phase | Lumen | To agree with devx |

With a signed agreement by 20 January, we start in the first week of February.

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

## Design: C. Final skill (this branch, 598 words)

### Design: Caching layer for the Briefing Service

#### 1. Context and scope: p95 latency is 14.2 s and November LLM spend was USD 1,850 against a USD 1,200 budget

The Briefing Service generates the pre-meeting briefings that relationship managers (RMs) use. It is a Python FastAPI service. It reads customer data from the data warehouse. Then it calls a large language model (LLM) to write the briefing text.

The p95 latency (the time within which 95% of requests finish) is 14.2 seconds. The request logs of the last month show that 38% of requests are for a customer who had a briefing in the previous 24 hours. In 91% of those cases, the customer data had not changed.

#### 2. Goals and non-goals

**Goals**

- Reduce latency and LLM cost.
- Never show an RM stale data. A cached briefing must become invalid when the customer's holdings or transactions change.

**Non-goal**

- No change to the data warehouse. The warehouse team cannot take new work before March.

#### 3. The design: a shared Redis cache keyed on customer ID plus a hash of the input data (Option B)

##### 3.1 Request flow

1. The service fetches the customer data from the warehouse, as it does today. This takes about 1.1 seconds.
2. The service computes a SHA-256 hash of the normalized input.
3. The service looks up the key `customer_id:hash` in Redis.
4. On a hit, the service returns the cached briefing.
5. On a miss, the service calls the LLM, stores the result with a time to live (TTL) of 24 hours, and returns it.

Any change in the input data changes the hash. So the service cannot serve stale data.

##### 3.2 Expected effect (estimates from the logs, not measured results)

| Measure | Today | Expected |
|---|---|---|
| Hit rate | No cache | About 35% (38% repeat requests × 91% unchanged data) |
| LLM cost per month | USD 1,850 (November) | About USD 1,200 (about 35% lower) |
| p95 latency on a hit | 14.2 s | About 1.3 s |
| p95 latency on a miss | 14.2 s | Unchanged |

##### 3.3 Hosting

We will use the existing Redis cluster that the notifications team runs. It has spare capacity. We need their formal approval. Wei from that team said informally that it should be fine.

#### 4. Alternatives considered

| Option | Why it lost |
|---|---|
| A: in-memory cache in each instance | The service runs on 4 instances. The hit rate would be lower, and memory would be duplicated. |
| C: precompute briefings overnight for customers with meetings the next day | Meeting calendars are only 60% complete in the customer relationship management (CRM) system. It would miss many requests and build briefings that nobody uses. It could give the best latency. |

Option B gives a shared hit rate. It also handles invalidation by design.

#### 5. Security and risks: encryption at rest is not yet confirmed for customer financial data in Redis

**For the security team.** The cached briefings contain customer financial data. The Redis cluster must meet the bank's data-at-rest encryption standard. We have not confirmed this with the security team.

**Other risks**

- **Lower hit rate.** The rate may fall if RM usage patterns change.
- **Shared cluster.** If the notifications team needs the capacity back, we may need our own cluster. It would cost about USD 180 per month.
- **Prompt changes.** A prompt change invalidates the cache. We accept this.

#### 6. Decisions needed and next steps

| Who | What we need | By when |
|---|---|---|
| Reviewers (engineering manager, tech lead) | Approve Option B | To agree |
| Security team | Confirm whether the shared Redis cluster meets the encryption standard | To agree |
| Notifications team | Formally approve use of their Redis cluster | To agree |

Implementation starts on 6 January.

---

# System design from workshop notes (HLD template: 2,272 words vs 3,328 before)

Source: `samples/sysdesign.md`, 2,173 words of dense workshop notes for a merchant onboarding platform. Readers: the bank's Architecture Review Board (approves), Pak Yusuf's security team, and the delivery tech lead. Turn 1 measured the source, proposed an outline with a 2,400-word budget, and stopped; Turn 2 wrote the HLD at 2,272 words (304 words on page 1, with both the June 2027 VeriData contract expiry and the 28 February core banking API risk stated right beside the August 2027 pilot) and zero `doc_check.py` issues.

## System design: outline the final skill showed (turn 1)

The document is for the Architecture Review Board (ARB). After reading, the ARB approves the target architecture by 15 January 2027, so build starts on 1 February. Pak Yusuf's security team reviews the security section. The tech lead builds from the detail.

**Outline: Merchant Onboarding Platform system design (HLD)** (layered depth, for the ARB which approves, Pak Yusuf's security team which checks it against bank rules, and the tech lead who builds it; source: 2,173 words; budget: about 2,400 words in total, page 1 under 400, because the source is dense notes and the HLD ceiling is 5,000)

1. **Executive summary: approve Option B (new microservices on OpenShift) by 15 January 2027**: what the system does, the 9-day to under-2-day target, cost of USD 18,400 a month against the USD 20,000 cap, and the decisions needed. Two caveats sit beside the dates: the VeriData contract ends June 2027 with no owner for the renewal, and the core banking API date (28 February 2027) is on the critical path.
2. **Introduction and goals**
   - 2.1 **Scope and business drivers**: the paper process, 9 business days today, about 30% of merchants lost, and the volumes (1,100 a day now, 4,000 at peak). Phase 1 scope and the out-of-scope list.
   - 2.2 **Quality goals (one table)**: availability, p95 latency, throughput, RPO, RTO, retention and audit. The numbers appear only here.
3. **Functional requirements summary**: the ten capabilities, in one list.
4. **Constraints, assumptions and dependencies**
   - 4.1 **Constraints**: private OpenShift in Jakarta, OJK data residency including backups, Kong and ESB only, Entra ID with MFA, HSM and TLS 1.2, pen test, stack, USD 20,000 cap.
   - 4.2 **Assumptions**: five items, including Android 12 tablets and the 50 requests a second VeriData limit.
   - 4.3 **Dependencies**: a table of what we need, who owns it and the date (core banking, VeriData, MMS 7.2, IAM, network).
5. **Solution strategy and alternatives considered**: Options A, B and C with the reason each lost or won (USD 410,000 and 9 months; OJK residency). Camunda against Temporal, and why.
6. **Architecture overview**
   - 6.1 **Building blocks**: channels, orchestrator, domain services, Kafka events, data stores. This is for the tech lead.
   - 6.2 **Key flows**: the happy path (under 15 minutes of system time), the core banking night window with retry at 05:00, and the 3-retry failure path.
7. **Security and compliance (for Pak Yusuf's team)**: data classification under the PDP Law, encryption with HSM keys, document access rules, RM tablet storage (wipe after sync or 72 hours), identity, and the STRIDE draft status with its two open items (offline storage and the merchant OTP flow).
8. **Infrastructure, reliability and cost**: production and DR set-up, the Batam or Surabaya choice and its effect on RPO, and a cost table with exclusions and the non-production USD 6,200.
9. **Risks**: six risks with owners where the source gives them. These are not scored.
10. **Implementation and timeline**: ARB gate, build increments, pen test in May, SIT, UAT, pilot from August 2027, and the March steering committee demo.
11. **Open questions and decisions needed**: the ARB decides the DR site. The owner of the VeriData renewal is open. Also open: CDN or bank web servers for the web form, iOS in phase 1, and whether OCR fields keep for 10 years.

Appendix: none. There is no glossary, because inline definitions are enough.

I left out the naming note ("MOP" and "Merchant Go"). I also left out the GenAI OCR idea, which is parked. I will mention the Camunda pattern reuse in section 5 only if it fits there. The source gives no risk scores, so section 9 has no likelihood or impact columns.

I assumed the ARB wants proof that the options were compared fairly, and that Pak Yusuf's team wants the unresolved security items stated plainly. I also assumed the tech lead reads sections 4 to 8 closely.

Is this good enough for you? Tell me what to add, drop or move.

## System design: section headings, before (`5fb4294`) and final

Before: 13 top-level sections, 3,328 words. Final: 11 top-level sections, 2,272 words.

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

- 1. Executive summary
- 2. Introduction and goals
  - 2.1 Scope and business drivers
  - 2.2 Quality goals
- 3. Functional requirements summary
- 4. Constraints, assumptions and dependencies
  - 4.1 Constraints
  - 4.2 Assumptions
  - 4.3 Dependencies
- 5. Solution strategy and alternatives considered
- 6. Architecture overview
  - 6.1 Building blocks
  - 6.2 Key flows
- 7. Security and compliance
- 8. Infrastructure, reliability and cost
- 9. Risks
- 10. Implementation and timeline (indicative)
- 11. Open questions and decisions needed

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

## System design: page 1, final (304 words)

### Merchant Onboarding Platform: system design

For the Architecture Review Board (ARB), the security team (Pak Yusuf) and the delivery tech lead. Status: working draft v0.7 for ARB review.

#### 1. Executive summary

Bank Nusantara's SME banking unit needs a digital onboarding platform for merchants who want a QRIS (national QR payment) acquiring account and a business current account. Today the process is mostly paper and takes 9 business days on average. The business target is under 2 business days for straightforward cases. The SME unit estimates it loses about 30% of merchants who start the process.

The solution team chose Option B: new microservices on the bank's private OpenShift platform, with a Camunda 8 workflow engine. Section 5 explains why Options A and C lost.

| Item | Value |
|---|---|
| Production running cost | About USD 18,400 a month, under the USD 20,000 cap (section 8) |
| Non-production cost | About USD 6,200 a month, on the project budget |
| Build start | 1 February 2027 |
| Pilot | August 2027, in Jakarta and Surabaya; full rollout depends on pilot results |

**Decisions needed from the ARB:**

1. Approve the target architecture by the ARB review on 15 January 2027, so build can start on 1 February.
2. Choose the disaster recovery (DR) site, Batam or Surabaya, with the bank's infrastructure team. The choice sets the replication design and the recovery point.

**Two risks can break these dates and targets:**

- Core banking must expose a customer-create and account-open API on Kong (the bank's API gateway). Rina Wijaya committed to 28 February 2027. Without it, system integration testing (SIT) slips.
- The VeriData contract ends in June 2027. Procurement has not started a renewal, and the owner is unclear: procurement says it is the SME unit's call.
- If the contract lapses, eKYC (electronic identity check) stops. Every application then goes to manual review, and the 2-day target fails.
