The document is written to `/tmp/wd-eval2/out/old/design.md`. The summary test is still running, so that check is not done.

**Who it is for:** the engineering manager and tech lead must approve Option B. The security team must confirm that the shared Redis cluster meets the data-at-rest encryption standard. I used the lightweight design-doc structure you confirmed, at layered depth.

**Checks so far:**
- **Length:** it is 786 words, about 4 minutes to read. Page 1 is 146 words. The source is about 700 words. The added words are the hit-rate table, the alternatives table and the approvals table, which give each reader a quick way to find their part.
- **Script check:** `doc_check.py` found no filler opening, no long paragraphs and no arithmetic errors. It flagged three terms with no definition nearby. I defined CRM and SHA-256 and left p95, which is defined in section 1.
- **Not run yet:** the summary test, and a separate read of the draft as each reader.

**What I chose:**
- I gave the cost goal as "about the USD 1,200 budget" and gave no latency target. The source has no target, only the 1.3 s estimate.
- I added a table showing how each estimate is derived. The checks are 38% × 91% = 34.6%, and USD 1,850 × 0.65 = USD 1,203.
- I added no summary block on top. I can add a 2 to 3 line one if you want it.
- Each reader group has its own section. Section 5 is for the security team, and section 7 lists the approvals.

**Check before you send:**
- Section 7 has "Date to add" for all three approvals. The source gives only the 6 January implementation start.
- Section 5 says the source does not state who can read the cluster, the network controls, or how long data stays after the TTL. The security team will probably ask about these.
- Wei's informal OK is named in section 7. Confirm that you want a named person in a document the bank security team reads.

**Cover message:**
> Design for the Briefing Service cache is ready. We need approval of Option B (shared Redis cache). We also need the security team to confirm that the shared Redis cluster meets the encryption standard. Section 7 lists each request. Section 5 is for security. Implementation starts 6 January.

The summary test passed. A fresh model read only the document and kept every must-keep fact:

- The 14.2 s p95 latency.
- The USD 1,850 spend against the USD 1,200 budget.
- The 38% and 91% figures.
- The Option B design.
- The estimated 35% hit rate and 1.3 s latency on a hit.
- The security team's encryption confirmation.
- The notifications team's approval.
- The 6 January start.
- The USD 180 fallback cost.

I changed nothing after the test. The test did not measure that approval dates are unset. The summary does say they are not set.

The earlier reply said the full reader check was not run. I still have not run it as separate agents for each reader. The test summary shows the points and requests come through, but I have no proof that each reader gets the detail they need.

The final document is at `/tmp/wd-eval2/out/old/design.md`. The "Check before you send" items and the cover message in my earlier reply still apply.

The summary test already finished, so there is nothing new to check. The summary test passed, and I changed nothing in the document after it. The pending wakeup has no more work to do.

The final document is at `/tmp/wd-eval2/out/old/design.md`. The "Check before you send" items and the cover message in my earlier reply still apply.
