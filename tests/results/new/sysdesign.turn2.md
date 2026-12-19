The system design document is written to `/tmp/wd-eval2/out/new/sysdesign.md`.

**Audience:** The ARB must approve the target architecture by 15 January 2027, so build can start on 1 February. Pak Yusuf's security team reads sections 8, 9 and 11. The tech lead builds from sections 3 to 11.

- **Depth:** Layered. The document is about 3,700 words, and page 1 is about 310 words. The limit for a system design is 5,000 words.
- **Source length:** The source notes had about 2,700 words. The document is longer because the tech lead and the security team needed exact values, tables and controls that the notes only imply.
- **Summary test:** I gave the document to a fresh agent with no other context. It kept the request, the 9-day to under-2-day target, the cost of USD 18,400 against the USD 20,000 cap, the load figures, and all three ARB decisions. It also kept the VeriData date and the core banking API date risk. It dropped the availability and RPO and RTO figures. I did not change the text for these, because they are in the page 1 table and in section 2.5.
- **Layout and length checks:** `doc_check.py` found no wrong sums or counts. I split the two long bullets it flagged and defined the abbreviations it listed. I did not run the separate per-reader check.

**What I assumed or chose:**
- **ARB reader:** I assumed the ARB wants proof that the design meets bank rules and that open items have owners.
- **Security reader:** I assumed the security team is sceptical until it sees the controls and the threat model status.
- **Risk scores:** The source did not score the risks. I added likelihood and impact values and marked them "proposed".
- **Assumption owners:** I proposed owners for the assumptions in section 4.2. The source names none.
- **Decision dates:** I proposed dates for two decisions. The DR site is due before 1 February, and the VeriData owner is due at the ARB meeting. I marked both "proposed". I left the other dates as "not set in the source".
- **Core banking stub:** I proposed building the Account service against a stub of the core banking API contract, because the API arrives four weeks after build starts. I marked it "proposed" in section 4.3.
- **Cuts:** I cut the stakeholder sentiment and the GenAI parking-lot item to a line or two. I kept the 2023 failure to two bullets in section 2.2 and one risk row. The March demo is one row in the timeline.

**What the document does not answer (the source is silent):**
- Secrets management, key rotation, service-to-service authentication, and API versioning rules.
- Whether either DR site meets the 15-minute RPO.
- A date for the Kafka load test.
- Merchant consent for the face match. I raised this as a question in section 11.2.

**Check before you send:**
- Confirm the proposed risk scores, assumption owners and decision dates.
- Confirm the threat model date, "before the ARB". The source gives no exact date.
- The source names Bank Nusantara, Pak Darmawan, Rina Wijaya and VeriData. I used them as given. Confirm the ARB may see them.
- I wrote the authors as "MOP solution team", because the source names no individuals.

**Offer:** Do you want a 2-to-3-line summary above section 1? I did not add one.

**Cover message:**
> The MOP system design is attached. ARB: please approve the target architecture on 15 January, choose the DR site (Batam or Surabaya), and name an owner for the VeriData renewal. Security team: sections 8, 9 and 11. Tech lead: sections 3 to 11.
