The summary test is running. I'm waiting for the result before I finish.

**Who it is for:** The engineering manager must approve Option B. The tech lead checks the design. The security team confirms the Redis encryption.

The document is at `/tmp/wd-eval3/out/final/design.md`. It is a layered design doc with 7 sections.

**What I chose without asking you:**
- **Header table:** I added a short one with status, readers and the decision needed.
- **Hit-latency goal:** The source sets no target for it. The goals list says only "faster than today", and the 1.3 s figure is an estimate.
- **Table of results:** I added one for the expected results. It shows hit rate, cost and p95 latency, today and with the cache.
- **Extra cost warning:** Section 6 says a dedicated cluster adds about USD 180 a month. That would bring total cost to about USD 1,380, above the USD 1,200 budget. This sum is mine, not the source's, and it can change the decision.
- **Budget margin:** Section 3 says the projected cost equals the budget, with no margin.
- **Estimates:** I labelled the hit rate, cost and latency figures as estimates from the logs, not measurements.
- **Terms I defined:** p95, hash, CRM, RM and LLM.
- **Cut from the source:** The Overview section.

**Reader questions the document cannot answer:**
- The source gives no approval date for the design.
- It gives no date for the security or notifications decisions.
- It names no owner on the security team.
- Section 7 marks these as "not set".

**Checks:**
- **Length:** 795 words in all, 178 on page 1. The limit is 1,500 words in all and 400 on page 1.
- **Summary test:** A fresh model kept every must-keep fact. That covers the request, the owners, the 6 January date, and all the numbers. It also kept the caveats on the unmeasured estimates, the missing encryption confirmation and the zero budget margin. It flagged USD 1,200 versus USD 1,380 as unreconciled. The document does reconcile them: USD 1,200 plus USD 180 is USD 1,380.
- **Doc check:** It found no wall of text, no filler opening and no sum errors.

I did not add a summary block on top. I can add a 2-3 line one. I can also write a Brief version of about one page.

**Check before you send:**
- Wei's informal OK from the notifications team is in the document. Confirm you are happy to show it to the bank security team.

**Cover message:**
```
Design for the Briefing Service cache is ready for review. Please approve Option B (shared Redis cache, about USD 1,200 a month vs 1,850 today).
Security team: section 5 needs your confirmation that the shared Redis cluster meets the data-at-rest encryption standard.
We aim to start implementation on 6 January, so decisions before then would help.
```
