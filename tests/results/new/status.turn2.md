I wrote the document to `/tmp/wd-eval-r3/out/final/status.md`. It is an amber status update, and it asks Pak Hendra to escalate the service account request to Reza's manager by 23 December.

- **Who it is for:** Pak Hendra decides. The client project team stays informed.
- **Depth:** brief, one page. I put the status, the date at stake, the blocker and the request in the opening lines. The progress, other risks and next-week sections follow.
- **Mindset assumed:** Pak Hendra reads only the first lines, so the ask comes first. The team does not need the project background, so I cut it.
- **Word counts:** the whole document is 242 words and page 1 is 168. The source is 636 words and the budget was 250. `doc_check.py` found no em dashes, no filler openings and no undefined terms. One bullet is 31 words against the 30-word limit.
- **Summary test:** I did not run it. It needs a fresh model to read the draft, which I did not have here. I checked that the facts I would list as must-keep are in the text:
  - the request, with its owner and date
  - the 15 January go-live date and the three weeks of testing
  - 4,200 customers and 43 users
  - 35 to 12 minutes, with the survey limit of 21 of 43 responses
  - the USD 1,850 cost against a USD 1,200 budget
- **Choices I made:**
  - I rated the status amber, because the source says the date "could be at risk". The source gives no rating.
  - I attributed the foreign currency fix to "the engineering team", because the source names no owner.
  - I left out the greeting, the project history and the closing thanks. I also left out "Phase 2 focuses on integrating with the data warehouse and expanding the pilot". It answers no reader question.
  - I did not add a summary block on top. I can add a 2-3 line one if you want it.

**Check before you send:**
- I added "Indonesian financial regulator" as the gloss for OJK. The source does not say it. Confirm it.
- Confirm the amber rating with Arjun.
- Confirm that Reza's manager is the right escalation target.

**Cover message:**
```
Subject: RM Assistant Week 14: go-live at risk, escalation needed by 23 December

Pak Hendra, the 15 January go-live is at risk. The production service account is still not created and waits on Reza's design review. Could you escalate to Reza's manager by 23 December? Progress, cost and next steps are below for the team.
```
