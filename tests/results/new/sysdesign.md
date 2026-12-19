# Merchant Onboarding Platform (MOP): System Design for the Architecture Review Board

| | |
|---|---|
| Version and status | Draft for ARB review on 15 January 2027 |
| Authors | MOP solution team |
| Approvers | Architecture Review Board (ARB) |
| Other reviewers | Pak Yusuf's security team; delivery tech lead |
| Source | Architecture workshops 1 to 4 (11 to 22 November), sizing sheet v3 |

## 1. Executive summary: ARB approval requested by 15 January 2027

MOP is a new platform for the small and medium enterprise (SME) banking unit of Bank Nusantara. A relationship manager (RM) or a merchant submits an application. MOP checks identity and risk, opens the customer account and the merchant record, and tells the merchant. Today this takes 9 business days. The target is under 2 business days for straightforward cases.

The design is a set of Spring Boot services on the bank's private OpenShift platform in the Jakarta data centre. Camunda 8 runs the onboarding workflow. Kafka carries events. All customer data stays in Indonesia.

| Item | Value |
|---|---|
| Time to an active account | 9 business days today; under 2 business days target |
| Peak load | 4,000 applications a day; 120 concurrent users |
| Production running cost | USD 18,400 a month; the cap is USD 20,000 |
| Availability | 99.5% from 07:00 to 22:00 WIB; 99% otherwise |
| Recovery | RPO 15 minutes; RTO 4 hours |

**We ask the ARB for three things:**

1. Approve the target architecture on 15 January 2027, so build starts on 1 February 2027.
2. Choose the disaster recovery (DR) site: Batam or Surabaya. The RPO of 15 minutes depends on this choice (section 10.2).
3. Name an owner for the VeriData renewal (SME unit or procurement). The contract ends in June 2027 (section 12).

**Limit that can change the decision:** the core banking API on Kong is due on 28 February 2027. Build starts four weeks earlier. If the API is late, system integration test (SIT) in June slips (section 4.3).

## 2. Introduction and goals

### 2.1 Purpose and scope

This document describes the target architecture of MOP phase 1. It asks the ARB to approve it. The security team uses sections 8 and 11.1. The delivery tech lead builds from sections 5 to 11.

Out of scope for phase 1:

- Credit limit setting for merchant loans. This is a separate initiative.
- Changes to the core banking system.
- QRIS switching.
- Migration of the 260,000 existing merchants.

### 2.2 Business drivers

- A merchant who wants a QRIS acquiring account and a business current account goes through a paper process.
- The RM scans documents and emails them to the back office in Surabaya.
- The back office keys the data into core banking and the merchant management system (MMS) separately. Compliance then screens by hand.
- Average time from first visit to an active account over the last two quarters: 9 business days.
- The SME unit estimates that the bank loses roughly 30% of merchants who start the process. Two digital banks onboard merchants on the same day.
- Business head Pak Darmawan sets the target: under 2 business days for straightforward cases.
- A 2023 attempt with another vendor was shelved after its pilot. It was one monolith on the on-prem WebSphere stack. Its business rules lived in stored procedures. It had no clear bank-side owner.
- MOP answers this with loosely coupled services, rules that the risk team edits, and named owners.

### 2.3 Goals and non-goals

**Goals:**

- Reach under 2 business days for straightforward cases.
- Finish a low-risk case in under 15 minutes of system time.
- Handle 4,000 applications a day at peak.
- Keep all customer data in Indonesia.

**Non-goals:** the four items in section 2.1, and support for iOS in phase 1 (open question, section 14).

### 2.4 Readers and what each needs

| Reader | Job | Read |
|---|---|---|
| ARB | Decide whether the architecture is sound and fits bank rules | Sections 1, 4, 6, 12, 14 |
| Security team (Pak Yusuf) | Check the controls and the threat model | Sections 8, 9, 11 |
| Delivery tech lead | Build from it | Sections 3 to 11, 13 |

### 2.5 Quality goals

| Quality | Measure |
|---|---|
| Speed of onboarding | Under 2 business days for straightforward cases; under 15 minutes of system time for low risk |
| Availability | 99.5% from 07:00 to 22:00 WIB; 99% otherwise |
| Responsiveness | p95 (95th percentile) of backend-for-frontend (BFF) API responses under 800 ms, not counting VeriData calls |
| Capacity | 4,000 applications a day and 120 concurrent users, with 2x headroom |
| Recovery | RPO (recovery point objective) 15 minutes; RTO (recovery time objective) 4 hours |

## 3. Requirements summary

### 3.1 Key capabilities

| # | Capability |
|---|---|
| C1 | RM mobile app on Android tablets, with offline capture of the application, documents and photos |
| C2 | Merchant web form for online sellers, pre-filled from NIB OSS data where possible |
| C3 | Optical character recognition (OCR) and data extraction for KTP, NPWP and NIB documents |
| C4 | eKYC: liveness check and face match against Dukcapil through the vendor VeriData |
| C5 | Screening against sanctions, PEP and the bank's internal watchlist |
| C6 | Rules-based risk scoring (low, medium, high) that picks straight-through processing or manual review |
| C7 | Back-office work queue for manual review |
| C8 | Customer and current account in core banking; merchant in MMS; QRIS merchant ID |
| C9 | Notifications to the merchant (WhatsApp and SMS) and to the RM |
| C10 | Reporting for the SME business team; audit trail for compliance |

### 3.2 Non-functional requirements

Workshop 3 agreed these.

| Area | Requirement |
|---|---|
| Availability | 99.5% from 07:00 to 22:00 WIB; 99% otherwise |
| Performance | BFF p95 under 800 ms, excluding VeriData calls |
| Throughput | 4,000 applications a day at peak, 120 concurrent users, 2x headroom |
| Recovery | RPO 15 minutes; RTO 4 hours |
| Retention | Application data and documents: 10 years after the relationship ends (bank records policy) |
| Audit | Every status change and every human decision is logged with user, time and reason |

Load is spiky. About 40% of applications arrive between 10:00 and 13:00. Today the volume is about 1,100 applications a day.

## 4. Constraints, assumptions and dependencies

### 4.1 Constraints

| Constraint | Effect on the design |
|---|---|
| Bank private OpenShift in the Jakarta data centre for anything that holds customer data | All services, data stores and Kafka run there. Public cloud is allowed only for non-customer-data workloads (for example notification templates and static web assets) after a separate approval. |
| OJK rule POJK 11/2022: the electronic system, data centre and DR centre are in Indonesia. The bank reads this to include backups. | Customer data, including backups, never leaves Indonesia. |
| All core banking integrations go through the Kong API gateway or the enterprise service bus (ESB) | No direct database access to core banking. |
| Staff sign in with Entra ID and MFA; merchants use an OTP sent to their phone | See section 11.1. |
| Encryption at rest with keys in the bank's HSM (hardware security module); TLS 1.2 or higher; penetration test by the bank's approved third party before go-live | See section 11.1 and section 13. |
| Java 17 and Spring Boot for backend; Kotlin for mobile; no Node.js in production | The merchant web form is React served as static assets. No Node.js runtime runs in production. |
| Production running cost at most USD 20,000 a month | Estimate: USD 18,400 (section 11.5). |

### 4.2 Assumptions

| Assumption | Owner | If false |
|---|---|---|
| RMs keep their Android tablets, Android 12 or later | SME unit | Hardware cost and a new device plan |
| VeriData rate limit of 50 requests a second is enough for peak | Delivery tech lead (to confirm with VeriData) | Queueing at KYC; slower cases |
| The risk team owns the Drools rules after go-live | Risk team | Rule changes need a release |
| MMS upgrades from 7.0 to 7.2 in January 2027 | Bank IT; MMS vendor | No merchant-creation API; Merchant service blocked |
| The bank's penetration test vendor is available in May 2027 | Security team | Go-live slips |

The source names no owners for these assumptions. The owners above are proposed. Confirm them before approval.

### 4.3 Dependencies

| Dependency | What we need | By when | Owner |
|---|---|---|---|
| Core banking team | Customer-create and account-open API on Kong. Today it exists only on the ESB. | 28 February 2027 (committed) | Rina Wijaya, core banking product owner |
| VeriData | Liveness and Dukcapil face-match API; a contract that covers the pilot and rollout | Contract ends June 2027 | Not assigned (section 12) |
| MMS vendor | Merchant-creation API (exists in version 7.2) | Upgrade in January 2027 | MMS vendor; bank IT |
| Bank IAM team | Entra ID app registrations and role groups | Not set | IAM team |
| Bank network team | Firewall rules to VeriData and Dukcapil endpoints | Not set | Network team |

The core banking API is on the critical path. Build starts on 1 February 2027. The API arrives on 28 February 2027. Without it, the Account service has no real interface and SIT slips.

**Proposed:** the team agrees the API contract with the core banking team before 1 February 2027. The Account service is then built against a stub of that contract.

## 5. Context and scope

### 5.1 Users and external systems

| Actor or system | Role |
|---|---|
| RM | Captures applications on an Android tablet |
| Merchant | Submits the web form; confirms by OTP |
| Back-office staff | Work the manual review queue |
| Risk team | Maintains scoring rules |
| Compliance, SME business team | Use the audit trail and reports |

### 5.2 External interfaces

| System | Direction | Data | Path | Owner |
|---|---|---|---|---|
| Core banking | Out | Customer and account creation | Kong (new API; ESB for older functions) | Core banking team |
| MMS | Out | Merchant creation | MMS API (version 7.2) | MMS vendor |
| QRIS ID generator | Out | Merchant ID request | Merchant service | Not stated in source |
| VeriData and Dukcapil | Out | Liveness and face match | VeriData API | VeriData |
| FircoSoft screening engine | Out | Sanctions, PEP and watchlist checks | Screening service | Bank |
| Entra ID | In | Staff sign-in with MFA | Not stated in source | Bank IAM team |
| WhatsApp and SMS providers | Out | Notifications | Notification service | Not stated in source |
| Bank data lake | Out | Reporting events | Kafka | Bank data team; out of scope beyond publishing events |

## 6. Solution strategy and alternatives considered

Workshop 2 compared three options. The team chose option B.

| Option | Decision | Reason |
|---|---|---|
| A. Extend the existing MMS with custom screens | Rejected | The vendor roadmap has no mobile capture. The quote was about USD 410,000 with a 9-month lead time. |
| **B. New microservices on OpenShift with an orchestration engine** | **Chosen** | Fits the bank's approved cloud and stack. Business rules sit in a visible workflow and in editable rules. |
| C. Buy a SaaS onboarding platform | Rejected | None of the three shortlisted vendors could host in Indonesia on the bank's private cloud. This breaks the OJK data residency rule. |

Main design decisions:

| Decision | Reason |
|---|---|
| Camunda 8, self-managed, runs the workflow as one BPMN process instance for each application | The business team sees the process. Timers enforce service levels. Human tasks give the manual review queue. The bank's operations team already runs Camunda for the loan origination system, so we reuse its Helm charts and monitoring dashboards. |
| Camunda instead of Temporal | The bank's architecture team prefers Camunda for the same operations reason. |
| One service for each business capability, one database for each service | Avoids the tight coupling of the 2023 monolith. |
| Drools for risk scoring | The risk team changes rules without a software release. |
| Kafka events between services | Services stay decoupled. The data lake gets the same events. |

## 7. Architecture overview

### 7.1 Container view (technical detail)

| Layer | Container | Technology and notes |
|---|---|---|
| Channel | RM app | Kotlin, Android. Offline-first. Encrypted local storage. Syncs when online. |
| Channel | Merchant web form | React, served as static assets from the bank's CDN (hosting open, section 14). |
| Channel | BFF | Backend-for-frontend. Both channels call it. Spring Boot. |
| Orchestration | Onboarding orchestrator | Camunda 8, self-managed on OpenShift. |
| Domain services | Application service | Owns the application record. |
| | Document service | Stores documents in MinIO (S3-compatible object store) and calls OCR. |
| | KYC service | Wraps VeriData. |
| | Screening service | Wraps FircoSoft. |
| | Risk scoring service | Drools rules. |
| | Account service | Calls core banking through Kong. |
| | Merchant service | Calls MMS and the QRIS ID generator. |
| | Notification service | WhatsApp and SMS. |
| Events | Kafka | The bank's shared cluster. Events: ApplicationSubmitted, KycCompleted, ScreeningCompleted, AccountOpened and others. The orchestrator listens to events and sends commands. |
| Data | PostgreSQL 15 | One database for each service, on the bank's managed Postgres on OpenShift. |
| Data | MinIO | Documents. |
| Data | Redis | Sessions and idempotency keys. |

All domain services use Java 17 and Spring Boot.

### 7.2 Key flows

**Happy path (low risk):**

1. The RM submits the application.
2. The Document service runs OCR.
3. The KYC service calls VeriData for liveness and a Dukcapil face match. This takes 6 to 20 seconds.
4. The Screening service checks the lists.
5. The Risk scoring service returns low risk.
6. The Account service creates the customer and account in core banking.
7. The Merchant service creates the merchant in MMS and the QRIS ID.
8. The Notification service sends the WhatsApp message.

The target for a low-risk case is under 15 minutes of system time. The 2-day target allows for manual review of medium-risk cases.

**Failure case: core banking is offline at night.** Core banking accepts online account creation only from 05:00 to 23:00. A night batch window follows. An application approved at night waits in the orchestrator on a timer and retries at 05:00. If core banking returns an error, the orchestrator retries 3 times with backoff. It then raises a human task for the back office.

## 8. Data architecture

| Data | Store | Class | Protection | Retention |
|---|---|---|---|---|
| Application records | PostgreSQL, one database for each service | Personal data | Encrypted at rest; keys in HSM | 10 years after the relationship ends |
| Documents (KTP, NPWP, NIB, photos) | MinIO | Sensitive personal data (PDP Law, UU 27/2022) | Encrypted at rest; keys in HSM; access only through the Document service with role checks | 10 years after the relationship ends |
| OCR-extracted fields | PostgreSQL | Personal data | As above | Open: same 10 years as documents? (section 14) |
| Sessions, idempotency keys | Redis | Technical | Not stated in source | Not stated in source |
| Reporting events | Kafka to the bank data lake | Personal data | Not stated in source | Owned by the data lake team |

**Residency:** all stores, backups and the DR copy stay in Indonesia.

**Tablet data:** the RM app stores captured documents encrypted on the tablet. It wipes them after a successful sync or after 72 hours.

## 9. Integration and APIs

| Rule | Detail |
|---|---|
| Core banking | Only through Kong; the ESB serves older functions. No direct database access. |
| Messaging | Domain events on Kafka. The orchestrator sends commands to services. |
| Retry | 3 retries with backoff, then a human task (section 7.2). |
| Idempotency | Redis holds idempotency keys, so a retry does not create a duplicate customer or merchant. |
| VeriData limit | 50 requests a second (assumption, section 4.2) |

The source does not give API versioning rules or contract formats. The tech lead defines them before build.

## 10. Infrastructure and deployment

### 10.1 Deployment view

- **Production:** the bank's OpenShift cluster in the Jakarta data centre.
- **DR:** a second Indonesian region. The bank has two DR sites, Batam and Surabaya. It has not chosen one for MOP.
- **Non-production:** dev, SIT and UAT environments.
- **Reuse:** Camunda deployment patterns (Helm charts, monitoring dashboards) from the loan origination system.

### 10.2 DR site decision

| Site | Advantage |
|---|---|
| Batam | More spare capacity |
| Surabaya | Lower latency to the back office |

Kafka replication and Postgres streaming replication must be set up to the chosen site. The 15-minute RPO depends on the choice. **Decision needed from the bank's infrastructure team and the ARB.** The source gives no RPO figure for either site. We cannot say today which site meets 15 minutes.

## 11. Cross-cutting concerns

### 11.1 Security (for Pak Yusuf's team)

| Control | Design |
|---|---|
| Staff identity | Entra ID with MFA |
| Merchant identity | OTP to the merchant's phone number |
| Encryption at rest | Keys in the bank's HSM, for MinIO and databases |
| Encryption in transit | TLS 1.2 or higher |
| Document access | Only through the Document service, with role checks |
| Tablet storage | Encrypted. Documents wiped after sync or after 72 hours. |
| Audit | Every status change and human decision logged with user, time and reason |
| Penetration test | By the bank's approved third party before go-live. Planned for May 2027, in parallel with build. |

**Threat model status:** the security team wants a threat model before the ARB meets. A draft STRIDE analysis exists. Two items are open:

1. Offline storage on tablets. A lost device increases the attack surface.
2. The OTP flow for merchants.

**Not stated in the source:** secrets management, key rotation, service-to-service authentication, and the merchant web form's exposure. The security team should ask for these.

### 11.2 Privacy and compliance

- **PDP Law (UU 27/2022):** KTP images and other documents are sensitive personal data. Controls are in sections 8 and 11.1.
- **POJK 11/2022:** system, data centre and DR centre are in Indonesia. Customer data does not leave Indonesia, including backups.
- **Open question:** the source does not say whether the merchant gives consent for the eKYC face match. The security team should confirm how the form captures it.

### 11.3 Reliability and disaster recovery

- Availability: 99.5% from 07:00 to 22:00 WIB; 99% otherwise.
- RPO 15 minutes and RTO 4 hours. Section 10.2 explains the dependency on the DR site.
- If core banking is offline, applications wait and retry (section 7.2).
- If VeriData is unavailable, eKYC stops and every application goes to manual review. That breaks the 2-day target.

### 11.4 Performance and scalability

- Design load: 4,000 applications a day and 120 concurrent users, with 2x headroom.
- About 40% of applications arrive between 10:00 and 13:00.
- **Risk:** load before Lebaran may exceed the quota on the shared Kafka cluster. The platform team asked for a load test. The source gives no date for it.

### 11.5 Cost

Estimated monthly production cost, from sizing sheet v3:

| Item | USD a month |
|---|---|
| OpenShift capacity charge-back | 9,800 |
| Managed PostgreSQL | 3,100 |
| MinIO storage (grows about USD 150 a month) | 1,200 |
| Camunda enterprise licence | 2,700 |
| Monitoring and logging | 1,600 |
| **Total** | **18,400** |
| Cap | 20,000 |

- Headroom under the cap: USD 1,600 a month. MinIO growth of USD 150 a month uses this in about 10 months, if nothing else grows.
- VeriData per-check fees are not in the total. They are on the business budget.
- Dev, SIT and UAT add about USD 6,200 a month on the project budget.

## 12. Risks

The source did not score the risks. The likelihood and impact values are proposed by the author of this document. Owners are from the source where it names them.

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|---|
| R1 | The VeriData contract ends in June 2027. Procurement has not started a renewal. If it lapses, eKYC stops and all applications go to manual review. The 2-day target fails. | Proposed: medium | Proposed: high | Name an owner; start the renewal | Not assigned. Procurement says it is the SME unit's call. |
| R2 | The core banking API on Kong arrives on 28 February 2027, after build starts | Proposed: medium | Proposed: high | Agree the contract early; build against a stub | Rina Wijaya (delivery); tech lead (stub) |
| R3 | Only two engineers on the delivery team have production Camunda experience | Proposed: high | Proposed: medium | Reuse loan origination patterns; ask the bank operations team for support | Delivery tech lead |
| R4 | Offline tablet capture increases the attack surface (lost devices) | Proposed: medium | Proposed: high | Local encryption; 72-hour wipe; close the open threat model item | Security team |
| R5 | Load before Lebaran exceeds the shared Kafka quota | Proposed: medium | Proposed: medium | Run the load test the platform team requested | Platform team |
| R6 | The MMS upgrade to 7.2 slips from January 2027 | Proposed: low | Proposed: high | Track the upgrade plan | Bank IT; MMS vendor |
| R7 | Stakeholders doubt the project after the 2023 failure; the back-office team worries about headcount | Not scored | Not scored | Name a bank-side owner; show the RM capture demo | SME unit |

## 13. Implementation and timeline

| Date | Milestone |
|---|---|
| 15 January 2027 | ARB review and approval of the target architecture |
| 1 February 2027 | Build starts |
| 28 February 2027 | Core banking API on Kong due |
| February to May 2027 | Build in three increments |
| March 2027 | Demo of the RM app capture flow at the steering committee (requested by Pak Darmawan) |
| May 2027 | Penetration test, in parallel |
| June 2027 | SIT; VeriData contract ends |
| July 2027 | User acceptance test (UAT) |
| From August 2027 | Pilot in Jakarta and Surabaya |

Full rollout depends on the pilot results. Phase 1 does not migrate the existing 260,000 merchants.

## 14. Decisions and approvals needed

| # | Decision | Who decides | By when |
|---|---|---|---|
| D1 | Approve the target architecture | ARB | 15 January 2027 |
| D2 | Choose the DR site: Batam or Surabaya | Bank infrastructure team and ARB | Proposed: before build starts on 1 February 2027, because replication is set up for the chosen site |
| D3 | Name the owner of the VeriData renewal: SME unit or procurement | SME unit and procurement | Not set in the source. Proposed: at the ARB meeting, 15 January 2027. |
| D4 | Host the merchant web form on the public CDN (needs a separate public cloud approval) or on the bank's own web servers | ARB; bank security team | Not set in the source |
| D5 | Support iOS for RMs in phase 1? Two regions asked. Current answer: no. | SME unit | Not set in the source |
| D6 | Do OCR-extracted fields follow the same 10-year retention rule as documents? | Bank records and compliance owners | Not set in the source |
| D7 | Close the two threat model items (tablet storage, OTP flow) | Security team and solution team | Source says "before the ARB". Confirm the date. |

## 15. Glossary

| Term | Meaning |
|---|---|
| ARB | Architecture Review Board |
| BFF | Backend-for-frontend: the one API that the channels call |
| BPMN | Business Process Model and Notation: a standard way to draw a workflow |
| Dukcapil | Indonesian civil registry |
| eKYC | Electronic know-your-customer identity check |
| ESB | Enterprise service bus, for older bank systems |
| HSM | Hardware security module that holds encryption keys |
| Kong | The bank's API gateway |
| KTP, NPWP, NIB | Identity card, tax number, business licence |
| MMS | Merchant management system (vendor product) |
| OJK | Indonesian financial services authority |
| PEP | Politically exposed person |
| QRIS | Indonesian standard for QR payments |
| RM | Relationship manager |
| MFA, OTP | Multi-factor authentication; one-time password sent by SMS |
| NIB OSS | Online Single Submission system that holds NIB business licence data |
| PDP Law | Personal data protection law (UU 27/2022) |
| RPO, RTO | Recovery point objective (data loss allowed); recovery time objective (time to restore) |
| SMS, TLS, IAM | Short message service; transport layer security; identity and access management |
| SIT, UAT | System integration test; user acceptance test |
| STRIDE | A threat model method |
| WIB | Western Indonesia Time |

## Appendix A: Sources and handling of open items

- Names: the bank calls the platform "MOP". The business calls it "Merchant Go".
- Using a generative AI model for document extraction instead of OCR is parked. The bank has no approved LLM platform for customer data.
- Reporting data goes to the bank's data lake through Kafka. Anything beyond publishing events is out of scope for MOP.
