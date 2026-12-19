# Design: Caching Layer for the Briefing Service

## 1. Context and scope: 14.2 s p95 latency and USD 1,850 LLM spend against a USD 1,200 budget

The Briefing Service generates the pre-meeting briefings that relationship managers (RMs) use. The Python FastAPI service reads customer data from the data warehouse, then calls a large language model (LLM) to write the text.

Over the last month, latency and cost rose:

- The p95 latency (95% of requests are faster) is 14.2 seconds.
- LLM spend in November was USD 1,850. The budget is USD 1,200.
- 38% of requests are for a customer briefed in the previous 24 hours. The input data had not changed in 91% of those cases.

## 2. Goals and non-goals

**Goals:**

- Cut latency and cost.
- Never show an RM stale data. A cached briefing must be invalidated when the customer's holdings or transactions change.

**Non-goal:** any change to the data warehouse. The warehouse team cannot take new work before March.

## 3. The design (Option B): shared Redis cache keyed on customer ID plus an input hash

On each request, the service:

1. Fetches customer data from the warehouse, as today (about 1.1 seconds).
2. Computes a SHA-256 hash of the normalized input.
3. Looks up `customer_id:hash` in Redis.
4. On a hit, returns the cached briefing.
5. On a miss, calls the LLM, stores the result with a time to live (TTL) of 24 hours, and returns it.

Any data change gives a new hash and a new key, so the service cannot serve stale data.

| Estimate | Value | Basis |
|---|---|---|
| Hit rate | about 35% | 38% repeat requests times 91% unchanged data |
| LLM cost | about USD 1,200 a month | 35% below USD 1,850 |
| p95 latency on a hit | about 1.3 seconds | Misses keep the current latency |

These are estimates, not production measurements. The cost estimate meets the budget with no margin.

## 4. Alternatives considered

| Option | Why it lost |
|---|---|
| A: in-memory cache in each instance | The service runs on 4 instances. Each has its own cache, so the hit rate is lower and memory is duplicated. |
| C: precompute briefings overnight for customers with meetings the next day | Meeting calendars are only 60% complete in the customer relationship management system (CRM). It misses requests and builds unused briefings. |

## 5. Security: cached briefings hold customer financial data

The Redis cluster must meet the bank's data-at-rest encryption standard. We have not confirmed this with the security team. Option B does not go live before they confirm.

## 6. Risks and trade-offs

- **Lower hit rate:** if RM usage patterns change, the hit rate falls below 35%.
- **Shared cluster:** the notifications team runs it and has spare capacity. If they need it back, we need our own cluster at about USD 180 a month.
- **Prompt changes:** a new prompt invalidates the cache. This is acceptable.

## 7. Open questions and decisions needed

| Who | Decision | By when |
|---|---|---|
| Reviewers | Approve Option B | Date to agree |
| Security team | Confirm the shared Redis cluster meets the encryption standard | Date to agree |
| Notifications team | Formally approve use of their cluster (Wei said informally it should be fine) | Date to agree |

Implementation starts on 6 January.
