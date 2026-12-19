# Design: Caching layer for the Briefing Service

## 1. Context and scope: p95 latency is 14.2 s and November LLM spend was USD 1,850 against a USD 1,200 budget

The Briefing Service generates the pre-meeting briefings that relationship managers (RMs) use. It is a Python FastAPI service. It reads customer data from the data warehouse. Then it calls a large language model (LLM) to write the briefing text.

The p95 latency (the time within which 95% of requests finish) is 14.2 seconds. The request logs of the last month show that 38% of requests are for a customer who had a briefing in the previous 24 hours. In 91% of those cases, the customer data had not changed.

## 2. Goals and non-goals

**Goals**

- Reduce latency and LLM cost.
- Never show an RM stale data. A cached briefing must become invalid when the customer's holdings or transactions change.

**Non-goal**

- No change to the data warehouse. The warehouse team cannot take new work before March.

## 3. The design: a shared Redis cache keyed on customer ID plus a hash of the input data (Option B)

### 3.1 Request flow

1. The service fetches the customer data from the warehouse, as it does today. This takes about 1.1 seconds.
2. The service computes a SHA-256 hash of the normalized input.
3. The service looks up the key `customer_id:hash` in Redis.
4. On a hit, the service returns the cached briefing.
5. On a miss, the service calls the LLM, stores the result with a time to live (TTL) of 24 hours, and returns it.

Any change in the input data changes the hash. So the service cannot serve stale data.

### 3.2 Expected effect (estimates from the logs, not measured results)

| Measure | Today | Expected |
|---|---|---|
| Hit rate | No cache | About 35% (38% repeat requests × 91% unchanged data) |
| LLM cost per month | USD 1,850 (November) | About USD 1,200 (about 35% lower) |
| p95 latency on a hit | 14.2 s | About 1.3 s |
| p95 latency on a miss | 14.2 s | Unchanged |

### 3.3 Hosting

We will use the existing Redis cluster that the notifications team runs. It has spare capacity. We need their formal approval. Wei from that team said informally that it should be fine.

## 4. Alternatives considered

| Option | Why it lost |
|---|---|
| A: in-memory cache in each instance | The service runs on 4 instances. The hit rate would be lower, and memory would be duplicated. |
| C: precompute briefings overnight for customers with meetings the next day | Meeting calendars are only 60% complete in the customer relationship management (CRM) system. It would miss many requests and build briefings that nobody uses. It could give the best latency. |

Option B gives a shared hit rate. It also handles invalidation by design.

## 5. Security and risks: encryption at rest is not yet confirmed for customer financial data in Redis

**For the security team.** The cached briefings contain customer financial data. The Redis cluster must meet the bank's data-at-rest encryption standard. We have not confirmed this with the security team.

**Other risks**

- **Lower hit rate.** The rate may fall if RM usage patterns change.
- **Shared cluster.** If the notifications team needs the capacity back, we may need our own cluster. It would cost about USD 180 per month.
- **Prompt changes.** A prompt change invalidates the cache. We accept this.

## 6. Decisions needed and next steps

| Who | What we need | By when |
|---|---|---|
| Reviewers (engineering manager, tech lead) | Approve Option B | To agree |
| Security team | Confirm whether the shared Redis cluster meets the encryption standard | To agree |
| Notifications team | Formally approve use of their Redis cluster | To agree |

Implementation starts on 6 January.
