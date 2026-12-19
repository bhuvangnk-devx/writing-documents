Written to `/tmp/wd-eval2/out/new/status.md`.

**Who it is for:** Pak Hendra, the sponsor who decides, and the client project team. After reading, Pak Hendra must escalate the service account request to Reza's manager by 23 December.

- **Depth:** brief, one layer. The document is 245 words, including the header and headings. Page 1 is 105 words. That is about 45 words over the 200-word ceiling for a status update. The overage is the Progress and Risks sections, which the project team needs. The source was about 480 words.
- **Mindset I assumed:** Pak Hendra is busy and senior and cares about the date and his own action, so both lead the email. The project team needs the detail, so the Risks and Progress sections stay.
- **Questions I answered myself:**
  - **Status:** I rated it amber, because the go-live is at risk but not yet missed. The source gives no rating.
  - **Missing owners and dates:** I left out owners and dates the source does not give. The foreign currency fix says "No fix date yet". Ibu Ratna's review says "Review date to agree".
  - **Terms:** I defined RMs and OJK in the text. I wrote "AI model cost" instead of "LLM cost", because the source gives no reason to use the technical term.
  - **Cuts:** I cut the greeting, the Background section, the thanks and the "Survey ran last Friday" detail.
- **Reader questions not answered:** the source has no fix date for the foreign currency issue and no date for Ibu Ratna's review. I did not invent them.
- **Checks:** `doc_check.py` is clean. It flagged no filler, long sentences, vague words or count errors. The scan check passes: the status, the date and the request are in the first paragraph and the first list. I did not run the fresh-model summary test or the separate-agent reader check. I checked every number against the source by hand instead.
- **Check before you send:**
  - Confirm amber with Arjun.
  - Confirm that "Compliance fears recommendations may count as financial advice" is fine to show the client. I softened the source wording.
  - Confirm that naming Reza and his manager is acceptable in a client email.
- **Offer:** I can add a 2-3 line summary on top. The status paragraph already works as one, so I did not add it.

**Cover message:**
```
Pak Hendra, the RM Assistant go-live on 15 January is at risk. The production service account is still not created. Could you escalate it to Reza's manager by 23 December? Details below. Project team: progress, risks and next steps are in the update.
```
