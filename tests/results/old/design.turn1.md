The document is for the engineering manager, the tech lead and the bank security team. The manager must approve Option B, and the security team must confirm Redis encryption.

I stopped before drafting, as the skill requires. Please confirm this outline.

**Outline: Briefing Service caching design** (lightweight design doc, layered depth, about 900 to 1,100 words)

1. **Context and scope**: what the Briefing Service does today. Includes p95 latency of 14.2 s, November LLM spend of USD 1,850 against a USD 1,200 budget, and the log finding that 38% of requests repeat within 24 hours with 91% unchanged data.
2. **Goals and non-goals**: cut LLM cost to about USD 1,200 a month, speed up cache hits, and never show an RM stale data. Non-goal: any change to the data warehouse, because that team cannot take work before March.
3. **The design: a shared Redis cache keyed on customer ID plus a SHA-256 hash of the input data**:
   - 3.1 Request flow on a hit and on a miss, with the 24-hour TTL.
   - 3.2 Expected result: about 35% hit rate, cost down about 35%, hit latency about 1.3 s, and misses unchanged. A small table shows how each number is derived.
4. **Alternatives considered**: Option A (in-memory cache on each of the 4 instances) and Option C (overnight precompute, with CRM calendars only 60% complete). Each gets the reason we did not pick it.
5. **Security (for the security team)**: cached briefings hold customer financial data. The cluster must meet the bank's data-at-rest encryption standard. We have not confirmed this.
6. **Risks and trade-offs**: hit rate may fall if RM usage changes. A dedicated cluster would cost about USD 180 a month if the notifications team needs its capacity back. Prompt changes invalidate the cache, which is acceptable.
7. **Decisions and approvals needed**: a table with who, what and by when.
   - The manager and tech lead approve Option B.
   - The security team confirms encryption.
   - The notifications team formally approves use of their cluster. Wei has only agreed informally.
   - Implementation starts 6 January.

I would put no summary block on top. Section 1 opens the document with numbers, and section 7 holds the requests. The skill offers a 2 to 3 line summary on top if you want one.

**Gaps I will mark in the draft, not fill:**
- The source gives no approval deadline or owner name for the security confirmation. I will write "date to add".
- The source says hit latency is about 1.3 s but gives no latency goal. I will state the goal as the estimate, not as a target.

Is this good enough for you? Tell me what to add, drop or move.
