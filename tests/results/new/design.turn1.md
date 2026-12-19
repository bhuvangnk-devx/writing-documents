**Reader and action:** The engineering manager approves Option B. The tech lead checks the design. The security team confirms that the shared Redis cluster meets the bank's data-at-rest encryption standard.

**Outline: Briefing Service caching layer** (design doc for the engineering manager who approves it, the tech lead and the bank security team; layered depth, about 1,000 to 1,200 words)

1. **Context and scope: 14.2 s p95 latency and USD 1,850 LLM spend against a USD 1,200 budget**
   - What the Briefing Service does: a Python FastAPI service that reads customer data from the data warehouse and calls an LLM.
   - The problem with its numbers: p95 is 14.2 s, November spend was USD 1,850, and 38% of requests repeat a customer within 24 hours.
   - In 91% of those repeats, the data did not change.
2. **Decisions needed** (right after the context, so the approver sees the request early)
   - Approve Option B.
   - The security team confirms that the Redis cluster meets the encryption standard.
   - The notifications team formally approves use of their cluster.
   - Implementation starts 6 January.
3. **Goals and non-goals**
   - Goals: lower latency and cost, and never show an RM (relationship manager) stale data. A cached briefing is invalid when holdings or transactions change.
   - Non-goal: any change to the data warehouse, because that team cannot take new work before March.
4. **Design: shared Redis cache keyed on customer ID plus a SHA-256 hash of the input data**
   - Request flow on a hit and on a miss, the key `customer_id:hash` and the 24-hour TTL (time to live).
   - Why stale data cannot be served: a data change changes the hash.
   - Expected results, marked as estimates: about 35% hit rate, LLM cost down to about USD 1,200 a month, and about 1.3 s p95 on a hit.
   - The limit: a miss keeps today's latency, and the warehouse call (about 1.1 s) still runs on every request.
5. **Alternatives considered**
   - Option A, in-memory cache per instance: the service has 4 instances, so the hit rate is lower and memory is duplicated.
   - Option C, nightly precompute: CRM calendars are only 60% complete, so it misses requests and builds unused briefings.
6. **Security (for the security team)**
   - What is stored: briefings with customer financial data.
   - Encryption at rest: required by the bank standard, not yet confirmed for the shared cluster.
   - Who can read the cache: the source does not say. I will mark this as an open question.
7. **Risks and trade-offs**
   - The hit rate falls if RM usage changes.
   - The notifications team may need the capacity back, and then our own cluster costs about USD 180 a month.
   - A prompt change invalidates the cache, which is acceptable.

**Depth and what I assumed:**
- I used the lightweight design doc template. I added a separate Security section for the bank security team and moved "Decisions needed" to position 2. The template puts it last.
- I assumed the manager wants cost, risk and the request first, and the tech lead wants the flow and the limits. I assumed the security team looks for data stored, encryption and access.
- The source states no latency target. I will not invent one, such as under 2 s.
- The source gives no owner or date for the two approvals, only the 6 January start. I will mark both as dates to add.

Is this good enough for you? Tell me what to add, drop or move. I will write the document to `/tmp/wd-eval2/out/new/design.md` after you confirm.
