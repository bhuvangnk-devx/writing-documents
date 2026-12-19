# Design: shared Redis cache for the Briefing Service

**For:** the engineering manager (approves), the tech lead (checks the design), the bank security team (confirms encryption and access).

## 1. Context and scope: 14.2 s p95 latency and USD 1,850 LLM spend against a USD 1,200 budget

The Briefing Service writes the pre-meeting briefings that relationship managers (RMs) use. It is a Python FastAPI service. It reads customer data from the data warehouse and then calls an LLM (large language model) to write the briefing text.

The service has two problems:

- **Latency:** the p95 latency (the time within which 95% of requests finish) is 14.2 s.
- **Cost:** LLM spend in November was USD 1,850. The budget is USD 1,200.

The request logs show that 38% of briefing requests are for a customer who already had a briefing in the previous 24 hours. In 91% of those repeat requests, the customer data had not changed. We can serve those requests from a cache.

## 2. Decisions needed

| # | Who | What | By when |
|---|---|---|---|
| 1 | Engineering manager | Approve Option B, the shared Redis cache (section 4). | Date to add |
| 2 | Security team | Confirm that the shared Redis cluster meets the bank's data-at-rest encryption standard. Define who can read the cache. | Date to add |
| 3 | Notifications team (Wei is the contact) | Formally approve use of their Redis cluster. Wei said informally that it should be fine. | Date to add |

We plan to start implementation on 6 January.

## 3. Goals and non-goals

**Goals**

- Lower p95 latency and LLM cost for repeat requests.
- Never show an RM stale data. A cached briefing must be invalid when the customer's holdings or transactions change.

**Non-goal**

- Any change to the data warehouse. The data warehouse team cannot take new work before March.

## 4. Design: a shared Redis cache keyed on customer ID plus a hash of the input data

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

## 5. Alternatives considered

| Option | Why we did not choose it |
|---|---|
| A: in-memory cache in each service instance | The service runs on 4 instances. Each instance has its own cache, so the hit rate is lower and memory is duplicated. |
| C: precompute briefings overnight for customers with meetings the next day | CRM (customer relationship management system) meeting calendars are only 60% complete. Many requests would still miss. The job would also build briefings that no one uses. It could give the best latency. |

Option B (this design) gives one shared hit rate across the 4 instances. It handles invalidation through the hash.

## 6. Security (for the security team)

- **What is stored:** the cached briefings contain customer financial data.
- **Encryption at rest:** the Redis cluster must meet the bank's data-at-rest encryption standard. We have not confirmed this with the security team.
- **Access:** the cluster is shared with the notifications team. Who can read the cached briefings is not yet defined. Security team: please state the access rule you require.

## 7. Risks and trade-offs

| Risk | Effect | Handling |
|---|---|---|
| The hit rate is below 35% because RM usage patterns change. | Less saving in cost and latency. | Proposed: measure the hit rate after release. |
| The notifications team needs its capacity back. | We need our own Redis cluster at about USD 180 a month. With the USD 1,200 LLM estimate, the total is about USD 1,380 a month, above the USD 1,200 budget. | Proposed: decide on a cluster before release. Owner to add. |
| A prompt change makes all cached briefings invalid. | The hit rate drops until the cache refills. | We accept this. |
