# Merchant Onboarding Platform (MOP): System Design for the Architecture Review Board

| | |
|---|---|
| Version and status | Draft for ARB review, based on working notes v0.7 |
| System names | "MOP" (bank, internal). "Merchant Go" (business). |
| Authors, reviewers, approvers | To add: names of the solution team and the ARB approvers |
| Review date | ARB meeting, 15 January 2027 |
| Change history | v0.7 working notes (4 workshops, 11 to 22 November) to this draft |

## 1. Executive summary and decisions needed

MOP replaces the paper-based onboarding of merchants at the SME (small and medium enterprise) banking unit of Bank Nusantara. Today a merchant needs 9 business days from first visit to an active QRIS (the national QR payment standard) account and business current account. The target is under 2 business days for straightforward cases.

The design is a set of new Spring Boot microservices on the bank's private OpenShift platform in the Jakarta data centre. A self-managed Camunda 8 workflow engine controls each application. Kafka carries events between services. A low-risk application takes under 15 minutes of system time. A medium-risk application goes to a back-office queue, and the 2-day target allows for it.

| Item | Figure |
|---|---|
| Production running cost | About USD 18,400 a month, against a cap of USD 20,000 |
| Peak load | 4,000 applications a day, 120 concurrent users, 2x headroom |
| Availability | 99.5% in business hours (07:00 to 22:00 WIB, Western Indonesia Time), 99% otherwise |
| Recovery | RPO (recovery point objective) 15 minutes, RTO (recovery time objective) 4 hours. DR means disaster recovery. The RPO depends on the DR site (section 7). |

**We ask the ARB for the following.**

| # | Decision | Needed from | By |
|---|---|---|---|
| 1 | Approve the target architecture (Option B, section 4) so build starts on 1 February 2027 | ARB | 15 January 2027 |
| 2 | Choose the disaster recovery (DR) site: Batam or Surabaya | ARB and the bank's infrastructure team | 15 January 2027 |
| 3 | Decide where the merchant web form runs: public CDN (needs a separate public cloud approval) or the bank's own web servers | ARB and the bank's security team | Date to set by ARB |
| 4 | Name the bank owner of the VeriData contract renewal. The contract ends in June 2027. | SME unit and procurement (each says the other owns it) | Date to set by ARB |

**Limits that can change the decision:**

- The core banking team must expose an account API on Kong (the bank's API gateway) by 28 February 2027. Without it, system integration testing (SIT) slips.
- If the VeriData eKYC (electronic know-your-customer) contract lapses in June 2027, every application goes to manual review. The 2-day target then fails.
- The threat model is a draft. Two items are open: offline storage on tablets and the merchant OTP (one-time password) flow.

## 2. Introduction and goals

### 2.1 Purpose, scope and non-goals

This document describes the target architecture of MOP phase 1 for approval. It covers the services, data, security, infrastructure, cost, risks and plan.

**In scope:**

- RM (relationship manager) tablet app with offline capture.
- Merchant self-service web form.
- OCR (text recognition) of KTP (ID card), NPWP (tax ID) and NIB (business licence).
- eKYC (liveness check and face match against Dukcapil, the civil registry), through the vendor VeriData.
- Screening against sanctions, PEP (politically exposed person) and internal watchlists.
- Rules-based risk scoring.
- A back-office review queue.
- Account creation in core banking and the merchant management system (MMS), and QRIS merchant ID generation.
- Notifications by WhatsApp and SMS.
- Reporting events and an audit trail.

**Out of scope:**

- Credit limit setting for merchant loans (a separate initiative).
- Changes to the core banking system.
- QRIS switching.
- Migration of the 260,000 existing merchants.
- GenAI document extraction. The bank has no approved large language model (LLM) platform for customer data.

### 2.2 Business context

| Measure | Value |
|---|---|
| Time from first visit to active account | 9 business days (last two quarters) |
| Target time | Under 2 business days for straightforward cases |
| Merchants lost during onboarding | About 30% (SME unit estimate) |
| Volume today | About 1,100 applications a day |
| Volume at peak (month end, before Lebaran) | 4,000 applications a day |
| Time of day | About 40% of applications arrive between 10:00 and 13:00 |

Pak Darmawan (business head) set the 2-day target. Two digital banks onboard merchants on the same day.

The process today: the RM collects documents on paper and scans them. The onboarding back office in Surabaya keys the data into core banking and the MMS separately. Compliance screens by hand.

A 2023 attempt with another vendor was shelved after its pilot. It was a monolith on WebSphere, and the business rules sat in stored procedures. This design keeps risk rules outside the services, in Drools (section 4).

### 2.3 Stakeholders and what each needs

| Reader | Job with this document | Where to read |
|---|---|---|
| ARB | Approve the architecture and make decisions 1 to 4 | Sections 1, 4, 10, 12 |
| Security team (Pak Yusuf) | Check the design against the bank security standard and the PDP Law | Sections 3, 7, 8 |
| Delivery tech lead | Build and operate the system | Sections 5, 6, 9, 11 |
| SME business team (Pak Darmawan) | Check the target and the plan | Sections 1, 2, 11 |

### 2.4 Quality goals

| Quality | Target |
|---|---|
| Availability | 99.5% from 07:00 to 22:00 WIB, 99% otherwise |
| Performance | p95 (95th percentile) API response under 800 ms at the BFF, excluding calls to VeriData |
| Throughput | 4,000 applications a day and 120 concurrent users, with 2x headroom |
| Recovery | RPO (recovery point objective) 15 minutes, RTO (recovery time objective) 4 hours |
| Retention | Application data and documents kept 10 years after the relationship ends |
| Audit | Every status change and human decision logged with user, time and reason |

## 3. Constraints, assumptions and dependencies

### 3.1 Constraints

| Constraint | Effect on the design |
|---|---|
| Customer data runs only on the bank's private OpenShift in the Jakarta data centre. Public cloud is allowed only for non-customer-data workloads, after a separate approval. | All services, stores and backups run on OpenShift. Public cloud is a candidate only for static web assets and notification templates. |
| OJK regulation POJK 11/2022 (OJK rule on IT for banks) requires the system, data centre and DR centre to be in Indonesia. The bank reads this to mean no customer data, including backups, leaves Indonesia. | DR is in a second Indonesian site. SaaS options that cannot host in Indonesia are out (Option C). |
| All core banking integration goes through Kong and the enterprise service bus (ESB). No direct database access. | The Account service calls a Kong API. |
| Staff sign in with Azure AD (Entra ID) with MFA (multi-factor authentication). Merchants sign in with an OTP sent to their phone. | See section 8. |
| Encryption at rest with keys in the bank HSM (hardware security module). TLS (transport encryption) 1.2 or higher. Penetration test by the bank's approved third party before go-live. | See sections 8 and 11. |
| Backend: Java 17 and Spring Boot. Mobile: Kotlin. Bank operations does not support Node.js in production. | No Node.js service. |
| Production infrastructure running cost: at most USD 20,000 a month. | See section 7. |

### 3.2 Assumptions

| Assumption | Owner | If it is false |
|---|---|---|
| RMs keep their Android tablets (Android 12 or later). No new hardware. | Not named in sources | The RM app needs a new device plan. |
| VeriData's rate limit of 50 requests a second covers the peak. | Not named in sources | eKYC calls queue, and applications slow down. |
| The risk team owns the Drools rules after go-live. | Risk team | Rule changes need a release by the delivery team. |
| The MMS upgrade to version 7.2 happens in January 2027. | MMS vendor and bank | The merchant creation API does not exist (it needs 7.2). The bank runs 7.0. |
| The bank's pen test vendor is available in May 2027. | Not named in sources | The pen test slips and go-live slips with it. |

### 3.3 Dependencies

| Dependency | What we need | Date |
|---|---|---|
| Core banking team (Rina Wijaya, product owner) | Customer-create and account-open API on Kong. Today it exists only on the ESB. **On the critical path.** | 28 February 2027 (committed) |
| VeriData | Liveness and Dukcapil face match API | Contract ends June 2027. Renewal not started. |
| MMS vendor | Merchant creation API (exists in 7.2) | January 2027 upgrade |
| Bank IAM (identity and access management) team | Entra ID app registrations and role groups | Date not given |
| Bank network team | Firewall rules for VeriData and Dukcapil endpoints | Date not given |
| Bank platform team | Load test of the shared Kafka cluster quota before Lebaran | Date not given |

## 4. Solution strategy: new microservices with a workflow engine

The team compared three options in workshop 2 and chose Option B.

| Option | Result | Reason |
|---|---|---|
| A: extend the existing MMS (a vendor product) with custom screens | Rejected | The vendor roadmap has no mobile capture. Customisation was quoted at about USD 410,000 with a 9-month lead time. |
| **B: new microservices on OpenShift with a workflow engine** | **Chosen** | Meets the residency and stack constraints. |
| C: buy a SaaS onboarding platform | Rejected | None of the three shortlisted vendors can host in Indonesia on the bank's private cloud. This conflicts with POJK 11/2022. |

**Main design decisions:**

| Decision | Reason |
|---|---|
| Camunda 8, self-managed, runs the workflow as a BPMN (process model) process. One application is one process instance. | The business team sees the process. It gives SLA (service level agreement) timers and human tasks for manual review. The bank's operations team already runs Camunda for loan origination, and we reuse its Helm charts and dashboards. |
| Temporal was considered and not chosen. | The bank's architecture team prefers Camunda. |
| Business rules for risk scoring live in Drools, outside the services. | The risk team changes rules without a release. This addresses the stored-procedure problem of the 2023 attempt. |
| Event-driven design on the bank's shared Kafka cluster. | Services stay loosely coupled. The orchestrator listens to events and sends commands. |
| One PostgreSQL database for each service. | Each service owns its data. |

## 5. Architecture overview

### 5.1 System context

| External system | Direction | Purpose | Owner |
|---|---|---|---|
| VeriData | MOP calls out | Liveness check and Dukcapil face match | Vendor |
| Dukcapil | Through VeriData | Civil registry match | Government |
| Screening engine (FircoSoft) | MOP calls out | Sanctions, PEP and internal watchlist | Bank |
| Core banking | MOP calls out, through Kong | Create customer and current account | Core banking team |
| MMS | MOP calls out | Create merchant | MMS vendor |
| QRIS ID generator | MOP calls out | Generate the QRIS merchant ID | Not named in sources |
| WhatsApp and SMS | MOP calls out | Notify the merchant and the RM | Not named in sources |
| Entra ID | MOP calls out | Staff sign-in with MFA | Bank IAM (identity and access management) team |
| Bank data lake | MOP publishes events through Kafka | Reporting. MOP does nothing beyond publishing. | Bank data team |

Users: RMs, merchants, back-office staff, compliance staff and the SME business team.

### 5.2 Container view (technical detail)

| Layer | Component | Notes |
|---|---|---|
| Channels | RM app (Kotlin, Android) | Offline-first, encrypted local storage, syncs when online |
| | Merchant web form (React) | Served from the bank's CDN or web servers (decision 3). Pre-fills from NIB OSS (the national Online Single Submission business licence data) where possible. |
| | Backend-for-frontend (BFF) service | Both channels call it. The p95 target of 800 ms applies here. |
| Orchestration | Onboarding orchestrator (Camunda 8) | BPMN process, SLA timers, human tasks for the review queue |
| Domain services (Spring Boot) | Application | Owns the application record |
| | Document | Stores documents in MinIO (the bank's S3-compatible object store). Calls OCR. |
| | KYC | Wraps VeriData |
| | Screening | Wraps FircoSoft |
| | Risk scoring | Drools rules. Output: low, medium or high. |
| | Account | Calls core banking through Kong |
| | Merchant | Calls the MMS and the QRIS ID generator |
| | Notification | WhatsApp and SMS |
| Events | Kafka (bank's shared cluster) | Events such as ApplicationSubmitted, KycCompleted, ScreeningCompleted, AccountOpened |
| Data | PostgreSQL 15 (bank's managed service on OpenShift), MinIO, Redis | Redis holds sessions and idempotency keys |

### 5.3 Key flows

**Happy path (low risk), under 15 minutes of system time:**

1. The RM submits the application.
2. The Document service runs OCR.
3. The KYC service calls VeriData (6 to 20 seconds).
4. The Screening service checks the lists.
5. The Risk scoring service returns low risk.
6. The Account service creates the customer and account in core banking.
7. The Merchant service creates the merchant and the QRIS ID.
8. The Notification service sends the WhatsApp message.

**Medium risk** goes to the back-office work queue as a human task. The 2-day target allows for this. High-risk handling is not described in the sources (see section 12).

**Failure case: core banking is offline at night.** Online account creation works only from 05:00 to 23:00. A batch window runs at night. An application approved at night waits in the orchestrator on a timer and retries at 05:00. If core banking returns an error, the orchestrator retries 3 times with backoff. It then raises a human task for the back office.

## 6. Data architecture

| Data | Store | Classification and handling |
|---|---|---|
| Application record and status | PostgreSQL, one database for each service | Personal data |
| KTP, NPWP, NIB and premises photos | MinIO | Sensitive personal data under the PDP (personal data protection) Law, UU 27/2022. Encrypted with HSM keys. |
| Sessions and idempotency keys | Redis | Short-lived |
| Domain events | Kafka | Feed the bank data lake for reporting |
| Documents on the RM tablet | Encrypted local storage | Wiped after successful sync or after 72 hours |

- **Residency:** all stores, backups and the DR copy stay in Indonesia.
- **Retention:** application data and documents are kept 10 years after the relationship ends, under the bank's records policy.
- **Open:** whether OCR-extracted fields follow the same 10-year rule (section 12).

## 7. Infrastructure and cost

Production runs on the bank's OpenShift cluster in the Jakarta data centre. The DR environment runs in a second Indonesian site. The bank has two DR sites (Batam and Surabaya) and has not chosen one for MOP.

| DR site | For | Against |
|---|---|---|
| Batam | More spare capacity | Higher latency to the back office |
| Surabaya | Lower latency to the back office | Less spare capacity |

Kafka replication and PostgreSQL streaming replication must be set up to the chosen site. The RPO depends on that site. The 15-minute RPO is a target, not yet confirmed for either site.

**Monthly production running cost (sizing sheet v3):**

| Item | USD a month |
|---|---|
| OpenShift capacity charge-back | 9,800 |
| Managed PostgreSQL | 3,100 |
| Camunda enterprise licence | 2,700 |
| Monitoring and logging | 1,600 |
| MinIO storage (grows about USD 150 a month) | 1,200 |
| **Total** | **18,400** |

- The cap is USD 20,000, so headroom is USD 1,600 a month.
- If MinIO is the only item that grows, the cap is reached after about 11 months. This is derived, not in the sizing sheet.
- VeriData per-check fees are not in this total. They sit on the business budget.
- Dev, SIT and UAT environments add about USD 6,200 a month. They are on the project budget.
- The sources do not say whether the DR environment is in the USD 18,400. The team must confirm this before the ARB review.

## 8. Security and compliance (for the security team)

| Area | Design |
|---|---|
| Staff identity | Entra ID with MFA. Role groups from the bank IAM team. |
| Merchant identity | OTP to the merchant's phone number |
| Encryption at rest | HSM-held keys. Documents in MinIO are encrypted. |
| Encryption in transit | TLS 1.2 or higher |
| Document access | Only through the Document service, with role checks |
| Core banking access | Only through Kong and the ESB. No direct database access. |
| Personal data | KTP images are sensitive personal data under the PDP Law (UU 27/2022) |
| Tablet storage | Documents encrypted locally. Wiped after sync or after 72 hours. |
| Audit | Every status change and human decision logged with user, time and reason |
| Testing | Pen test by the bank's approved third party before go-live. Planned for May 2027, in parallel with the build. |

**Threat model status:** Pak Yusuf's team asked for a threat model before the ARB. A draft STRIDE analysis exists. It has two open items:

1. Offline storage on tablets. A lost device widens the attack surface.
2. The OTP flow for merchants.

The sources do not say if the draft will be complete by 15 January. The team must confirm this date with Pak Yusuf's team.

## 9. Reliability, performance and capacity

| Topic | Design |
|---|---|
| Availability | 99.5% in business hours, 99% otherwise |
| Peak load | 4,000 applications a day and 120 concurrent users, with 2x headroom (8,000 a day) |
| Load shape | About 40% of applications arrive between 10:00 and 13:00 |
| Recovery | RPO 15 minutes, RTO 4 hours, to the DR site chosen in decision 2 |
| Idempotency | Redis idempotency keys protect retries to core banking and other services |
| Risk to capacity | The load before Lebaran can exceed the shared Kafka cluster quota. The platform team asked for a load test. |
| Risk to VeriData | The limit of 50 requests a second is an assumption (section 3.2) |

## 10. Risks: VeriData renewal and the core banking API decide the 2-day target

The workshop board did not score these risks. The sources name no mitigation owners except where shown. Likelihood and impact are not yet scored.

| ID | Risk | Effect | Mitigation | Owner |
|---|---|---|---|---|
| R1 | VeriData contract ends in June 2027. No renewal started. | eKYC stops. Every application goes to manual review. The 2-day target fails. The June date falls before the August pilot. | Name an owner (decision 4) and start renewal | Not clear: procurement says the SME unit |
| R2 | Core banking API late (due 28 February 2027) | Account service has no real interface. SIT slips. | Track as a critical-path item | Rina Wijaya |
| R3 | Few Camunda skills: two engineers have production experience | Delivery slows | Reuse the loan origination deployment patterns | Not named in sources |
| R4 | Offline capture on tablets increases the attack surface (lost devices) | Possible leak of KTP images | Local encryption, 72-hour wipe, threat model item 1 | Delivery team and security team |
| R5 | Lebaran peak exceeds the shared Kafka quota | Slow or failed processing | Load test requested by the platform team | Bank platform team |
| R6 | The 2023 failure left some stakeholders sceptical. The back-office team worries about headcount. | Weak adoption | Not in sources | Not named in sources |
| R7 | MMS upgrade to 7.2 slips | No merchant creation API | Not in sources | MMS vendor and bank |

## 11. Delivery plan (indicative)

| Step | Date |
|---|---|
| ARB review and approval | 15 January 2027 |
| Build starts, in three increments | 1 February 2027 to May 2027 |
| Core banking API due | 28 February 2027 |
| Pen test (in parallel with build) | May 2027 |
| SIT | June 2027 |
| UAT | July 2027 |
| Pilot in two regions (Jakarta and Surabaya) | From August 2027 |
| Full rollout | Depends on the pilot results |

Pak Darmawan wants a demo of the RM app capture flow at the steering committee in March 2027.

## 12. Open questions and decisions needed

| # | Question | Owner | Due |
|---|---|---|---|
| 1 | Batam or Surabaya for DR? | Bank infrastructure team and ARB | 15 January 2027 |
| 2 | Who owns the VeriData renewal: SME unit or procurement? | SME unit and procurement | Date to set by ARB |
| 3 | Public CDN (needs public cloud approval) or the bank's web servers for the merchant form? | ARB and bank security team | Date to set by ARB |
| 4 | Does iOS support belong in phase 1? Two regions asked. The current answer is no. | Not named in sources | Date to set by ARB |
| 5 | Do OCR-extracted fields follow the same 10-year retention rule as documents? | Not named in sources | Date to set by ARB |
| 6 | Is the DR environment inside the USD 18,400 a month? | Solution team | Before 15 January 2027 |
| 7 | How are high-risk applications handled (reject or review)? The sources describe only low and medium risk. | Solution team with the risk team | Before 15 January 2027 |

## 13. Glossary and references

| Term | Meaning |
|---|---|
| ARB | Architecture Review Board |
| BFF | Backend-for-frontend: the one API that the channels call |
| BPMN | Business Process Model and Notation: a standard for process diagrams |
| eKYC | Electronic know-your-customer identity check |
| ESB | Enterprise service bus: the bank's integration layer for older systems |
| HSM | Hardware security module: holds encryption keys |
| Kong | The bank's API gateway |
| MMS | Merchant management system (a vendor product) |
| MinIO | S3-compatible object store |
| OJK | Indonesian financial services authority |
| PDP Law | Personal data protection law, UU 27/2022 |
| PEP | Politically exposed person |
| QRIS | Indonesian national QR payment standard |
| RM | Relationship manager |
| RPO, RTO | Recovery point and recovery time objectives |
| SIT, UAT | System integration test, user acceptance test |
| STRIDE | A threat classification method (spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege) |

**References:** MOP architecture notes v0.7. Sizing sheet v3. POJK 11/2022. UU 27/2022.
