# Briefing Service cache: approve a shared Redis cache, after the security check

**For:** the engineering manager (approves), the tech lead (builds), the bank security team (checks data protection).

## Decision needed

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

## What we need from you

| Who | What | When |
|---|---|---|
| Engineering manager | Approve Option B | Before 6 January (date to agree) |
| Security team | Confirm the shared Redis cluster meets the data-at-rest encryption standard, and answer the questions in "Data protection" | Before 6 January (date to agree) |
| Notifications team (owns the Redis cluster) | Approve our use of the cluster in writing. Wei said informally that it should be fine. | Before 6 January (date to agree) |

## Why Option B

The data warehouse team cannot take new work before March. So the solution must not change the warehouse. A cached briefing must also be invalid when the customer's holdings or transactions change.

| Option | Result | Reason |
|---|---|---|
| A. In-memory cache in each instance | Rejected | The service runs on 4 instances. Each instance has its own cache. The hit rate is lower and memory is duplicated. |
| **B. Shared Redis cache, keyed on customer ID and a hash of the input data** | **Proposed** | All instances share one hit rate. Any change in the input data changes the hash, so invalidation is automatic. |
| C. Precompute briefings overnight for customers with meetings the next day | Rejected | Meeting calendars in the CRM (customer relationship management system) are only 60% complete, so many requests are missed. It also generates briefings nobody uses. |

Option C could give the best latency. We rejected it because of the calendar gap.

## How it works (technical detail)

For each request, the service does these steps:

1. Fetch the customer data from the warehouse, as it does today (about 1.1 seconds).
2. Normalize the input and compute its SHA-256 hash (a fixed-length fingerprint of the data).
3. Look up the key `customer_id:hash` in Redis.
4. On a hit, return the cached briefing.
5. On a miss, call the LLM, store the briefing with a TTL (time to live) of 24 hours, and return it.

The key holds a hash of the input. When holdings or transactions change, the hash changes and the lookup misses. The service cannot return a briefing built from old data. No change to the warehouse is needed.

The cache uses the existing Redis cluster of the notifications team. They have spare capacity.

**Open point on prompt changes.** The earlier draft of this design says a prompt change also invalidates the cache. With the key above, it does not. The key holds only the customer ID and the input hash. After a prompt change, the cache would serve briefings from the old prompt for up to 24 hours. The tech lead must choose: add a prompt version to the key (our suggestion), or accept the delay.

## Data protection (for the security team)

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

## Risks

| Risk | Effect | What we do |
|---|---|---|
| The hit rate is below 35%, for example if RM usage changes | Less cost saved. Spend stays above budget. | Measure the hit rate after release. |
| The notifications team needs the capacity | We need our own Redis cluster, about USD 180 per month. | Agree a capacity limit with them in writing. |
| The shared cluster fails the encryption standard | We need our own cluster, or the design changes. | Get the security answer before implementation. |
| Prompt change does not invalidate the cache | RMs see briefings from the old prompt for up to 24 hours. | Decide on the key (see "Open point on prompt changes"). |

An own cluster would cut the monthly saving of about USD 650 to about USD 470. We calculated this from the figures above.
