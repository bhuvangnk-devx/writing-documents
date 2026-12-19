**Document for:** the engineering manager (decides), the tech lead (checks the design) and the bank security team (checks the encryption rule). After reading, the manager approves Option B, security confirms the encryption standard, and the notifications team approves use of their cluster.

**Outline: Caching layer for the Briefing Service** (lightweight design doc; layered depth; source: 660 words; budget: 620 words, ceiling 1,500)

1. **Context and scope: p95 latency is 14.2 s and November LLM spend was USD 1,850 against a USD 1,200 budget.** What the Briefing Service does and its stack. The 38% repeat requests, 91% of them with unchanged data. Each term (LLM, p95, RM) is defined once, inline.
2. **Goals and non-goals**: cut latency and cost. RMs never see stale data (invalidate on holdings or transaction change). No change to the data warehouse (that team has no capacity before March).
3. **The design: Option B, a shared Redis cache keyed on customer ID plus a hash of the input data.**
   - 3.1 Request flow: warehouse fetch (about 1.1 s), SHA-256 hash, lookup, hit or miss path, 24-hour TTL (time to live).
   - 3.2 Expected effect: about 35% hit rate (38% × 91%), LLM cost to roughly USD 1,200 a month, 1.3 s p95 on hits, misses unchanged. These are estimates from the logs, not measured results.
   - 3.3 Hosting: the notifications team's existing Redis cluster has spare capacity. Their approval is pending. Wei said informally it should be fine.
4. **Alternatives considered**: Option A, in-memory cache on 4 instances (lower hit rate, duplicated memory). Option C, overnight precompute (CRM calendars only 60% complete, so it misses requests and builds unused briefings).
5. **Security and risks: customer financial data sits in Redis, and encryption at rest is not yet confirmed.**
   - Bank data-at-rest encryption standard: not confirmed with security (for security team).
   - Hit rate may fall if RM usage changes.
   - Notifications team may need the capacity back, so we may need our own cluster at about USD 180 a month.
   - Prompt changes invalidate the cache (accepted).
6. **Decisions needed and next steps**: reviewers approve Option B. Security confirms the encryption standard. The notifications team formally approves the cluster. Implementation starts 6 January. No owner names or approval dates are in the source, so the list gives none.

**Assumptions about readers (for you to check):**
- The engineering manager is technical enough to judge the approach, so page 1 gives plain words and numbers.
- The tech lead wants the flow and the hit-rate math.
- Security will go straight to the encryption gap, so it sits in its own labelled section.

**Gaps I will not fill:** no owner or deadline for the two approvals, and no start date for the security check. I will list them as open questions without inventing values.

Is this good enough for you?
