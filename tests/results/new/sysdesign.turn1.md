The document is for the Architecture Review Board (ARB). After reading, the ARB approves the target architecture by 15 January 2027, so build starts on 1 February. Pak Yusuf's security team reviews the security section. The tech lead builds from the detail.

**Outline: Merchant Onboarding Platform system design (HLD)** (layered depth, for the ARB which approves, Pak Yusuf's security team which checks it against bank rules, and the tech lead who builds it; source: 2,173 words; budget: about 2,400 words in total, page 1 under 400, because the source is dense notes and the HLD ceiling is 5,000)

1. **Executive summary: approve Option B (new microservices on OpenShift) by 15 January 2027**: what the system does, the 9-day to under-2-day target, cost of USD 18,400 a month against the USD 20,000 cap, and the decisions needed. Two caveats sit beside the dates: the VeriData contract ends June 2027 with no owner for the renewal, and the core banking API date (28 February 2027) is on the critical path.
2. **Introduction and goals**
   - 2.1 **Scope and business drivers**: the paper process, 9 business days today, about 30% of merchants lost, and the volumes (1,100 a day now, 4,000 at peak). Phase 1 scope and the out-of-scope list.
   - 2.2 **Quality goals (one table)**: availability, p95 latency, throughput, RPO, RTO, retention and audit. The numbers appear only here.
3. **Functional requirements summary**: the ten capabilities, in one list.
4. **Constraints, assumptions and dependencies**
   - 4.1 **Constraints**: private OpenShift in Jakarta, OJK data residency including backups, Kong and ESB only, Entra ID with MFA, HSM and TLS 1.2, pen test, stack, USD 20,000 cap.
   - 4.2 **Assumptions**: five items, including Android 12 tablets and the 50 requests a second VeriData limit.
   - 4.3 **Dependencies**: a table of what we need, who owns it and the date (core banking, VeriData, MMS 7.2, IAM, network).
5. **Solution strategy and alternatives considered**: Options A, B and C with the reason each lost or won (USD 410,000 and 9 months; OJK residency). Camunda against Temporal, and why.
6. **Architecture overview**
   - 6.1 **Building blocks**: channels, orchestrator, domain services, Kafka events, data stores. This is for the tech lead.
   - 6.2 **Key flows**: the happy path (under 15 minutes of system time), the core banking night window with retry at 05:00, and the 3-retry failure path.
7. **Security and compliance (for Pak Yusuf's team)**: data classification under the PDP Law, encryption with HSM keys, document access rules, RM tablet storage (wipe after sync or 72 hours), identity, and the STRIDE draft status with its two open items (offline storage and the merchant OTP flow).
8. **Infrastructure, reliability and cost**: production and DR set-up, the Batam or Surabaya choice and its effect on RPO, and a cost table with exclusions and the non-production USD 6,200.
9. **Risks**: six risks with owners where the source gives them. These are not scored.
10. **Implementation and timeline**: ARB gate, build increments, pen test in May, SIT, UAT, pilot from August 2027, and the March steering committee demo.
11. **Open questions and decisions needed**: the ARB decides the DR site. The owner of the VeriData renewal is open. Also open: CDN or bank web servers for the web form, iOS in phase 1, and whether OCR fields keep for 10 years.

Appendix: none. There is no glossary, because inline definitions are enough.

I left out the naming note ("MOP" and "Merchant Go"). I also left out the GenAI OCR idea, which is parked. I will mention the Camunda pattern reuse in section 5 only if it fits there. The source gives no risk scores, so section 9 has no likelihood or impact columns.

I assumed the ARB wants proof that the options were compared fairly, and that Pak Yusuf's team wants the unresolved security items stated plainly. I also assumed the tech lead reads sections 4 to 8 closely.

Is this good enough for you? Tell me what to add, drop or move.
