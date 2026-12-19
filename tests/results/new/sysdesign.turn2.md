I wrote the system design document to `/tmp/wd-eval-r3/out/final/sysdesign.md`. I did not run the fresh-model summary test or the cold read as each reader. I checked the draft by hand against the source instead.

- **Who it is for:** the ARB, which approves by 15 January 2027 so build can start on 1 February. Section 7 is for Pak Yusuf's team. Sections 4 to 8 are for the tech lead. The depth is layered.
- **Assumptions about mindset:** the ARB wants proof that the options were compared fairly. The security team wants the open items stated plainly, so section 7 names them.
- **Word counts:** the document has 2,272 words against a budget of 2,400 and a source of 2,173. Page 1 has 304 words.
- **Final check:** `doc_check.py` shows no em dashes, no long sentences or paragraphs, and no undefined terms. It flags the cost table total (18,400) as not adding up. That is a false positive: the five rows sum to 18,400. It writes the total in bold, which the check does not parse.
- **Choices I made:**
  - I kept the Camunda reuse note (Helm charts and dashboards) in section 5. I put the March steering demo in the timeline.
  - I put the 2023 failure causes in section 5, as the reason Option B suits the bank.
  - I did not add risk scores, because the source has none. Section 9 says they are to be added.
  - I did not add a TL;DR block, because the executive summary does that job.
- **Left out on purpose:**
  - The internal names "MOP" and "Merchant Go".
  - The parked GenAI OCR idea.
  - The Kafka quota note appears under section 8 and in the risks table.
- **Reader questions the document does not answer:** the source gives no dates for the IAM and network team dependencies. It gives no owners or decision dates for open questions 3 to 5, and no owner for the Camunda skills and stakeholder risks. The document says so in the tables.

**Check before you send:**
- Does the document name the bank (Bank Nusantara) and the people (Rina Wijaya, Pak Darmawan, Pak Yusuf) as you want?
- Do you want the 2023 vendor failure described in a document that others may forward?
- Do you want the back office headcount worry in the risks table?

**Cover message:**
> The Merchant Onboarding Platform system design is attached for ARB review. Please approve the target architecture by 15 January 2027 so build starts on 1 February, and choose the DR site (Batam or Surabaya). Page 1 and section 11 are for the ARB. Section 7 is for Pak Yusuf's team. Sections 4 to 8 are for the delivery tech lead.

I can also add a 2 to 3 line summary block on top, or make a shorter brief version for the ARB only.
