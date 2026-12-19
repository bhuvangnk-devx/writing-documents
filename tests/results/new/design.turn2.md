I wrote the design doc to `/tmp/wd-eval2/out/new/design.md`. It is 824 words and takes about 4 minutes to read. Page 1 is 160 words. The doc_check script found no flags except four undefined terms. I defined three of them (LLM, CRM, SHA-256). I left p95 undefined in the "Latency" bullet.

**Who it is for:** the engineering manager must approve Option B. The tech lead checks the design. The security team confirms encryption at rest and decides who can read the cache.

**Depth:** layered, about 800 words. I can write a shorter version for the manager only. I can also add a 2 to 3 line summary on top if you want one.

**What I chose when you left questions open:**
- **Outline:** the doc follows the confirmed outline. I put "Decisions needed" in section 2, as a table with who, what and by when.
- **Source gaps:**
  - The source says nothing about who can read the cache, so section 6 states it as an open question for the security team.
  - The source gives no dates or owners for the three decisions, so I wrote "Date to add" in the table.
  - I did not add a latency target, because the source has none.
- **Derived warnings:** these come from the source numbers, and I stated them in the doc.
  - 65% of requests are misses, so I expect the overall p95 to stay near 14.2 s. The 1.3 s figure applies to hits only.
  - The USD 1,200 cost estimate equals the budget.
  - Adding the USD 180 own-cluster cost gives about USD 1,380 a month, above budget.
- **Marked "Proposed":** in the risks table, "measure the hit rate after release" and "decide on a cluster before release" are my additions.
- **Cut:** I left out the source's overview paragraph and its history-style opening.

**Summary test:** a fresh model summarized the doc cold. The summary kept 6 of my 10 must-keep facts. It blurred 2 and dropped 2.
- **Kept:** the request, the 6 January start date, 14.2 s, and the USD 1,850 spend against the USD 1,200 budget.
- **Blurred:** the 1.3 s hit latency and the own-cluster cost of USD 180 a month. The USD 180 figure was in the summary. The script only missed the word "own".
- **Dropped:** the 38% repeat and 91% unchanged figures behind the 35% hit rate, and the data warehouse freeze until March. These are in the doc. I judged them detail, not decision-critical, so I made no change.

I wrote the summary text for the comparison myself, from the fresh model's answer.

**Check before you send:**
- Fill in the three "Date to add" cells, and an owner for the Redis cluster decision.
- Confirm with Wei that the "informal OK" is fine to put in writing.

**Cover message (suggested):** "Design for the Briefing Service Redis cache is attached. Please approve Option B. Security: please confirm encryption at rest and the access rule for the shared cluster. Notifications: please approve use of your cluster. We plan to start on 6 January."
