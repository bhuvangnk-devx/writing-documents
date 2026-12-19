**Who it is for:** The ARB approves the target architecture on 15 January 2027. Pak Yusuf's security team reads section 11.1. The delivery tech lead builds from sections 4 to 10.

The document is at `/tmp/wd-eval3/out/final/sysdesign.md`.

- **Depth:** Layered, using the system design (HLD) template. I did not add a summary block on top. I can add a 2-3 line one if you want it.
- **Mindset I assumed:**
  - The ARB wants to see risk and compliance before it approves.
  - Security wants to see the open threat-model items.
  - The tech lead wants exact stack rules and the failure flow.
- **Length:** 3,500 words in total, against the 5,000-word limit. Page 1 has 297 words, against the 400-word limit. The source had about 3,000 words.
- **Summary test:** I ran it with a fresh model, and I ran the doc_check script. The fresh model kept all the key facts:
  - the ARB decision on 15 January 2027;
  - the core banking API on 28 February, after build starts on 1 February;
  - the VeriData contract that ends in June 2027, with no owner for the renewal;
  - the cost of USD 18,400 against the USD 20,000 cap;
  - the RPO, which depends on the DR site;
  - the unscored risks.
- **Choices I made without asking:**
  - Document control, the assumption owners and the missing due dates read "to add", "owner to confirm" or "date to agree". The source has no values for them.
  - I left out likelihood and impact in the risk table, because the workshop did not score the risks.
  - I added no BRD IDs.
  - I marked the "build against a stub" mitigation for the core banking API as proposed. It is my suggestion, not from the source.
  - The statement that MinIO growth uses up the USD 1,600 headroom in about 10 months is my own calculation. It is labelled as such.
  - I added one line saying the "under 15 minutes of system time" target is untested.
  - I added the glossary entries and mapped the 2023 failure causes to design choices (section 6). The source does not draw that link.
- **Not answered:** The interface protocols for QRIS ID, FircoSoft, NIB OSS, Entra ID and WhatsApp and SMS. The API versioning rules. The CI/CD pipeline. The source does not say, so the document says so.

**Check before you send**
- The document has the names Rina Wijaya, Pak Darmawan and Pak Yusuf. Confirm they are happy to be named in an ARB paper.
- The source has the USD 410,000 vendor quote for Option A. Confirm you can show it to the ARB.
- The mention that the back office fears headcount loss (sections 2.4 and 13). Confirm that you want it in a document the business will read.
- The file `/tmp/wd-eval3/out/final/` also holds files named `design*.md` and `sysdesign.turn1.md`/`turn2.md`. I did not create them. Remove them if they are not yours.

**Cover message**

```
Attached: MOP system design for the ARB. We need the ARB to approve the target architecture on 15 January 2027 so build can start on 1 February. Pak Yusuf's team: section 11.1 is the security design, and we need you to confirm the threat model before the 15th. Tech lead: sections 4 to 10 and 7.2 (failure flow) are for you. Section 15 lists the open decisions, including the DR site and the VeriData renewal owner.
```
