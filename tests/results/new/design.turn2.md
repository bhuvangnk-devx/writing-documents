The summary test is still running. I'll wait for its result before I report.

I wrote the design doc to `/tmp/wd-eval-final/out/final/design.md`.

- **Who it is for:** The engineering manager and tech lead approve Option B. The bank security team confirms the Redis encryption. Depth is layered.
- **Mindset I assumed:** The manager cares about cost, risk and the approval request. The tech lead doubts the 35% estimate and the shared cluster. Security blocks the design if the encryption is unconfirmed.
- **Word counts:** The document has 519 words in total, with 114 on page 1. The source had 660 words and the confirmed budget was 520. The final `doc_check.py` run passed.
- **Summary test:** All 11 must-keep facts survived a cold read by a fresh model. The one oddity was that the model said the 6 January start date has no year. The source gives none, so I left it.
- **Reader check:** I did not run separate cold reads for each reader. The summary test is the only cold read I ran.
- **Offers:** I can write a Brief version (one page), a Full version, or a 2 to 3 line summary block on top. The document has no summary block now.

**What I chose without asking you:**
- **Section 3 heading:** I labelled it "Option B" so the Security section can refer to it.
- **Dates:** The source gives no dates for the three approvals. The open questions table says "Date to agree" for each. Please add real dates.
- **Table columns:** I dropped the "Alternatives" detail the source does not have, and kept only columns the source supports.

**What I cut:**
- The "this document describes" overview paragraph.
- The history of the project.
- The source's sentence that cached briefings are "acceptable" to invalidate on prompt changes became "This is acceptable", in one line.

**Check before you send:**
- **Estimates:** The 35% hit rate, the USD 1,200 monthly cost and the 1.3 second p95 on a hit are estimates. The document says so. The cost estimate meets the budget with no margin.
- **Wei:** The note that Wei said "informally it should be fine" comes from the source. Confirm that Wei agrees to appear in a document the security team reads.
- **Reader questions not answered:** The source has no encryption standard name, no Redis capacity figures and no rollback plan. The tech lead may ask for these.

**Cover message:**

> Design for the Briefing Service caching layer is ready. We need approval of Option B from the reviewers. Security must confirm the shared Redis cluster meets the encryption standard (section 5). The notifications team must formally approve use of their cluster. Implementation starts 6 January.
