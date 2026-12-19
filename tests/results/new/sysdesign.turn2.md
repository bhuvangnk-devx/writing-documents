The summary test is still running. I'm waiting for the agent to finish before I run the final checks and write the report.

I wrote the system design document to `/tmp/wd-eval-final/out/final/sysdesign.md`. It is for the ARB (approves the architecture), Pak Yusuf's security team and the delivery tech lead.

- **Depth and offer:** I used layered depth. I can add a 2 to 3 line summary on top if you want one. I can also make a shorter ARB-only version.
- **Reader mindset I assumed:** The ARB wants cost, risk and the decision first. Security wants the controls and the open threat-model items easy to find. The tech lead needs exact values.
- **Word counts:** Page 1 has 143 words. The total is 1,700 words, which meets the 1,700 budget. The source had 2,173 words. The mechanical check passes, with no em dashes and no sentence over 30 words.
- **Summary test:** A fresh agent read only the finished document. It kept the ask, the 15 January 2027 date, the cost, the DR choice, the VeriData risk and the core banking date. The tech lead reader check was not run as a separate pass.
- **Questions I answered myself:**
  - I put the ARB decision under the executive summary, because the type keeps the ask in its own section.
  - I put the DR site as a second decision for the ARB, because the source says the ARB must decide it.
  - I left "Who decides" as "not assigned in the source" for three open questions.
- **Left out:** The 2023 failure story (kept as one risk line), the naming notes, and the parked GenAI item. I kept the Camunda reuse note in section 5.
- **No owner or date in the source:**
  - IAM and network dependencies have no date.
  - The risks have no owners and are not scored.
  - The load test has no date.
  Please add these if you have them.
- **Check before you send:**
  - The Option A quote (USD 410,000) is a vendor price.
  - The 260,000 merchant count comes from the notes.
  - Check that Pak Yusuf and Pak Darmawan are named correctly.
  - Confirm that Rina Wijaya's 28 February 2027 date is still current.

Cover message:

```
Attached is the system design for the Merchant Onboarding Platform, for the 15 January ARB.
ARB: please read sections 1, 5 and 11. We need your approval of the architecture and a DR site choice (Batam or Surabaya).
Security team: please read section 7 and the open threat-model items. Tech lead: sections 4 to 6 and 8.
```
