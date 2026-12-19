# Design Document: Caching Layer for the Briefing Service

## 1. Context and scope

The Briefing Service writes the pre-meeting briefings that relationship managers (RMs) read. It is a Python FastAPI service. For each request it reads customer data from the data warehouse and then calls an LLM (large language model) to write the briefing text.

The service now costs too much and runs too slowly:

| Measure | Now | Target |
|---|---|---|
| p95 latency of a briefing request (95% of requests are faster) | 14.2 s | not set |
| LLM spend, November | USD 1,850 | USD 1,200 a month (budget) |

The request logs show a way to save both. 38% of briefing requests are for a customer who already had a briefing in the previous 24 hours. In 91% of those cases the customer data had not changed.

This document covers one change: a cache for finished briefings. It does not change the data warehouse.

## 2. Goals and non-goals

**Goals**

1. Cut LLM spend to the USD 1,200 monthly budget.
2. Never show an RM a briefing built from old data. When a customer's holdings or transactions change, the cache must not return the old briefing.
3. Keep customer financial data in the cache at the bank's data-at-rest encryption standard.

**Constraint:** make no change to the data warehouse. The warehouse team cannot take new work before March.

**Non-goals:** lower the p95 latency of requests that miss the cache (see section 5); generate briefings before they are asked for.

## 3. Proposed design: shared Redis cache keyed on the input data (Option B)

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

## 4. Alternatives considered

| Option | Why it lost |
|---|---|
| A. In-memory cache in each service instance | The service runs on 4 instances. Each instance has its own cache, so the hit rate is lower and the same briefings are stored 4 times. |
| C. Precompute briefings overnight for customers with a meeting the next day | Meeting calendars are only 60% complete in the CRM (the customer records system). Option C would miss many requests and would write briefings that nobody uses. |
| **B. Shared Redis cache (chosen)** | One hit rate for all 4 instances. The hash key handles invalidation without extra code. |

## 5. Trade-offs and risks

- **Overall p95 will stay near 14.2 s.** About 65% of requests still miss the cache and keep today's latency.
  Only hits are fast. This is our reading of the numbers. A lower overall p95 needs a different change.
- **The cost target has no margin.** The estimate and the budget are both about USD 1,200.
  If the hit rate falls below 35%, spend stays over budget. The hit rate may fall if RM usage patterns change.
- **The shared cluster may not stay available.** If the notifications team needs the capacity, we need our own cluster.
  It costs about USD 180 a month. The USD 1,200 estimate does not include this cost.

## 6. Security

The cache holds customer financial data. This section is for the bank security team.

| Item | Status |
|---|---|
| Data stored | Finished briefings, which contain customer financial data, for 24 hours (TTL) |
| Encryption at rest | **Not confirmed.** The cluster must meet the bank's data-at-rest encryption standard. We have not asked the security team yet. |
| Encryption in transit, access control and who else can read the cluster | Not covered in our sources. The shared cluster serves the notifications team too. We ask the security team to say what it requires. |

If the shared cluster does not meet the standard, we use our own cluster (USD 180 a month, see section 5).

## 7. Open questions and approvals

We start implementation on **6 January**. We need these answers before that date.

| # | What we need | From | By |
|---|---|---|---|
| 1 | Approve Option B | Engineering manager and tech lead | before 6 January (proposed) |
| 2 | Confirm that the shared Redis cluster meets the data-at-rest encryption standard, and state any other requirement | Bank security team | before 6 January (proposed) |
| 3 | Approve use of the notifications team's Redis cluster, in writing | Notifications team. Wei said informally that it should be fine. | before 6 January (proposed) |
| 4 | Decide whether the cache key includes a prompt version, so that a prompt change invalidates old entries | Tech lead | before 6 January (proposed) |
