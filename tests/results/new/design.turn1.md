The document is for the engineering manager, who must approve Option B. The tech lead must judge whether the design is sound. The bank security team must confirm the Redis encryption.

I have not drafted anything yet. The skill requires you to confirm the outline first.

**Outline: Briefing Service caching layer** (lightweight design doc; layered depth; source: 660 words; budget: 520 words)

1. **Context and scope: 14.2 s p95 latency and USD 1,850 LLM spend against a USD 1,200 budget**: how the service works today, and the log finding that 38% of requests repeat within 24 hours with unchanged data in 91% of those cases.
2. **Goals and non-goals**: lower latency and cost, and never serve stale data (invalidate when holdings or transactions change). Non-goal: no change to the data warehouse, which has no capacity before March.
3. **The design: shared Redis cache keyed on customer ID plus a SHA-256 input hash**: request flow, 24-hour TTL (time to live), and the estimates (about 35% hit rate, about USD 1,200 a month, about 1.3 s p95 on hits).
4. **Alternatives considered**: Option A, the in-memory cache per instance (4 instances), and Option C, the overnight precompute (calendars only 60% complete in the CRM, or customer relationship management system). Each entry says why it lost.
5. **Security (for the bank security team)**: the cache holds customer financial data. The Redis cluster must meet the data-at-rest encryption standard. This is not yet confirmed.
6. **Risks and trade-offs**: the hit rate may be lower than estimated, the shared cluster may need replacing (about USD 180 a month), and prompt changes invalidate the cache.
7. **Open questions and decisions needed**: the reviewers approve Option B. Security confirms the encryption. The notifications team formally approves use of their cluster (Wei said informally it should be fine). Implementation starts 6 January.

Is this good enough for you? Tell me what to add, drop or move.

**My assumptions about the readers:**
- The manager cares most about cost, risk and the approval request.
- The tech lead doubts the 35% estimate and the shared-cluster dependency.
- Security will block the design if the encryption is unconfirmed, so I give it its own section.

Three things need your input:
- **Missing dates:** the source gives no date for the security or notifications team approvals. I will leave out any date I cannot source and list the missing ones under Open questions.
- **Optional summary:** do you want a 2 to 3 line summary block on top? I leave it out unless you ask.
- **Source cuts:** I will cut the "this document describes" overview paragraph and the closing contents list, because they are filler.
