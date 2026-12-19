I wrote the system design document to `/tmp/wd-eval2/out/old/sysdesign.md`.

**Who it is for:** The ARB approves the architecture and takes four decisions by 15 January 2027. Pak Yusuf's team checks sections 3, 7 and 8. The tech lead builds from sections 5, 6, 9 and 11. The depth is Layered.

**What I assumed about the readers**
- The ARB wants the decisions and the limits first, and says no to hidden risk.
- The security team wants exact controls and the real status of the threat model.
- The tech lead wants flows, stores and dates.

**Choices I made (you said to decide)**
- I put four ARB decisions on page 1: architecture approval, DR site, CDN placement and the VeriData renewal owner.
- I added two open questions the source does not answer, both as questions:
  - Is the DR environment inside the USD 18,400?
  - How are high-risk applications handled?
- I wrote "VeriData ends June 2027, before the August pilot" in the risk table. The source does not say this directly, but both dates are in it.
- I derived that the cost cap is reached after about 11 months if only MinIO grows. The document marks this "derived".
- I wrote "Not named in sources" or "Date to set by ARB" wherever an owner or date was missing. I invented none.
- I did not score the risks. The source says they are unscored.
- I left out the 2023 history beyond one paragraph, the headcount worry as a design fact, the GenAI idea (one line in non-goals), the naming note and the March demo (one line in the plan).

**Length:** 3,328 words (about 17 minutes). Page 1 is 443 words (about 2 minutes). The source was about 2,700 words. The document is longer because the tech lead and the security team needed exact tables, the glossary and the cost and risk detail. The source did not have these in usable form.

**Checks**
- `doc_check.py` finds no wrong sums, no long paragraphs and no filler.
- The cost total of 18,400 is correct.
- The summary test with a fresh agent kept the request, the four decisions, the cost, the dates and the main risks. It dropped the DR-site/RPO link and the "threat model draft" detail, but both are in the body and in the open items.
- I did not run the separate per-reader agent check.

**Check before you send**
- Add the authors, reviewers and approvers in the document control table.
- Confirm that the STRIDE draft will be ready for 15 January.
- Confirm that the DR environment cost is included in the USD 18,400.
- Name owners for the iOS and OCR retention questions.

**Cover message**
> Attached: the system design for MOP. The ARB needs to approve the architecture by 15 January 2027 so build starts on 1 February, and choose the DR site (Batam or Surabaya). Page 1 has the four decisions. Pak Yusuf's team: see sections 3, 7 and 8. Tech lead: see sections 5, 6, 9 and 11.

Do you want a 2-3 line summary at the top of the document? I did not add one.
