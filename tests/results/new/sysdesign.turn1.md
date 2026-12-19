**Who it is for and what they must do:** The ARB decides whether to approve the target architecture by 15 January 2027, so build can start on 1 February. Pak Yusuf's security team checks the security design. The delivery tech lead builds from it.

**Outline: Merchant Onboarding Platform (MOP) system design** (HLD for the ARB; layered depth, about 3,000 words in total, page 1 about 400 words)

Document control: version, status, authors, reviewers, approvers.

1. **Executive summary: approval requested by 15 January 2027**
   - What MOP does, the choice of Option B (new services on OpenShift with Camunda 8), and the target of under 2 business days against 9 today.
   - The key numbers (USD 18,400 a month against the USD 20,000 cap) and the three decisions the ARB must make.
2. **Introduction and goals**
   - 2.1 Purpose and scope: what is in phase 1. Out of scope: credit limits, core banking changes, QRIS switching, and migrating the 260,000 existing merchants.
   - 2.2 Business drivers: 9-day onboarding, roughly 30% of merchants lost, digital-bank competitors.
   - 2.3 Goals and non-goals.
   - 2.4 Readers and what each needs: ARB, security team, tech lead. This points each reader to their sections.
   - 2.5 Quality goals with measures: availability, p95 under 800 ms, 4,000 applications a day, RPO 15 minutes, RTO 4 hours.
3. **Requirements summary**
   - 3.1 Key capabilities, as a short table.
   - 3.2 Non-functional requirements with targets, including 10-year retention and audit logging.
4. **Constraints, assumptions and dependencies**
   - 4.1 Constraints: bank private OpenShift, OJK data residency, Kong and ESB only, Entra ID with MFA, HSM keys, Java 17 with Spring Boot, no Node.js in production, cost cap.
   - 4.2 Assumptions: each with an owner and what changes if it is false (for example VeriData rate limit, MMS 7.2 upgrade, pen test vendor in May).
   - 4.3 Dependencies: what we need, from whom, by when (core banking API by 28 February 2027, owner Rina Wijaya).
5. **Context and scope**
   - 5.1 System context diagram: merchants, RMs, back office, and the external systems.
   - 5.2 External interfaces table: system, direction, data, protocol, owner.
6. **Solution strategy and alternatives considered**
   - Why Option B. Why not Option A (USD 410,000, 9-month lead time, no mobile capture) or Option C (no Indonesian private-cloud hosting).
   - Why Camunda rather than Temporal.
7. **Architecture overview** (for the tech lead)
   - 7.1 Container view: channels, BFF, orchestrator, domain services, Kafka, data stores.
   - 7.2 Key flows: the happy path (low risk, under 15 minutes of system time) and the failure case (core banking available only 05:00 to 23:00, three retries, then a human task).
8. **Data architecture**: stores, data classification, 10-year retention, residency including backups.
9. **Integration and APIs**: Kong and ESB rules, events, idempotency, error handling and retries.
10. **Infrastructure and deployment**: Jakarta production, DR site (undecided), environments, reuse of the loan origination Camunda patterns.
11. **Cross-cutting concerns**
    - 11.1 Security (for Pak Yusuf's team): identity, encryption and keys, document access, offline tablet storage with 72-hour wipe, OTP flow, threat model status and open items.
    - 11.2 Privacy and compliance: PDP Law, POJK 11/2022.
    - 11.3 Reliability and disaster recovery: how the DR site choice affects RPO.
    - 11.4 Performance and scalability: peak load, the Kafka quota risk, the load test.
    - 11.5 Cost: the running cost table and non-production cost.
12. **Risks**: a table with ID, risk, likelihood, impact, mitigation and owner.
    - The source has not scored the risks. I will mark the likelihood and impact values as "proposed".
13. **Implementation and timeline**: build from 1 February, SIT in June, UAT in July, pen test in May, pilot in Jakarta and Surabaya from August 2027.
14. **Decisions and approvals needed**: each with an owner and a due date.
    - ARB: approve the target architecture and choose the DR site (Batam or Surabaya).
    - Who owns the VeriData renewal (contract ends June 2027).
    - Web form hosting: public CDN or the bank's own servers.
    - Whether OCR-extracted fields follow the 10-year retention rule.
    - Whether iOS is needed in phase 1.
15. **Glossary**: KYC, PEP, QRIS, BFF, RPO, RTO, and the others.
- **Appendix A**: capacity and cost calculation.
- **Appendix B**: assumptions and sources.

**What I will cut:** the 2023 failure story (one line only, as the reason for loose coupling and clear ownership), the stakeholder sentiment notes, the GenAI parking-lot item, the March demo, and the naming note.

**What I assumed about the readers:**
- The ARB wants evidence that the design meets the bank's own constraints and that the open items have owners.
- The security team is sceptical until it sees the threat model status and the offline-storage controls.
- The tech lead needs exact values.

**Gaps and conflicts in the source:**
- Nobody owns the DR choice or the VeriData renewal. I will list both as decisions, not pick an owner.
- The RPO of 15 minutes depends on the DR site, which is not chosen.
- The core banking API date (28 February) falls after build starts (1 February). I will flag it as a critical-path dependency.

Is this good enough for you? Tell me what to add, drop or move. I will draft after you confirm.
