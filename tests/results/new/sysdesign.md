# Merchant Onboarding Platform: system design for the Architecture Review Board

Status: draft v0.7 for Architecture Review Board (ARB) review on 15 January 2027.

## 1. Executive summary

The platform lets a relationship manager (RM) or merchant apply on a tablet or web form for a QRIS (Indonesian QR standard) acquiring account and a business current account. Today the paper process takes 9 business days. The target is under 2 for straightforward cases.

The team chose Option B: new microservices on the bank's private OpenShift platform, with Camunda 8 running the onboarding workflow (section 5). Production running cost is about USD 18,400 a month, under the USD 20,000 cap (section 8). Build starts 1 February 2027 and the pilot in August 2027.

**Decision needed:** the ARB approves the target architecture on 15 January 2027. The ARB also decides the disaster recovery (DR) site (section 11).

## 2. Introduction and goals

### 2.1 Scope and business drivers

The SME unit estimates about 30% of merchants who start do not finish. Two digital banks onboard merchants same day.

| Item | Value |
|---|---|
| Time from first visit to active account | 9 business days today, under 2 for straightforward cases |
| Applications a day | About 1,100 today, 4,000 at peak (month end, before Lebaran) |
| Peak users | About 120 concurrent RM and back-office users |
| Daily pattern | About 40% of applications arrive 10:00 to 13:00 |

Out of scope for phase 1: credit limit setting, changes to core banking, QRIS switching, and migration of the 260,000 existing merchants.

### 2.2 Quality goals

| Quality | Target |
|---|---|
| Availability | 99.5% from 07:00 to 22:00 WIB, 99% otherwise |
| Performance | p95 (95th percentile) BFF API response under 800 ms, excluding VeriData calls |
| Throughput | 4,000 applications a day and 120 concurrent users, with 2x headroom |
| RPO (maximum data loss) | 15 minutes |
| RTO (maximum time to recover) | 4 hours |
| Retention | Application data and documents for 10 years after the relationship ends |
| Audit | Every status change and human decision logged with user, time and reason |

## 3. Functional capabilities

- RM Android app with offline capture of the application, documents and photos.
- Merchant web form for online sellers, pre-filled from NIB (business licence) data on the OSS (Online Single Submission) portal where possible.
- Document OCR (text extraction) for KTP (national ID), NPWP (tax ID) and NIB.
- eKYC (electronic identity check): liveness check and face match against Dukcapil, the civil registry, through the vendor VeriData.
- Screening against sanctions, PEP (politically exposed persons) and the bank's watchlist.
- Risk score (low, medium, high) that selects straight-through processing or manual review (with a back-office queue).
- Account creation in core banking, merchant creation in the merchant management system (MMS), and QRIS merchant ID generation.
- WhatsApp and SMS notifications, reporting and an audit trail.

## 4. Constraints, assumptions and dependencies

### 4.1 Constraints

- **Hosting:** customer data runs only on the bank's private OpenShift in the Jakarta data centre. Public cloud needs a separate approval and suits only non-customer data (templates, static assets).
- **Data residency:** OJK (financial regulator) rule POJK 11/2022 requires the system, data centre and DR centre in Indonesia. The bank's reading: customer data and backups stay in Indonesia.
- **Integration:** all core banking calls go through the Kong API gateway, or the enterprise service bus (ESB) for older systems. No direct database access.
- **Identity:** staff use Azure AD (Entra ID) with MFA (multi-factor authentication). Merchants use an OTP (one-time password) sent to their phone.
- **Security standard:** encryption at rest with keys in the bank's HSM (hardware security module), TLS 1.2 or higher, and a pen test by the bank's approved third party before go-live.
- **Stack:** Java 17 with Spring Boot for backend, Kotlin for mobile. Operations does not support Node.js in production.
- **Cost:** production running cost is capped at USD 20,000 a month.

### 4.2 Assumptions

- RMs keep their Android 12 or later tablets.
- VeriData's rate limit of 50 requests a second covers the peak.
- The risk team owns the Drools rules after go-live.
- The MMS upgrade to version 7.2 happens in January 2027.
- The bank's pen test vendor is available in May 2027.

### 4.3 Dependencies

| Dependency | What we need | Owner and date |
|---|---|---|
| Core banking | Customer-create and account-open API on Kong (today only on the ESB) | Rina Wijaya, core banking product owner, committed 28 February 2027 |
| VeriData | Liveness and Dukcapil face match API | Contract ends June 2027 (see section 9) |
| MMS vendor | Merchant creation API, in version 7.2 (bank runs 7.0) | Upgrade planned January 2027 |
| Bank IAM team | Entra ID app registrations and role groups | None given |
| Bank network team | Firewall rules for VeriData and Dukcapil endpoints | None given |

The core banking API is on the critical path. Without it, the Account service has no real interface and SIT (system integration testing) slips.

## 5. Solution strategy and alternatives

The team compared three options.

| Option | Result | Reason |
|---|---|---|
| A: extend the existing MMS with custom screens | Rejected | The vendor roadmap has no mobile capture. Customization was quoted at about USD 410,000 with a 9-month lead time. |
| B: new microservices on OpenShift with a workflow engine | **Chosen** | Meets hosting and residency constraints. |
| C: buy a SaaS onboarding platform | Rejected | None of the three shortlisted vendors can host in Indonesia on the bank's private cloud. This breaks the OJK residency rule. |

The team also considered Temporal. The bank's architecture team prefers Camunda because operations already runs it for the loan origination system. We reuse its Helm charts and dashboards.

## 6. Architecture overview (technical detail)

### 6.1 Building blocks

The design is modular and event-driven, on OpenShift.

| Layer | Components |
|---|---|
| Channels | RM app (Kotlin, offline-first, encrypted local storage, syncs when online). Merchant web form (React, served from the bank's CDN). Both call a backend-for-frontend (BFF) service. |
| Orchestrator | Camunda 8, self-managed on OpenShift. Each application is one BPMN (business process model) instance, with SLA timers and human tasks. |
| Domain services (Spring Boot) | Application (owns the record). Document (stores files in MinIO, calls OCR). KYC (wraps VeriData). Screening (wraps the bank's FircoSoft engine). Risk scoring (Drools rules, so the risk team changes rules without a release). Account (calls core banking through Kong). Merchant (calls MMS and the QRIS ID generator). Notification. |
| Events | The bank's shared Kafka cluster carries domain events (ApplicationSubmitted, KycCompleted, ScreeningCompleted, AccountOpened). The orchestrator listens to events and sends commands. |
| Data | PostgreSQL 15 with one database per service (bank's managed Postgres). MinIO (S3-compatible) for documents. Redis for sessions and idempotency keys. Reporting data reaches the bank's data lake through Kafka events. |

### 6.2 Key flows

**Happy path:**
1. The RM submits the application.
2. The Document service runs OCR.
3. The KYC service calls VeriData for liveness and Dukcapil face match (typically 6 to 20 seconds).
4. The Screening service checks the lists.
5. The Risk scoring service returns low risk.
6. The Account service creates the customer and account in core banking.
7. The Merchant service creates the merchant and QRIS ID.
8. The Notification service sends the WhatsApp message.

Target for a low-risk case: under 15 minutes of system time.

**Core banking night window:** core banking accepts online account creation only from 05:00 to 23:00. The orchestrator holds night approvals with a timer and retries at 05:00. If core banking returns an error, the orchestrator retries 3 times with backoff. Then it raises a human task for the back office.

## 7. Security and compliance

- **Personal data:** KTP images are sensitive personal data under the PDP Law (UU 27/2022). Documents are encrypted at rest in MinIO with keys in the HSM.
- **Access:** only the Document service reads documents, with role checks.
- **Offline storage:** the RM app stores captured documents encrypted. It wipes them after successful sync or after 72 hours.
- **Threat model:** Pak Yusuf's team asked for it before the ARB. A draft STRIDE (standard threat classification) analysis exists. Open items: tablet offline storage and the merchant OTP flow.

## 8. Infrastructure, reliability and cost

Production runs on the bank's OpenShift cluster in the Jakarta data centre. DR runs in a second Indonesian region. The bank has two DR sites and has not chosen one: Batam has more spare capacity, and Surabaya has lower latency to the back office. Kafka and Postgres streaming replication go to the chosen site, and the 15-minute RPO depends on it.

Lebaran load may exceed the shared Kafka quota. The platform team asked for a load test.

| Production cost item (sizing sheet v3) | USD a month |
|---|---|
| OpenShift capacity charge-back | 9,800 |
| Managed Postgres | 3,100 |
| MinIO storage (grows about 150 a month) | 1,200 |
| Camunda enterprise licence | 2,700 |
| Monitoring and logging | 1,600 |
| **Total** | **18,400** |

VeriData per-check fees are not included (business budget). Dev, SIT and UAT add about USD 6,200 a month (project budget).

## 9. Risks

The workshop board has not scored these.

| Risk | Detail |
|---|---|
| VeriData contract lapses | The contract ends June 2027 and procurement has not started renewal. If it lapses, eKYC stops and every application goes to manual review, which defeats the 2-day target. Procurement says the SME unit decides. The bank-side owner is not clear. |
| Core banking API late | Committed for 28 February 2027 (section 4.3). Delay pushes SIT back. |
| Thin Camunda skills | Two delivery engineers have production experience. |
| Offline capture | Lost tablets widen the attack surface. |
| Stakeholder doubt | The 2023 vendor attempt failed after its pilot. The back office team worries about losing headcount. |

## 10. Timeline (indicative)

| Date | Milestone |
|---|---|
| 15 January 2027 | ARB review |
| 1 February 2027 | Build starts, in three increments through May |
| March 2027 | Steering committee demo of RM app capture (Pak Darmawan) |
| May 2027 | Pen test, in parallel with build |
| June 2027 | SIT |
| July 2027 | UAT |
| August 2027 | Pilot in Jakarta and Surabaya. Rollout depends on pilot results. |

## 11. Decisions needed and open questions

| # | Question | Who decides |
|---|---|---|
| 1 | Approve the target architecture (Option B) | ARB, 15 January 2027 |
| 2 | DR site: Batam or Surabaya | Bank infrastructure team and the ARB |
| 3 | Who owns the VeriData renewal: SME unit or procurement | To agree between SME unit and procurement |
| 4 | Does the merchant web form go on the public CDN (needs a separate public cloud approval) or on the bank's own web servers | Not assigned in the source |
| 5 | Is iOS for RMs needed in phase 1 (two regions asked, current answer is no) | Not assigned in the source |
| 6 | Do OCR-extracted fields follow the same 10-year retention rule as documents | Not assigned in the source |
