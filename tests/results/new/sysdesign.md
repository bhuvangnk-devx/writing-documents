# Merchant Onboarding Platform: system design

For the Architecture Review Board (ARB), the security team (Pak Yusuf) and the delivery tech lead. Status: working draft v0.7 for ARB review.

## 1. Executive summary

Bank Nusantara's SME banking unit needs a digital onboarding platform for merchants who want a QRIS (national QR payment) acquiring account and a business current account. Today the process is mostly paper and takes 9 business days on average. The business target is under 2 business days for straightforward cases. The SME unit estimates it loses about 30% of merchants who start the process.

The solution team chose Option B: new microservices on the bank's private OpenShift platform, with a Camunda 8 workflow engine. Section 5 explains why Options A and C lost.

| Item | Value |
|---|---|
| Production running cost | About USD 18,400 a month, under the USD 20,000 cap (section 8) |
| Non-production cost | About USD 6,200 a month, on the project budget |
| Build start | 1 February 2027 |
| Pilot | August 2027, in Jakarta and Surabaya; full rollout depends on pilot results |

**Decisions needed from the ARB:**

1. Approve the target architecture by the ARB review on 15 January 2027, so build can start on 1 February.
2. Choose the disaster recovery (DR) site, Batam or Surabaya, with the bank's infrastructure team. The choice sets the replication design and the recovery point.

**Two risks can break these dates and targets:**

- Core banking must expose a customer-create and account-open API on Kong (the bank's API gateway). Rina Wijaya committed to 28 February 2027. Without it, system integration testing (SIT) slips.
- The VeriData contract ends in June 2027. Procurement has not started a renewal, and the owner is unclear: procurement says it is the SME unit's call.
- If the contract lapses, eKYC (electronic identity check) stops. Every application then goes to manual review, and the 2-day target fails.

## 2. Introduction and goals

### 2.1 Scope and business drivers

A merchant today is a small shop, a restaurant or an online seller. The relationship manager (RM) collects documents: KTP (national ID), NPWP (tax number), NIB (business licence), photos of the premises and bank statements.

The RM scans them and emails them to the back office in Surabaya. The back office keys the data into core banking and the merchant management system (MMS) separately. Compliance then screens the merchant by hand, and the account opens.

Two digital banks onboard merchants on the same day. The bank is losing merchants to them.

| Volume | Value |
|---|---|
| Applications a day today | About 1,100, all regions |
| Applications a day at peak (end of month, before Lebaran) | 4,000 (business plan) |
| Concurrent RM and back-office users at peak | About 120 |
| Share of applications arriving 10:00 to 13:00 | About 40% |

**Out of scope for phase 1:** credit limit setting for merchant loans (a separate initiative), changes to core banking, QRIS switching, and migration of the 260,000 existing merchants.

### 2.2 Quality goals

These numbers were agreed in workshop 3. Other sections point here.

| Goal | Target |
|---|---|
| Availability | 99.5% in business hours (07:00 to 22:00 WIB), 99% otherwise |
| Performance | p95 (95th percentile) API response under 800 ms for the backend-for-frontend (BFF) service, excluding VeriData calls |
| Throughput | 4,000 applications a day and 120 concurrent users, with 2x headroom |
| RPO (maximum data loss) | 15 minutes |
| RTO (maximum time to restore) | 4 hours |
| Retention | Application data and documents kept 10 years after the relationship ends, per the bank's records policy |
| Audit | Every status change and human decision logged with user, time and reason |
| End-to-end time | Under 15 minutes of system time for a low-risk case; manual review of medium-risk cases fits within the 2-day target |

## 3. Functional requirements summary

1. RM mobile app on Android tablets, with offline capture because some markets have poor signal.
2. Merchant self-service web form for online sellers, pre-filled from NIB OSS (Online Single Submission) data where possible.
3. Document OCR (text extraction from images) for KTP, NPWP and NIB.
4. eKYC: liveness check and face match against Dukcapil (the civil registry) through the vendor VeriData.
5. Screening against sanctions, PEP (politically exposed persons) and the bank's internal watchlist.
6. Rules-based risk scoring (low, medium, high) that decides straight-through processing or manual review.
7. Back-office work queue for manual review cases.
8. Account creation in core banking (customer and current account), merchant creation in MMS, and QRIS merchant ID generation.
9. Notifications to the merchant (WhatsApp and SMS) and to the RM.
10. Reporting for the SME business team, and an audit trail for compliance.

## 4. Constraints, assumptions and dependencies

### 4.1 Constraints

| Area | Rule |
|---|---|
| Hosting | Anything holding customer data runs on the bank's private OpenShift in the Jakarta data centre. Public cloud is allowed only for non-customer-data workloads (such as notification templates and static web assets), after a separate approval. |
| Data residency | OJK (the financial regulator) rule POJK 11/2022 requires the electronic system, data centre and DR centre to be in Indonesia. The bank reads this to mean customer data, including backups, never leaves Indonesia. |
| Core banking access | All integration goes through Kong, and through the enterprise service bus (ESB) for older systems. No direct database access. |
| Identity | Staff use the bank's Azure AD (Entra ID) with MFA (multi-factor authentication). Merchants authenticate with an OTP (one-time password) sent to their phone. |
| Security standard | Encryption at rest with keys in the bank's HSM (hardware security module), TLS 1.2 or higher, and a pen test by the bank's approved third party before go-live. |
| Stack | Java 17 and Spring Boot for backend services (bank preference). Kotlin for mobile. Bank operations does not support Node.js in production. |
| Cost | Production infrastructure running cost capped at USD 20,000 a month. |

### 4.2 Assumptions

- RMs keep their current Android tablets (Android 12 or later). No new hardware.
- VeriData's API rate limit of 50 requests a second is enough for peak load.
- The risk team owns the Drools rules after go-live.
- The MMS upgrade to 7.2 happens in January 2027.
- The bank's pen test vendor is available in May 2027.

### 4.3 Dependencies

| Dependency | What we need | Owner and date |
|---|---|---|
| Core banking team | Customer-create and account-open API on Kong (today only on the ESB). Critical path: without it the Account service has no real interface to build against. | Rina Wijaya, core banking product owner; 28 February 2027 |
| VeriData | Liveness and Dukcapil face match API. Contract ends June 2027. | Renewal owner not agreed (section 11) |
| MMS vendor | Merchant creation API. It exists in version 7.2. The bank runs 7.0. | Upgrade planned for January 2027 |
| Bank IAM team | Entra ID app registrations and role groups | No date given |
| Bank network team | Firewall rules for VeriData and Dukcapil endpoints | No date given |

## 5. Solution strategy and alternatives considered

The team considered three options in workshop 2 and chose Option B.

| Option | Result | Reason |
|---|---|---|
| A: extend the existing MMS (vendor product) with custom screens | Rejected | The vendor roadmap does not support mobile capture. The customization quote is about USD 410,000 with a 9-month lead time. |
| B: new microservices on OpenShift with an orchestration engine | **Chosen** | Modular, event-driven, fits the bank's stack and private cloud. |
| C: buy a SaaS onboarding platform | Rejected | None of the three shortlisted vendors can host in Indonesia on the bank's private cloud. This conflicts with the OJK data residency rule. |

An earlier attempt in 2023 with a different vendor was shelved after its pilot. It was one monolith on the bank's on-prem WebSphere stack. It could not keep up with KYC vendor changes.

The team's view is that three causes combined: tight coupling, no clear ownership on the bank side, and business rules in stored procedures that nobody wanted to change. Option B answers these with separate services, a visible workflow, and rules held outside the code (Drools).

**Workflow engine:** the team chose Camunda 8 over Temporal. The bank's architecture team prefers Camunda because the operations team already runs it for the loan origination system. The team will reuse that deployment's Helm charts and monitoring dashboards.

## 6. Architecture overview

### 6.1 Building blocks

| Block | Design |
|---|---|
| Channel layer | RM app (Kotlin, offline-first, encrypted local storage, syncs when online). Merchant web form (React, served from the bank's CDN). Both call a backend-for-frontend (BFF) service. |
| Onboarding orchestrator | Camunda 8, self-managed on OpenShift. Each application is one BPMN (business process notation) process instance. It gives the business team a visible process, timers for SLAs and human tasks for the manual review queue. |
| Domain services (Spring Boot) | **Application**: owns the application record. **Document**: stores documents in MinIO (the bank's S3-compatible object store) and calls OCR. **KYC**: wraps VeriData. **Screening**: wraps the bank's existing FircoSoft engine. **Risk scoring**: rules in Drools, so the risk team changes rules without a release. **Account**: calls core banking through Kong. **Merchant**: calls MMS and the QRIS ID generator. **Notification**: sends WhatsApp and SMS. |
| Events | Kafka (the bank's shared cluster) carries domain events such as ApplicationSubmitted, KycCompleted, ScreeningCompleted and AccountOpened. The orchestrator listens to events and sends commands. |
| Data | PostgreSQL 15, one database per service, on the bank's managed Postgres on OpenShift. MinIO for documents. Redis for sessions and idempotency keys. Reporting data flows through Kafka to the bank's data lake. We only publish the events. |

### 6.2 Key flows

**Happy path (low risk):**

1. The RM submits the application.
2. The Document service runs OCR.
3. The KYC service calls VeriData for liveness and Dukcapil face match (typically 6 to 20 seconds).
4. The Screening service checks the lists.
5. The Risk scoring service decides low risk.
6. The Account service creates the customer and account in core banking.
7. The Merchant service creates the merchant and the QRIS ID.
8. The Notification service sends the WhatsApp message.

**Core banking night window:** online account creation works only 05:00 to 23:00, because of a nightly batch window. The orchestrator holds an application approved at night with a timer and retries at 05:00.

**Core banking error:** the orchestrator retries 3 times with backoff. It then raises a human task for the back office.

## 7. Security and compliance

This section is for Pak Yusuf's team. Constraints are in 4.1.

- **Data classification:** documents, KTP images in particular, are sensitive personal data under the PDP Law (UU 27/2022).
- **Encryption at rest:** documents in MinIO are encrypted with keys in the HSM.
- **Document access:** only through the Document service, with role checks.
- **RM tablets:** the app stores captured documents encrypted. It wipes them after a successful sync, or after 72 hours.
- **Identity:** staff use Entra ID with MFA. Merchants use phone OTP.
- **Audit:** see 2.2.

**Threat model status:** the bank's security team requires a threat model before the ARB. A draft STRIDE analysis (a method for listing threats by type) exists. Two items are open: offline storage on tablets, and the merchant OTP flow. Lost tablets raise the attack surface.

**Open for security to confirm:** whether OCR-extracted fields follow the 10-year retention rule (section 11).

## 8. Infrastructure, reliability and cost

Production runs on the bank's OpenShift cluster in the Jakarta data centre. The DR environment runs in a second Indonesian region. The bank has two DR sites and has not chosen one for this platform.

| DR site | Advantage |
|---|---|
| Batam | More spare capacity |
| Surabaya | Lower latency to the back office |

The choice matters because Kafka and Postgres streaming replication must target the chosen site, and the RPO (2.2) depends on it.

**Performance:** load before Lebaran could exceed the shared Kafka cluster's quota. The platform team has asked for a load test.

**Production monthly cost** (sizing sheet v3):

| Item | USD a month |
|---|---|
| OpenShift capacity charge-back | 9,800 |
| Managed Postgres | 3,100 |
| MinIO storage (grows about USD 150 a month) | 1,200 |
| Camunda enterprise licence | 2,700 |
| Monitoring and logging | 1,600 |
| **Total** | **18,400** (cap: 20,000) |

VeriData per-check fees are not included. They sit on the business budget. Non-production environments (dev, SIT, UAT) add about USD 6,200 a month on the project budget.

## 9. Risks

The workshop board has not yet scored these risks. Likelihood and impact are to be added.

| Risk | Detail | Owner |
|---|---|---|
| VeriData contract lapse | Contract ends June 2027. A lapse sends every application to manual review and breaks the 2-day target. | Not agreed (SME unit or procurement) |
| Core banking API late | Due 28 February 2027. It is on the critical path for SIT. | Rina Wijaya (commitment) |
| Thin Camunda skills | Only two delivery engineers have production experience. | Not stated |
| Offline capture | More attack surface through lost tablets. | Security review (section 7) |
| Kafka quota | Peak load may exceed the shared cluster quota. | Platform team asked for a load test |
| Stakeholder doubt | The 2023 failure made some stakeholders sceptical. The back office team worries about losing headcount. | Not stated |

## 10. Implementation and timeline (indicative)

| Date | Milestone |
|---|---|
| 15 January 2027 | ARB review (next gate) |
| 1 February 2027 | Build starts, in three increments through May |
| 28 February 2027 | Core banking API due |
| March 2027 | Demo of RM app capture flow to the steering committee (requested by Pak Darmawan) |
| May 2027 | Pen test, in parallel with build |
| June 2027 | SIT. VeriData contract ends. |
| July 2027 | UAT |
| August 2027 | Pilot in Jakarta and Surabaya |

## 11. Open questions and decisions needed

No decision date is set for items 2 to 5. Item 1 is needed at the ARB on 15 January 2027.

| # | Question | Who decides |
|---|---|---|
| 1 | DR site: Batam or Surabaya? | Bank infrastructure team and the ARB |
| 2 | Who owns the VeriData renewal? | SME unit or procurement (not agreed) |
| 3 | Does the merchant web form go on the public CDN (needs a separate public cloud approval) or on the bank's own web servers? | Not stated |
| 4 | Is iOS support for RMs needed in phase 1? Two regions asked. The current answer is no. | Not stated |
| 5 | Do OCR-extracted fields follow the same 10-year retention rule as the documents? | Not stated |
