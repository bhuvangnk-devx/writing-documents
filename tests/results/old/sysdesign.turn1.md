**Who it is for:** The ARB decides whether to approve the target architecture on 15 January 2027. Pak Yusuf's security team checks it against bank rules. The delivery tech lead builds from it. The depth is Layered: page 1 works alone for the ARB, then labelled sections for security and the tech lead. It is about 2,500 to 3,000 words, against about 2,700 in the source.

**Outline: Merchant Onboarding Platform (MOP), system design for the Architecture Review Board**

*Document control*: version, status, authors, approvers (ARB), change history. I will not invent the names. You add them.

1. **Executive summary and decisions needed from the ARB**: what MOP does, the chosen design (microservices with a Camunda workflow on the bank's OpenShift), the main numbers (9 days to under 2 days, USD 18,400 against the USD 20,000 cap), and the approvals needed by 15 January.
2. **Introduction and goals**
   - 2.1 Purpose, scope and non-goals: out of scope are credit limits, core banking changes, QRIS switching and migrating 260,000 existing merchants.
   - 2.2 Business context: 9 business days today, a target under 2, about 30% of merchants lost, 1,100 applications a day now and 4,000 at peak.
   - 2.3 Stakeholders and what each needs from this document.
   - 2.4 Quality goals: availability, p95 under 800 ms, RPO 15 minutes, RTO 4 hours, 10-year retention, full audit trail.
3. **Constraints, assumptions and dependencies**: the bank's private OpenShift, Indonesian data residency (POJK 11/2022), Kong and the enterprise service bus (ESB), Entra ID with MFA (multi-factor authentication), HSM (hardware security module) keys, no Node.js in production. Each assumption has an owner and what changes if it is false. Each dependency has a date, for example the core banking API from Rina Wijaya by 28 February 2027.
4. **Solution strategy and alternatives considered**: Option B against Option A (USD 410,000, 9 months, no mobile) and Option C (no Indonesian hosting). Camunda against Temporal.
5. **Architecture overview**
   - 5.1 System context: users and external systems (VeriData, Dukcapil, FircoSoft, core banking, MMS).
   - 5.2 Container view: channels, BFF (backend-for-frontend), orchestrator, 8 domain services, Kafka, data stores.
   - 5.3 Key flows: the happy path (under 15 minutes of system time) and the core banking night window failure case (05:00 retry, 3 retries, then a human task).
6. **Data architecture**: data stores, document classification, retention, residency, including the open question on OCR-extracted fields.
7. **Infrastructure, deployment and cost**: production, DR site options, and the monthly cost table (the sum is checked by script). Non-production costs are shown separately (USD 6,200 a month).
8. **Security and compliance (for Pak Yusuf's team)**: identity, encryption and HSM, PDP Law handling of KTP images, the offline tablet design (72-hour wipe), the OTP flow, the pen test plan and the status of the STRIDE threat model, with the two open items named.
9. **Reliability and performance**: availability, RPO and RTO, and how the DR site choice changes the RPO. Peak load, Lebaran spikes and the shared Kafka quota.
10. **Risks**: a table with ID, risk, impact, mitigation and owner. The first risk is the VeriData contract ending June 2027 with no owner for the renewal. I will mark the scores "proposed", because the source says they are not scored yet.
11. **Delivery plan**: build from 1 February, SIT in June, UAT in July, pen test in May, pilot in Jakarta and Surabaya from August 2027.
12. **Open questions and approvals**: each with an owner and a date. These are the DR site (Batam or Surabaya), the VeriData renewal owner, the public CDN against the bank's web servers, iOS in phase 1, and OCR field retention.
13. **Glossary and references**: for terms such as BFF, RPO, RTO, STRIDE, QRIS, KTP, NPWP, NIB and OSS.

**Left out on purpose:** the story of the 2023 failure (kept to one line in the risks), the back office headcount worry (not a design fact), the GenAI parked idea (one line in non-goals), the naming note and the March demo.

Is this good enough for you? Tell me what to add, drop or move. I will draft after you confirm.
