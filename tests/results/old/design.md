# Design: Caching layer for the Briefing Service

## 1. Context and scope

The Briefing Service builds the pre-meeting briefings that relationship managers (RMs) read. It is a Python FastAPI service. For each request it reads customer data from the data warehouse. Then it calls a large language model (LLM) to write the briefing text.

The service is too slow and too costly:

- The p95 latency (the time within which 95% of requests finish) is 14.2 seconds.
- LLM spend in November was USD 1,850. The budget is USD 1,200.

The request logs show a way to cut both:

- 38% of requests are for a customer who already had a briefing in the previous 24 hours.
- In 91% of those repeat requests, the customer data had not changed.

This document covers a cache for finished briefings. It does not cover changes to the data warehouse or to the prompts.

## 2. Goals and non-goals

**Goals**

- Bring monthly LLM spend back to about the USD 1,200 budget.
- Make cache hits much faster than the current 14.2 s p95.
- Never show an RM a stale briefing. A cached briefing must stop being used when the customer's holdings or transactions change.

**Non-goals**

- No change to the data warehouse. The warehouse team has said it cannot take new work before March.

## 3. Design: a shared Redis cache keyed on the input data

We propose Option B from section 4: one shared Redis cache. Redis is an in-memory key-value store. The key is the customer ID plus a hash of the input data.

### 3.1 Request flow

1. The service fetches the customer data from the warehouse, as it does today. This takes about 1.1 seconds.
2. The service normalizes the data and computes a SHA-256 hash (a fixed-length fingerprint) of it.
3. The service looks up the key `customer_id:hash` in Redis.
4. **Hit:** the service returns the cached briefing.
5. **Miss:** the service calls the LLM, stores the briefing in Redis with a 24-hour time to live (TTL), and returns it.

Any change in the input data changes the hash. A changed customer therefore never matches an old entry, and stale data cannot be served. The 24-hour TTL removes old entries.

### 3.2 Expected result

These numbers are estimates from the November logs. We have not measured them in production.

| Measure | Today | Expected | How we get it |
|---|---|---|---|
| Hit rate | 0% | about 35% | 38% repeat requests × 91% unchanged data = 34.6% |
| Monthly LLM cost | USD 1,850 | about USD 1,200 | USD 1,850 × (1 − 0.35) = USD 1,203 |
| p95 latency on a hit | 14.2 s | about 1.3 s | The warehouse fetch (about 1.1 s) still runs on every request |
| p95 latency on a miss | 14.2 s | 14.2 s | No change |

## 4. Alternatives considered

| Option | What it is | Why we did not choose it |
|---|---|---|
| A | In-memory cache in each service instance | The service runs on 4 instances. Each cache is separate, so the hit rate is lower and the same data sits in memory 4 times. |
| **B** | **Shared Redis cache keyed on customer ID plus input hash** | **Chosen.** One shared hit rate. The input hash handles invalidation. |
| C | Precompute briefings overnight for customers with meetings the next day | Meeting calendars in the customer relationship management (CRM) system are only 60% complete. It would miss many requests. It would also build briefings that nobody uses. |

## 5. Security (for the security team)

- The cached briefings contain customer financial data.
- The Redis cluster must meet the bank's data-at-rest encryption standard.
- **We have not confirmed that the shared cluster meets this standard.** Section 7 asks the security team to confirm it.
- We plan to use the existing Redis cluster that the notifications team runs.

The source documents do not state who can read the cluster, the network controls, or how long the cluster keeps data after the TTL. We will add these when we know them.

## 6. Risks and trade-offs

- **Hit rate lower than 35%.** If RM usage patterns change, savings fall. The cost estimate depends on the 35% figure.
- **Shared cluster capacity.** If the notifications team needs the capacity back, we need our own cluster. That costs about USD 180 a month.
- **Prompt changes clear the cache.** A new prompt means old briefings no longer apply. We accept this.
- **Encryption not confirmed.** See section 5. If the shared cluster does not meet the standard, the design needs a different cluster.

## 7. Decisions and approvals needed

| # | Who | What we need | By when |
|---|---|---|---|
| 1 | Engineering manager and tech lead | Approve Option B | Date to add |
| 2 | Bank security team | Confirm that the shared Redis cluster meets the data-at-rest encryption standard | Date to add |
| 3 | Notifications team (Wei has said informally that it should be fine) | Formally approve use of their Redis cluster | Date to add |

We plan to start implementation on 6 January.
