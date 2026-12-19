# Design: Caching layer for the Briefing Service

| | |
|---|---|
| Status | For review |
| Readers | Engineering manager (approves), tech lead, bank security team |
| Decision needed | Approve Option B, a shared Redis cache (section 7) |

## 1. Context and scope: briefings take 14.2 s at p95 and cost USD 1,850 a month

The Briefing Service creates the pre-meeting briefings that relationship managers (RMs) use. It is a Python FastAPI service. For each request it reads customer data from the data warehouse, then calls a large language model (LLM) to write the briefing text.

Two numbers show the problem:

- The p95 latency of a briefing request is 14.2 s. (p95 means 95% of requests are faster than this.)
- November LLM spend was USD 1,850. The budget is USD 1,200 a month.

The request logs show a way to fix this:

- 38% of requests are for a customer who had a briefing in the previous 24 hours.
- In 91% of those repeat requests, the customer data had not changed.

This document covers a cache for finished briefings. It does not cover changes to the data warehouse.

## 2. Goals and non-goals

**Goals**

- RMs never see stale data. A cached briefing must become invalid when the customer's holdings or transactions change.
- LLM cost returns to about USD 1,200 a month.
- Cache hits are faster than today.

**Non-goal**

- No change to the data warehouse. The warehouse team cannot take new work before March.

### 2.1 How we measure it

- p95 latency of briefing requests, split into hits and misses.
- Monthly LLM spend.
- Cache hit rate, compared with the 35% estimate in section 3.

## 3. The design: a shared Redis cache keyed on customer ID plus a hash of the input data

Redis is an in-memory data store. All 4 service instances share one Redis cache.

**Request flow**

1. The service reads the customer data from the warehouse, as it does today. This takes about 1.1 s.
2. The service normalizes the data and computes a SHA-256 hash of it. (A hash is a fixed-length fingerprint of the data.)
3. The service looks up the key `customer_id:hash` in Redis.
4. On a **hit**, the service returns the cached briefing.
5. On a **miss**, the service calls the LLM, stores the briefing with a time to live (TTL) of 24 hours, and returns it.

**Why stale data cannot be served.** The key includes the hash of the input data. Any change in the data gives a new hash, so the old entry is never found. This needs no change to the warehouse.

**Expected results.** These are estimates from the request logs. We have not measured them.

| Measure | Today | With the cache |
|---|---|---|
| Hit rate | none | about 35% (38% repeat requests × 91% unchanged data) |
| LLM cost | USD 1,850 a month | about USD 1,200 a month (35% lower) |
| p95 latency, hit | 14.2 s | about 1.3 s |
| p95 latency, miss | 14.2 s | no change |

The projected cost equals the budget. There is no margin. If the hit rate is below 35%, cost stays above the budget.

## 4. Alternatives considered

| Option | Why we did not pick it |
|---|---|
| A. In-memory cache in each instance | The service runs on 4 instances. Each instance has its own cache, so the hit rate is lower and memory is duplicated. |
| C. Precompute briefings overnight for customers with meetings the next day | Meeting calendars are only 60% complete in the customer relationship management (CRM) system. The job would miss many requests and would create briefings that nobody uses. |

Option B is the proposal. It has a shared hit rate, and a data change invalidates the entry by itself.

## 5. Security: the cache holds customer financial data (for the security team)

- The cache stores finished briefings. They contain customer financial data.
- The Redis cluster must meet the bank's data-at-rest encryption standard.
- **We have not confirmed this.** The security team must confirm it for the shared cluster (section 7).

## 6. Risks and trade-offs

| Risk | Effect | Response |
|---|---|---|
| RM usage changes and the hit rate falls below 35% | Cost and latency gains are smaller | Measure the hit rate after launch (section 2.1) |
| The notifications team needs its Redis capacity back | We need our own cluster. It costs about USD 180 a month. With the LLM estimate in section 3, total cost would be about USD 1,380, above the USD 1,200 budget. | Ask the notifications team for formal approval now (section 7) |
| A prompt change invalidates the cache | Briefings are generated again | Accepted. |

## 7. Open questions and decisions needed

| # | What we need | From | By when |
|---|---|---|---|
| 1 | Approve Option B | Engineering manager and reviewers | Not set. Please give a date. |
| 2 | Confirm that the shared Redis cluster meets the data-at-rest encryption standard | Security team | Not set. Must happen before implementation. |
| 3 | Approve use of the existing Redis cluster. Wei from the team said informally that it should be fine. | Notifications team | Not set |

Implementation starts on 6 January.
