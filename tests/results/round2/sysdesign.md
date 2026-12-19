# Merchant Onboarding Platform (MOP): System Design for the Architecture Review Board

| Field | Value |
|---|---|
| Version and status | Draft for ARB review (from working notes v0.7) |
| Authors, reviewers, approvers | To add |
| Review date | 15 January 2027 (ARB) |
| Also known as | "MOP" inside the bank, "Merchant Go" in the business |

## 1. Executive summary

MOP lets Bank Nusantara's relationship managers (RMs) and merchants open a QRIS acquiring account and a business current account digitally. Today the process is mostly paper. It takes 9 business days on average from first visit to an active account. The SME unit estimates that about 30% of merchants who start the process leave. The business target is under 2 business days for straightforward cases.

We propose a modular, event-driven design on the bank's private OpenShift platform in the Jakarta data centre. A Camunda 8 workflow engine runs each application. Spring Boot services handle documents, eKYC, screening, risk scoring, account creation and notifications. A low-risk case needs under 15 minutes of system time. Medium-risk cases go to manual review, and the 2-day target allows for that.

| Item | Value |
|---|---|
| Production running cost | About USD 18,400 a month, under the USD 20,000 cap (VeriData fees excluded) |
| Availability | 99.5% in business hours (07:00 to 22:00 WIB), 99% otherwise |
| Peak load | 4,000 applications a day, 120 concurrent users, 2x headroom |
| Recovery | RPO (maximum data loss) 15 minutes, RTO (maximum outage time) 4 hours. RPO is not confirmed until the DR site is chosen. |

**Decision needed:** The ARB approves this target architecture on 15 January 2027. Build starts on 1 February 2027. Section 15 lists the other decisions and who owns them.

**Limit that can change the decision:** Core banking must expose a customer-create and account-open API on Kong. Rina Wijaya (core banking product owner) committed to 28 February 2027. Without it, SIT (system integration testing) slips.

## 2. Introduction and goals

### 2.1 Purpose and scope

This document describes the target architecture of MOP phase 1 for approval by the ARB. It gives the security team the security design (section 11.1). It gives the delivery tech lead the design to build from.

Out of scope for phase 1:

- Credit limit setting for merchant loans (a separate initiative).
- Changes to the core banking system.
- QRIS switching.
- Migration of the 260,000 existing merchants.

### 2.2 Business context and drivers

A merchant (a small shop, a restaurant, an online seller) now goes through this process:

1. The RM collects documents: KTP (national ID), NPWP (tax ID), NIB (business licence) and photos of the premises. The RM also collects bank statements.
2. The RM scans the documents and emails them to the onboarding back office in Surabaya.
3. The back office keys the data into core banking and into the merchant management system (MMS) separately.
4. Compliance screens the merchant by hand.
5. The bank opens the account.

| Measure | Value |
|---|---|
| Average time to active account (last two quarters) | 9 business days |
| Merchants lost during onboarding (SME unit estimate) | About 30% |
| Applications today | About 1,100 a day, all regions |
| Applications at planned peak (month end, before Lebaran) | 4,000 a day |
| Arrival pattern | About 40% between 10:00 and 13:00 |

Two digital banks onboard merchants on the same day. Pak Darmawan (business head) set the under-2-day target for this reason.

An earlier attempt in 2023 with a different vendor stopped after its pilot. It was a monolith on WebSphere with business rules in stored procedures. It could not follow KYC vendor changes. Section 6 shows how this design answers each cause.

### 2.3 Goals and non-goals

**Goals:**

- Cut time to an active account from 9 business days to under 2 business days for straightforward cases.
- Process a low-risk case in under 15 minutes of system time.
- Support 4,000 applications a day at peak.
- Keep running cost under USD 20,000 a month.

**Non-goals:** the items in section 2.1 as out of scope. In addition, phase 1 has no iOS app for RMs (see section 15) and no GenAI document extraction. The bank has no approved LLM platform for customer data.

### 2.4 Stakeholders and their concerns

| Stakeholder | Concern |
|---|---|
| ARB | Is the architecture sound, compliant and within budget? |
| Pak Yusuf's security team | Does the design protect KTP images, the offline tablet data and the merchant OTP flow? They asked for a threat model before the ARB. |
| Delivery tech lead | Can the team build it with the bank's stack and approved services? |
| SME business unit (Pak Darmawan) | Does it reach the 2-day target? |
| Back office | Some staff fear loss of headcount. This document does not assess staffing. |
| Risk team | They will own the Drools risk rules after go-live (assumption in section 4.2). |
| Platform and operations teams | Kafka quota, Camunda operation, DR set-up. |

### 2.5 Quality goals and requirements

Workshop 3 agreed these targets. Other sections point here.

| Quality | Target |
|---|---|
| Availability | 99.5% from 07:00 to 22:00 WIB; 99% otherwise |
| Performance | p95 API response of the backend-for-frontend (BFF) under 800 ms, excluding calls to VeriData (p95 means 95% of requests are faster) |
| Throughput | 4,000 applications a day at peak, 120 concurrent users, with 2x headroom |
| Recovery | RPO (maximum data loss) 15 minutes; RTO (maximum outage time) 4 hours |
| Retention | Application data and documents kept 10 years after the relationship ends (bank records policy) |
| Audit | Every status change and every human decision is logged with user, time and reason |
| Security | Encryption at rest with keys in the bank's HSM (hardware security module); TLS 1.2 or higher; pen test by the bank's approved third party before go-live |

## 3. Functional requirements summary

The source has no BRD or FRD IDs. The table lists capabilities only.

| Capability | Summary |
|---|---|
| RM mobile app | Android tablets. Captures application, documents and photos. Works offline. |
| Merchant self-service web form | For online sellers. Pre-fills from NIB data in OSS (Online Single Submission) where possible. |
| Document OCR | Extracts data from KTP, NPWP and NIB. |
| eKYC | Liveness check and face match against Dukcapil (civil registry) through the vendor VeriData. |
| Screening | Sanctions, PEP (politically exposed persons) and the bank's internal watchlist. |
| Risk scoring | Rules give low, medium or high risk. Low risk goes straight through. Others go to manual review. |
| Back-office work queue | Handles manual review cases. |
| Account and merchant creation | Customer and current account in core banking. Merchant in MMS. QRIS merchant ID. |
| Notifications | WhatsApp and SMS to the merchant. Notice to the RM. |
| Reporting and audit | Reports for the SME team. Audit trail for compliance. |

## 4. Constraints, assumptions and dependencies

### 4.1 Constraints

| Constraint | Effect on the design |
|---|---|
| Customer data runs only on the bank's private OpenShift in the Jakarta data centre. Public cloud is allowed only for non-customer-data workloads after a separate approval. | All services and data stores run on OpenShift. |
| POJK 11/2022 requires the electronic system, data centre and DR centre to be in Indonesia. The bank reads this as: customer data, including backups, stays in Indonesia. | DR site is in Indonesia. No SaaS outside the bank's cloud. |
| Core banking integration goes through Kong, and through the enterprise service bus (ESB) for older systems. No direct database access. | Account service calls Kong only. |
| Staff sign in with Entra ID and MFA. Merchants sign in with an OTP sent to their phone. | See section 11.1. |
| Encryption at rest with HSM keys; TLS 1.2 or higher; pen test before go-live. | See section 11.1. |
| Preferred stack: Java 17 and Spring Boot for services, Kotlin for mobile. Operations does not support Node.js in production. | No Node.js service in production. |
| Production infrastructure running cost is capped at USD 20,000 a month. | See section 11.5. |

### 4.2 Assumptions

The source names no owners. "Owner to confirm" means the project team must name one.

| Assumption | Owner | If false |
|---|---|---|
| RMs keep current Android tablets (Android 12 or later). No new hardware. | Owner to confirm | Hardware cost and app scope change. |
| VeriData's rate limit of 50 requests a second covers peak. | Owner to confirm | eKYC becomes a bottleneck at peak. |
| The risk team owns the Drools rules after go-live. | Owner to confirm | No one can change rules without a release. |
| The MMS upgrade to 7.2 happens in January 2027. | Owner to confirm | Merchant creation has no API (section 4.3). |
| The bank's pen test vendor is available in May 2027. | Owner to confirm | Go-live gate slips. |

### 4.3 Dependencies

| Dependency | What we need | By when |
|---|---|---|
| Core banking team | Customer-create and account-open API on Kong (today only on the ESB). Critical path. | 28 February 2027 (Rina Wijaya) |
| VeriData | Liveness and Dukcapil face-match API. The contract ends in June 2027 (section 13). | In use from build |
| MMS vendor | Merchant-creation API. It exists in version 7.2. The bank runs 7.0. | Upgrade planned January 2027 |
| Bank IAM team | Entra ID app registrations and role groups | Date to agree |
| Bank network team | Firewall rules for VeriData and Dukcapil endpoints | Date to agree |
| Platform team | Kafka quota and a load test for the Lebaran peak | Date to agree |

Build starts on 1 February 2027. The core banking API arrives on 28 February. The Account service team must build against a stub in February.

## 5. Context and scope

### 5.1 System context

MOP sits between three groups of users and the bank's existing systems.

- **Users:** RMs (tablet app), merchants (web form), back-office staff (work queue), the risk team (rules), the SME team (reports).
- **Bank systems:** core banking (through Kong and the ESB), MMS, FircoSoft screening engine, QRIS ID generator, the data lake, Entra ID.
- **External parties:** VeriData and Dukcapil (eKYC), NIB OSS (pre-fill), WhatsApp and SMS channels.

### 5.2 External interfaces

| System | Direction | Data | Protocol | Owner |
|---|---|---|---|---|
| Core banking | MOP to system | Customer and account creation | Via Kong | Core banking team |
| MMS | MOP to system | Merchant creation | API (version 7.2) | MMS vendor |
| QRIS ID generator | MOP to system | QRIS merchant ID | Not stated in source | To confirm |
| VeriData | MOP to system | Liveness and face match | API, limit 50 requests a second | Contract owner open (section 15) |
| FircoSoft screening engine | MOP to system | Sanctions, PEP and watchlist checks | Not stated in source | Bank |
| NIB OSS | System to MOP | Pre-fill data for web form | Not stated in source | To confirm |
| Entra ID | MOP to system | Staff sign-in | Not stated in source | Bank IAM team |
| Data lake | MOP to system | Reporting events | Kafka | Bank (out of scope beyond publishing events) |
| WhatsApp and SMS | MOP to system | Notifications | Not stated in source | To confirm |

## 6. Solution strategy

| Decision | Reason |
|---|---|
| New microservices on OpenShift (Option B), not an extension of MMS or a SaaS product | See section 12. |
| Camunda 8, self-managed, runs the onboarding workflow | The business sees the process as BPMN. Timers enforce SLAs. Human tasks run the review queue. The bank's operations team already runs Camunda for loan origination. The team can reuse its Helm charts and dashboards. |
| Business rules in Drools, not in stored procedures | The risk team changes rules without a release. This answers a cause of the 2023 failure. |
| One database per service; services talk through Kafka events and commands | Loose coupling. This answers the second cause of the 2023 failure. |
| Wrappers around VeriData and FircoSoft in their own services | A vendor change affects one service. This answers the third cause of the 2023 failure. |
| Java 17, Spring Boot, Kotlin | The bank's preferred stack. |

Clear ownership on the bank side, the first cause named in 2023, is not a design matter. Section 15 lists the open ownership questions.

## 7. Architecture overview (technical detail for the tech lead)

### 7.1 Container view

| Layer | Container | Notes |
|---|---|---|
| Channel | RM app (Kotlin) | Offline-first. Encrypted local storage. Syncs when online. |
| Channel | Merchant web form (React) | Served from the bank's CDN or web servers (open, section 15). |
| Channel | BFF service | Both channels call it. |
| Orchestration | Onboarding orchestrator: Camunda 8 | One process instance per application. Listens to events, sends commands. |
| Domain services (Spring Boot) | Application | Owns the application record. |
| | Document | Stores documents in MinIO (S3-compatible object store). Calls OCR. |
| | KYC | Wraps VeriData. |
| | Screening | Wraps the bank's FircoSoft engine. |
| | Risk scoring | Drools rules. |
| | Account | Calls core banking through Kong. |
| | Merchant | Calls MMS and the QRIS ID generator. |
| | Notification | WhatsApp and SMS. |
| Events | Kafka (bank's shared cluster) | Events such as ApplicationSubmitted, KycCompleted, ScreeningCompleted, AccountOpened. |
| Data | PostgreSQL 15, MinIO, Redis | See section 8. |

### 7.2 Key flows

**Happy path (low risk):**

1. The RM submits the application.
2. The Document service runs OCR.
3. The KYC service calls VeriData for liveness and Dukcapil face match. This takes 6 to 20 seconds.
4. The Screening service checks the lists.
5. The Risk scoring service returns low risk.
6. The Account service creates the customer and account in core banking.
7. The Merchant service creates the merchant and the QRIS ID.
8. The Notification service sends the WhatsApp message.

The target is under 15 minutes of system time. This is a design target. No test has measured it yet.

**Failure case: core banking unavailable.** Core banking accepts online account creation from 05:00 to 23:00 only (batch window at night).

- An application approved at night waits in the orchestrator with a timer. It retries at 05:00.
- If core banking returns an error, the orchestrator retries 3 times with backoff.
- After 3 failures, the orchestrator creates a human task for the back office.

## 8. Data architecture

| Store | Content | Notes |
|---|---|---|
| PostgreSQL 15 | One database per service | Bank's managed Postgres on OpenShift. |
| MinIO | KTP, NPWP, NIB and photos | Encrypted at rest, keys in HSM. Access only through the Document service. |
| Redis | Sessions and idempotency keys | |
| Kafka | Domain events | Reporting events also flow to the data lake. |

- **Classification:** KTP images are sensitive personal data under the PDP Law (UU 27/2022).
- **Residency:** All stores, backups and DR copies stay in Indonesia (section 4.1).
- **Retention:** Application data and documents are kept 10 years after the relationship ends. Whether OCR-extracted fields follow the same rule is open (section 15).
- **Audit:** The audit log records every status change and human decision (section 2.5).

## 9. Integration and APIs

- Core banking calls go through Kong. The older systems use the ESB. No direct database access.
- The orchestrator sends commands and listens to Kafka events.
- Core banking errors: 3 retries with backoff, then a human task (section 7.2).
- The Redis store holds idempotency keys, so a retry does not create a second account.
- The source gives no API versioning rules or contract formats. The tech lead defines them in the interface specifications.

## 10. Infrastructure and deployment

- **Production:** The bank's OpenShift cluster in the Jakarta data centre.
- **DR:** A second Indonesian region. The bank has two DR sites, Batam and Surabaya. The bank has not chosen one for MOP.
  - Batam has more spare capacity.
  - Surabaya has lower latency to the back office.
  - Kafka replication and Postgres streaming replication depend on the site. So does the RPO.
- **Non-production:** Dev, SIT and UAT. Cost in section 11.5.
- **Release approach:** Reuse the Helm charts and monitoring dashboards of the loan origination system's Camunda deployment. The source does not describe a CI/CD pipeline.

## 11. Cross-cutting concerns

### 11.1 Security (for Pak Yusuf's team)

| Area | Design |
|---|---|
| Staff identity | Entra ID with MFA |
| Merchant identity | OTP to the merchant's phone number |
| Encryption at rest | HSM-held keys. Documents in MinIO are encrypted. |
| Encryption in transit | TLS 1.2 or higher |
| Document access | Only through the Document service, with role checks |
| Offline data on RM tablets | Documents are encrypted on the device. The app wipes them after successful sync or after 72 hours. |
| Audit | Every status change and human decision logged (section 2.5) |
| Testing | Pen test by the bank's approved third party before go-live. The plan is May 2027, in parallel with build. |

**Threat model status:** A draft STRIDE analysis exists. The security team wants a threat model before the ARB. The main open items are:

1. Offline storage on tablets. A lost device widens the attack surface (section 13).
2. The OTP flow for merchants.

The source does not say whether the draft is complete enough for 15 January. Pak Yusuf's team must confirm this.

### 11.2 Privacy and compliance

- PDP Law (UU 27/2022): documents are sensitive personal data. Controls are in section 11.1.
- POJK 11/2022: system, data centre and DR centre are in Indonesia. The bank reads this to include backups (section 4.1).

### 11.3 Reliability and disaster recovery

- Targets: 99.5% and 99% availability, RPO 15 minutes, RTO 4 hours (section 2.5).
- The orchestrator holds work through the nightly core banking window (section 7.2).
- **Limit:** Replication depends on the DR site. We cannot confirm the 15-minute RPO until the bank chooses between Batam and Surabaya.

### 11.4 Performance and scalability

- Design load: 4,000 applications a day, 120 concurrent users, 2x headroom.
- 40% of applications arrive between 10:00 and 13:00.
- **Kafka quota:** The Lebaran peak could exceed the quota of the shared Kafka cluster. The platform team asked for a load test.
- **VeriData:** The limit of 50 requests a second must cover the peak (assumption in section 4.2).

### 11.5 Cost

Estimate from sizing sheet v3, production, per month:

| Item | USD |
|---|---|
| OpenShift capacity charge-back | 9,800 |
| Managed PostgreSQL | 3,100 |
| MinIO storage (grows about 150 a month) | 1,200 |
| Camunda enterprise licence | 2,700 |
| Monitoring and logging | 1,600 |
| **Total** | **18,400** |
| Cap | 20,000 |
| Headroom | 1,600 |

- VeriData per-check fees are not in this total. They are on the business budget.
- MinIO growth alone uses the USD 1,600 headroom in about 10 months (our calculation: 1,600 divided by 150).
- Non-production environments add about USD 6,200 a month on the project budget.

## 12. Alternatives considered and decisions

| Option | Result | Reason |
|---|---|---|
| A: extend the MMS vendor product with custom screens | Rejected | The vendor roadmap has no mobile capture. Customisation was quoted at about USD 410,000 with a 9-month lead time. |
| B: new microservices on OpenShift with an orchestration engine | **Chosen** | Meets mobile capture and the data residency rule. |
| C: buy a SaaS onboarding platform | Rejected | None of the 3 shortlisted vendors could host in Indonesia on the bank's private cloud. This conflicts with the OJK data residency rule. |
| Temporal instead of Camunda | Not chosen | The bank's architecture team prefers Camunda. Operations already runs it. |
| GenAI model for document extraction instead of OCR | Parked | The bank has no approved LLM platform for customer data. |

## 13. Risks

The workshop board has not scored these risks. The table gives no likelihood or impact.

| ID | Risk | Mitigation | Owner |
|---|---|---|---|
| R1 | The VeriData contract ends in June 2027 and procurement has not started a renewal. If it lapses, eKYC stops. Every application goes to manual review. The 2-day target fails. | None yet | Open: SME unit or procurement (section 15) |
| R2 | The core banking API arrives on 28 February 2027, after build starts on 1 February. SIT slips if it is late. | Build against a stub (proposed; section 4.3) | Rina Wijaya (delivery date) |
| R3 | Camunda skills are thin. Two engineers have production experience. | Reuse the loan origination deployment patterns. | To confirm |
| R4 | Offline capture on tablets widens the attack surface (lost devices). | Encrypted storage, 72-hour wipe (section 11.1) | Security team to review |
| R5 | The Lebaran peak could exceed the shared Kafka quota. | Load test requested | Platform team |
| R6 | The 2023 failure makes some stakeholders sceptical. The back office fears headcount loss. | None yet | To confirm |

## 14. Implementation and timeline

Dates are indicative.

| Date | Milestone |
|---|---|
| 15 January 2027 | ARB review (this document) |
| 1 February 2027 | Build starts |
| February to May 2027 | Build in 3 increments |
| 28 February 2027 | Core banking API committed |
| March 2027 | Demo of the RM app capture flow to the steering committee (requested by Pak Darmawan) |
| May 2027 | Pen test, in parallel with build |
| June 2027 | SIT. The VeriData contract ends. |
| July 2027 | UAT |
| August 2027 | Pilot in two regions: Jakarta and Surabaya |

Full rollout depends on the pilot results.

## 15. Decisions needed and open questions

| # | What | Who decides | By when |
|---|---|---|---|
| 1 | Approve the target architecture | ARB | 15 January 2027 |
| 2 | Choose the DR site: Batam or Surabaya | Bank infrastructure team and ARB | Date to agree (before the replication set-up) |
| 3 | Name the owner of the VeriData renewal: SME unit or procurement | SME unit and procurement | Before the contract ends in June 2027; date to agree |
| 4 | Host the merchant web form on the public CDN (needs a separate public cloud approval) or on the bank's own web servers | ARB | Date to agree |
| 5 | Support iOS for RMs in phase 1? Two regions asked. Current answer: no. | SME unit | Date to agree |
| 6 | Do OCR-extracted fields follow the 10-year retention rule of the documents? | Owner to confirm | Date to agree |
| 7 | Confirm the threat model is enough for the ARB | Pak Yusuf's team | Before 15 January 2027 |

## 16. Glossary

| Term | Meaning |
|---|---|
| ARB | Architecture Review Board |
| CDN | Content delivery network that serves static web files |
| CI/CD | Automated build, test and release |
| DR | Disaster recovery |
| eKYC, KYC | Electronic know-your-customer: identity checks on a customer |
| IAM | Identity and access management |
| LLM | Large language model |
| MFA, OTP | Multi-factor authentication; one-time password sent by SMS |
| OCR | Optical character recognition: reads text from images |
| PDP Law (UU 27/2022) | Indonesian personal data protection law |
| POJK 11/2022 | OJK regulation on IT for banks |
| SLA | Service level agreement: a time limit |
| SME | Small and medium enterprise |
| TLS | Transport layer security: encryption in transit |
| WIB | Western Indonesia Time |
| BFF | Backend-for-frontend: the service that the RM app and the web form call |
| BPMN | Business Process Model and Notation: a standard way to draw a workflow |
| Dukcapil | Indonesian civil registry |
| ESB | Enterprise service bus for older systems |
| HSM | Hardware security module that holds encryption keys |
| KTP, NPWP, NIB | National ID, tax ID, business licence |
| Kong | The bank's API gateway |
| MMS | Merchant management system (vendor product) |
| OJK | Indonesian financial services authority |
| PEP | Politically exposed person |
| QRIS | Indonesian standard for QR payments |
| RM | Relationship manager |
| RPO, RTO | Maximum data loss, maximum outage time |
| SIT, UAT | System integration testing, user acceptance testing |
| STRIDE | A threat-classification method (spoofing, tampering and four others) |
