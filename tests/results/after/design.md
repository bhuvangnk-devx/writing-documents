# Design: Redis cache for the Briefing Service

**Decision needed:** Engineering manager, please approve Option B (a shared Redis cache) so implementation starts on 6 January. Two confirmations must come first. The bank security team must confirm that the Redis cluster meets the bank's data-at-rest encryption standard. The notifications team must formally approve use of their cluster.

The cache should cut LLM cost by about 35%, from USD 1,850 to about USD 1,200 a month. It should cut latency to about 1.3 seconds for a cache hit, down from 14.2 seconds (p95, the time within which 95% of requests finish). Cache misses keep the current latency.

## Why we need it

The Briefing Service is a Python FastAPI service. It builds the pre-meeting briefing for a relationship manager (RM). It reads customer data from the data warehouse and then calls an LLM (large language model) to write the briefing.

| Measure | Value |
|---|---|
| p95 latency of a briefing request | 14.2 seconds |
| LLM spend, November | USD 1,850 (budget: USD 1,200) |
| Requests for a customer briefed in the previous 24 hours | 38% |
| Of those, requests where the customer data had not changed | 91% |

About 35% of requests (38% × 91%) repeat a briefing that the service already made from the same data. The service pays for the LLM call again each time.

## Limits and open items

| # | Item | Owner | Needed by |
|---|---|---|---|
| 1 | Confirm that the shared Redis cluster meets the bank's data-at-rest encryption standard. Cached briefings contain customer financial data. Not yet confirmed. | Bank security team | Before 6 January |
| 2 | Formally approve use of the notifications team's Redis cluster. Wei from that team said informally that it should be fine. | Notifications team | Before 6 January |

- **Latency gain is partial.** Only about 35% of requests hit the cache. The overall p95 stays near 14.2 seconds, because the slowest 5% are misses. We have not measured it with a cache.
- **Cost gain depends on the hit rate.** The 35% is an estimate from request logs. It is lower if RM usage patterns change.
- **Fallback cost.** If the notifications team needs its capacity back, we need our own cluster. That costs about USD 180 a month.

## Option B beats an in-memory cache and overnight precompute

| Option | Result | Reason |
|---|---|---|
| A. In-memory cache in each service instance | Rejected | The service runs on 4 instances. Each instance has its own cache, so the hit rate is lower and memory is duplicated. |
| **B. Shared Redis cache keyed on customer ID plus a hash of the input data** | **Proposed** | One shared hit rate. Any change in the input data changes the hash, so a changed customer gets a new briefing. |
| C. Precompute briefings overnight for customers with meetings the next day | Rejected | Meeting calendars are only 60% complete in the CRM (customer relationship management system). The job would miss many requests and would make briefings that nobody uses. |

The solution must also not change the data warehouse. The warehouse team cannot take new work before March. Option B needs no warehouse change.

## How Option B works (technical detail)

On each request, the service does these steps:

1. Fetch the customer data from the warehouse, as it does today. This takes about 1.1 seconds.
2. Normalize the data and compute its SHA-256 hash (a fixed-length fingerprint of the data).
3. Look up the key `customer_id:hash` in Redis.
4. On a hit, return the cached briefing. Expected p95: about 1.3 seconds.
5. On a miss, call the LLM, store the briefing with a TTL (time to live) of 24 hours, and return it.

**Stale data.** The key contains the hash of the input data. If a customer's holdings or transactions change, the hash changes and the lookup misses. An RM never gets an old briefing for new data. This meets the requirement that a change in holdings or transactions invalidates the cached briefing.

**Open question for the tech lead.** The source design says a prompt change invalidates the cache. The key `customer_id:hash` as written does not contain a prompt or model version. Do we add a prompt version to the key? If we do not, the service serves briefings from the old prompt for up to 24 hours after a prompt change.

**Shared cluster.** We reuse the Redis cluster that the notifications team runs. It has spare capacity. We have not measured how much memory the briefings need.

## Security view

The security team needs to review these points. The first is open.

| Point | Status |
|---|---|
| Cached briefings contain customer financial data | Fact |
| Cluster must meet the bank's data-at-rest encryption standard | Not confirmed. Waiting for the security team. |
| Cached briefings live in Redis for at most 24 hours (TTL) | Design |
| The cluster is shared with the notifications team | Fact. Access controls on the cluster are not described in the source. The security team should state what it requires. |

If the cluster does not meet the standard, we do not start on 6 January. We need either a fix on the shared cluster or our own cluster (about USD 180 a month).

## Four actions before and on 6 January

| Who | Action | Date |
|---|---|---|
| Engineering manager and tech lead | Approve Option B | Before 6 January |
| Bank security team | Confirm the encryption standard is met | Before 6 January |
| Notifications team (Wei) | Give formal approval to use the cluster | Before 6 January |
| Briefing Service team | Start implementation | 6 January |
