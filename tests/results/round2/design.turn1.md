**Who it is for:** The engineering manager approves Option B. The tech lead checks the design. The security team confirms the Redis encryption.

**Outline: Briefing Service caching layer** (design doc, layered depth, about 900 words, shorter than the 1,500-word limit and shorter than the source)

1. **Context and scope: briefings take 14.2 s p95 and cost USD 1,850 a month**
   - What the Briefing Service does today (Python FastAPI, data warehouse call, LLM call).
   - The problem: p95 latency is 14.2 s, and November LLM spend was USD 1,850 against a USD 1,200 budget.
   - The finding: 38% of requests repeat a customer within 24 hours, and the data is unchanged in 91% of those.
2. **Goals and non-goals**
   - Goals: RMs never see stale data, LLM cost back to about USD 1,200 a month, lower latency on cache hits.
   - Non-goal: any change to the data warehouse, because that team cannot take work before March.
   - 2.1 How we measure it: p95 latency and monthly LLM cost.
3. **The design: shared Redis cache keyed on customer ID plus a hash of the input data**
   - The request flow, step by step, for a hit and for a miss (SHA-256 hash, key `customer_id:hash`, 24-hour TTL).
   - Why stale data cannot be served: any data change changes the hash.
   - Expected results: about 35% hit rate (38% × 91%), cost about USD 1,200 a month, about 1.3 s p95 on a hit, no change on a miss.
4. **Alternatives considered**
   - A: in-memory cache in each of the 4 instances (lower hit rate, duplicated memory).
   - C: nightly precompute (CRM calendars only 60% complete, so it misses requests and wastes briefings).
5. **Security: briefings hold customer financial data** (for the security team)
   - What is stored and where.
   - The Redis cluster must meet the bank's data-at-rest encryption standard. This is not yet confirmed.
6. **Risks and trade-offs**
   - Hit rate below 35% if RM usage changes. The estimate is a projection, not a measurement.
   - Shared cluster capacity: a dedicated cluster costs about USD 180 a month.
   - Prompt changes invalidate the cache (accepted).
7. **Open questions and decisions needed**
   - Reviewers approve Option B.
   - Security team confirms the encryption standard.
   - Notifications team formally approves use of their cluster (Wei said informally it should be fine).
   - Implementation starts 6 January.

**Gaps in the source (I will list them as open, not invent them):**
- No approval date for the design.
- No named owner for the security team.
- No date for the security or notifications decisions.

**Not included:** the source's section "1. Overview" and its list of what the document contains. These answer no reader question.

Is this good enough for you? Tell me what to add, drop or move. I will draft after you confirm.
