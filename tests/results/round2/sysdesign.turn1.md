**Who it is for:** The ARB approves the target architecture. Pak Yusuf's security team checks the security design. The delivery tech lead builds from it.

Step 2 of the skill requires you to confirm the outline before I draft. I have not written any section yet.

**Outline: Merchant Onboarding Platform (MOP) system design for the ARB**
Type: system design (HLD). Layered depth, about 3,500 words, under the 5,000-word limit. Page 1 is under 400 words. The ARB decision comes first, and the security and build sections are labelled for their readers.

**Document control**: version, status, authors, reviewers. The source gives no author names or version history, so these stay blank for you to fill.

1. **Executive summary**: what MOP does, the 9-day to under-2-day goal, the chosen design (Option B on OpenShift), the main numbers (USD 18,400 a month against the USD 20,000 cap; 99.5% availability), and the decision needed on 15 January 2027.
2. **Introduction and goals**
   - 2.1 Purpose and scope: what this document covers. Out of scope: credit limits, core banking changes, QRIS switching, migrating the 260,000 existing merchants.
   - 2.2 Business context and drivers: 9 business days today, about 30% of merchants lost, 1,100 applications a day growing to 4,000 at peak.
   - 2.3 Goals and non-goals.
   - 2.4 Stakeholders and concerns: the ARB, Pak Yusuf's team, the delivery tech lead, the SME unit (Pak Darmawan) and the back office.
   - 2.5 Quality goals and requirements: one table with the availability, p95, throughput, RPO, RTO, retention and audit numbers.
3. **Functional requirements summary**: the 10 capabilities in a short table. The source has no BRD IDs, so I will not invent any.
4. **Constraints, assumptions and dependencies**
   - 4.1 Constraints: private OpenShift in Jakarta, OJK data residency, Kong and ESB only, Entra ID with MFA, HSM keys, Java 17 and Spring Boot, no Node.js in production, the USD 20,000 cap.
   - 4.2 Assumptions: the five from the source, each with an owner and what changes if it is false. The source gives no owners, so I will mark them "owner to confirm".
   - 4.3 Dependencies: core banking API (Rina Wijaya, 28 February 2027), VeriData, MMS 7.2 upgrade, IAM, network.
5. **Context and scope**: system context diagram and an external interfaces table (system, direction, data, owner).
6. **Solution strategy**: the main choices and the reason for each (Camunda, Drools, Kafka, Java and Spring Boot).
7. **Architecture overview (technical detail for the tech lead)**
   - 7.1 Container view: channel layer, orchestrator, 8 domain services, events and data.
   - 7.2 Key flows: the happy path (target under 15 minutes of system time), and the failure case. Core banking is open 05:00 to 23:00, then the orchestrator retries 3 times and raises a human task.
8. **Data architecture**: stores, classification, residency, 10-year retention. The OCR-field retention rule is an open question.
9. **Integration and APIs**: Kong and ESB rules, VeriData, MMS, error handling and retries.
10. **Infrastructure and deployment**: production on OpenShift in Jakarta, the DR site, environments.
11. **Cross-cutting concerns**
    - 11.1 Security (for Pak Yusuf's team): identity, encryption, document access, offline tablet storage with the 72-hour wipe, OTP flow, STRIDE status, pen test.
    - 11.2 Privacy and compliance: PDP Law (UU 27/2022), POJK 11/2022.
    - 11.3 Reliability and disaster recovery: RPO and RTO against the DR site choice.
    - 11.4 Performance and scalability: peak load, the Lebaran Kafka quota risk.
    - 11.5 Cost: the line-by-line table and the non-production cost.
12. **Alternatives considered**: Options A and C with the reason and number for each, and Temporal against Camunda. The GenAI extraction idea is parked, so it appears as one line.
13. **Risks**: a table of the 6 risks from the source with the VeriData contract first. The source gives no likelihood or impact scores, so I will leave those columns out and mark the risks as not yet scored.
14. **Implementation and timeline**: 3 build increments from 1 February, pen test in May, SIT in June, UAT in July, pilot in August 2027.
15. **Decisions needed and open questions**: who, what, by when, one per line.
    - ARB approves the target architecture by 15 January 2027.
    - ARB and the infrastructure team pick the DR site (Batam or Surabaya).
    - The SME unit or procurement owns the VeriData renewal, before the contract ends in June 2027.
    - Public CDN or bank web servers for the web form.
    - iOS in phase 1.
    - OCR-field retention.
    - Several due dates are missing in the source. I will list them as "date to agree".
16. **Glossary**: KYC, QRIS, BFF, BPMN, RPO and RTO, and the others. Defined at first use too.

I will leave out these sections: the history of the 2023 failure beyond one line, the Misc notes, and the template sections for ADR text and traceability. The source has no facts for them.

Is this good enough for you?
