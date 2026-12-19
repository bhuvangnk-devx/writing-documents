**Who it is for:** the ARB approves the target architecture, Pak Yusuf's security team checks the controls, and the delivery tech lead builds from it. The ARB must approve on 15 January 2027 so build can start on 1 February.

**Outline: Merchant Onboarding Platform, system design (HLD)** (for the ARB, which decides; security, which checks it against bank rules; and the delivery tech lead, who builds from it; layered depth; source: 2,173 words; budget: 1,700 words, tightest that holds the source facts)

1. **Executive summary: new modular platform cuts onboarding from 9 to under 2 business days, USD 18,400 a month**: what it is, the chosen option, headline cost and timeline, and the decision needed from the ARB.
2. **Introduction and goals**
   - 2.1 **Scope and business drivers**: 9-day average today, target under 2 days, about 30% of merchants lost, 1,100 to 4,000 applications a day. Out of scope: credit limits, core banking changes, QRIS switching, migrating 260,000 merchants.
   - 2.2 **Quality goals (one table)**: availability, p95 latency, throughput, RPO, RTO, retention and audit. Stated once here.
3. **Functional capabilities**: the 10 capabilities, in one short list.
4. **Constraints, assumptions and dependencies**
   - 4.1 **Constraints**: private OpenShift in Jakarta, OJK data residency, Kong and ESB only, Entra ID with MFA, HSM keys, TLS 1.2 or higher, pen test, Java and Kotlin stack, no Node.js, USD 20,000 cost cap.
   - 4.2 **Assumptions**: the 5 stated assumptions.
   - 4.3 **Dependencies (table)**: core banking API (Rina Wijaya, 28 February 2027, on the critical path), VeriData, MMS 7.2 upgrade, IAM, network.
5. **Solution strategy and alternatives**: Option B (new microservices with Camunda) and why Option A (USD 410,000, 9-month lead time) and Option C (no Indonesian hosting) lost. Camunda over Temporal, with the reason.
6. **Architecture overview (technical detail)**
   - 6.1 **Building blocks (table)**: channels, orchestrator, domain services, Kafka events, data stores.
   - 6.2 **Key flows**: the happy path (under 15 minutes of system time) and the core banking night window with retry rules.
   - 6.3 **Diagram**: one container diagram, only if the source supports it.
7. **Security and compliance (for the security team)**: PDP Law data, HSM encryption, document access through one service, offline tablet storage and 72-hour wipe, OTP flow, and STRIDE threat model status with its open items.
8. **Infrastructure, reliability and cost**: production and DR, the Batam or Surabaya choice and how it affects RPO, cost table (total checked against the USD 20,000 cap), VeriData fees excluded, non-production USD 6,200.
9. **Risks**: VeriData contract ends June 2027 with no clear owner, core banking date, thin Camunda skills, offline attack surface, Kafka quota before Lebaran, stakeholder doubt. Owners only where the source gives them.
10. **Timeline**: ARB gate, build from 1 February, SIT, UAT, pen test, pilot from August 2027, March steering demo.
11. **Decisions needed and open questions**: DR site (infrastructure team and ARB), VeriData renewal owner, web form hosting, iOS in phase 1, retention of OCR fields. Each says who decides. Dates only where the source gives one.

Is this good enough for you? Tell me what to add, drop or move. I will not draft until you confirm.

**What I assumed about reader mindset:**
- The ARB wants cost, risk and the decision up front, and says no if the data residency or the cost cap is unproven.
- The security team wants the controls and the open threat-model items easy to find.
- The tech lead needs exact values, so I keep the components, retry rules and dependency dates exact.

**Left out on purpose:**
- The 2023 failure story beyond one line.
- The "MOP" and "Merchant Go" naming.
- The GenAI parked item.
- The Misc notes, except the Camunda reuse of the loan origination patterns.
