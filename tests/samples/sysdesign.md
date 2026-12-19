# Merchant Onboarding Platform: architecture notes (working draft v0.7)

Compiled from the architecture workshops (4 sessions, 11 to 22 November), the solution team's Confluence pages and the Slack thread with the bank's IT architecture team. These notes are long because we wanted everything in one place before we write the proper document for the Architecture Review Board (ARB).

## 1. Where this came from

As everyone knows, Bank Nusantara's SME banking unit has been trying to digitize merchant onboarding for a while. There was an earlier attempt in 2023 with a different vendor that was shelved after the pilot, mostly because it was built as a single monolith on the bank's on-prem WebSphere stack and it could not keep up with the KYC vendor changes. We had several discussions about why that failed and the general consensus is that it was a mix of tight coupling, no clear ownership on the bank side, and the fact that the business rules lived in stored procedures that nobody wanted to touch.

Today a merchant (a small shop, a restaurant, an online seller) who wants a QRIS acquiring account and a business current account goes through a mostly paper process. The relationship manager (RM) collects documents (KTP, NPWP, NIB business licence, photos of the premises, bank statements), scans them, emails them to the onboarding back office in Surabaya, the back office keys everything into the core banking system and the merchant management system separately, compliance does a manual screening, and then the account gets opened. Measured over the last two quarters, the average time from first visit to an active account is 9 business days. The business head (Pak Darmawan) has been very clear that the target is under 2 business days for straightforward cases, because competitors (two digital banks in particular) onboard merchants same-day and we are losing merchants to them. The SME unit estimates we lose roughly 30% of merchants who start the process.

Volumes: today about 1,100 applications a day across all regions. The business plan assumes growth to 4,000 applications a day at peak (end of month and before Lebaran), with around 120 concurrent RM and back-office users at peak. Applications are spiky: about 40% arrive between 10:00 and 13:00.

## 2. What we want the system to do (rough)

The main capabilities discussed in the workshops, in no particular order:

- RM mobile app (Android tablets, which RMs already have) to capture the application, documents and photos, with offline capture because some markets have poor signal.
- Merchant self-service web form for online sellers, which pre-fills from the NIB OSS (Online Single Submission) data where possible.
- Document OCR and data extraction for KTP, NPWP and NIB.
- eKYC: liveness check and face match against Dukcapil (the civil registry) through the KYC vendor VeriData.
- Screening against sanctions, PEP and the bank's internal watchlist.
- A rules-based risk scoring step (low, medium, high) that decides straight-through processing or manual review.
- A back-office work queue for manual review cases.
- Account creation in core banking (customer and current account) and merchant creation in the merchant management system (MMS), plus QRIS merchant ID generation.
- Notifications to the merchant (WhatsApp and SMS) and the RM.
- Reporting for the SME business team and audit trail for compliance.

There was a lot of discussion about whether to also include credit limit setting for merchant loans. It was agreed this is out of scope for phase 1 and will be a separate initiative. Also out of scope: changes to the core banking system itself, the QRIS switching, and migrating the 260,000 existing merchants.

## 3. Constraints we were told about

Some of these came up late, so they are scattered across the workshop notes:

- Must run on the bank's approved cloud, which is the bank's private OpenShift platform in the Jakarta data centre for anything holding customer data. Public cloud is allowed only for non-customer-data workloads (for example the notification templates and the static web assets) after a separate approval.
- OJK regulation (POJK 11/2022 on IT for banks) requires that the electronic system and the data centre and disaster recovery centre are in Indonesia. The bank's interpretation is that customer data must not leave Indonesia, including backups.
- All integrations to core banking go through the bank's API gateway (Kong) and the enterprise service bus for the older systems. No direct database access to core banking.
- Identity for staff users must use the bank's Azure AD (Entra ID) with MFA. Merchant users authenticate with OTP to their phone number.
- The bank's security standard requires encryption at rest with keys in the bank's HSM, TLS 1.2 or higher, and penetration testing before go-live by the bank's approved third party.
- Java 17 and Spring Boot are the bank's preferred stack for backend services; the mobile team is Kotlin. The bank's ops team does not support Node.js in production (they said this twice).
- The project budget for infrastructure running cost is capped at USD 20,000 a month for production.

## 4. Proposed architecture (what the solution team has converged on)

After a fair amount of back and forth, the team converged on a modular, event-driven design on OpenShift. We considered three overall options in workshop 2:

- Option A: extend the existing MMS (a vendor product) with custom screens. Rejected: the vendor's roadmap does not support mobile capture, and customization fees were quoted at about USD 410,000 with a 9-month lead time.
- Option B: a set of new microservices on OpenShift with an orchestration engine for the onboarding workflow. This is the one we are going with.
- Option C: buy a SaaS onboarding platform. Rejected because none of the three shortlisted vendors could host in Indonesia on the bank's private cloud, which conflicts with the OJK data residency constraint.

The main building blocks in Option B:

- **Channel layer**: RM app (Kotlin, offline-first with encrypted local storage, sync when online) and the merchant web form (React, served from the bank's CDN). Both call a backend-for-frontend (BFF) service.
- **Onboarding orchestrator**: Camunda 8 (self-managed on OpenShift) runs the onboarding workflow as a BPMN process. Each application is one process instance. This gives the business team a visible process, timers for SLAs, and human tasks for the manual review queue. We discussed Temporal as an alternative; the bank's architecture team prefers Camunda because the operations team already runs it for the loan origination system.
- **Domain services** (Spring Boot): Application service (owns the application record), Document service (stores documents in the bank's S3-compatible object store, MinIO, and calls OCR), KYC service (wraps VeriData), Screening service (wraps the bank's existing screening engine, FircoSoft), Risk scoring service (rules in Drools, so the risk team can change rules without a release), Account service (calls core banking through Kong), Merchant service (calls MMS and the QRIS ID generator), Notification service.
- **Events**: Kafka (the bank's shared cluster) for domain events (ApplicationSubmitted, KycCompleted, ScreeningCompleted, AccountOpened and so on). The orchestrator listens to events and sends commands.
- **Data**: PostgreSQL 15 (one database per service, on the bank's managed Postgres on OpenShift), MinIO for documents, Redis for session and idempotency keys. Reporting data flows through Kafka to the bank's data lake (out of scope for us beyond publishing events).

Key flow (happy path): RM submits application, Document service runs OCR, KYC service calls VeriData (liveness plus Dukcapil face match, typically 6 to 20 seconds), Screening service checks lists, Risk scoring decides low risk, Account service creates the customer and account in core banking, Merchant service creates the merchant and QRIS ID, Notification service sends the WhatsApp message. Target end-to-end for a low-risk case is under 15 minutes of system time; the 2-day target allows for manual review on medium-risk cases.

Failure case we discussed at length: core banking is available only 05:00 to 23:00 for online account creation (batch window at night). Applications approved at night wait in the orchestrator with a timer and retry at 05:00. If core banking returns an error, the orchestrator retries 3 times with backoff and then raises a human task for the back office.

## 5. Non-functional requirements (agreed in workshop 3)

- Availability: 99.5% during business hours (07:00 to 22:00 WIB), 99% otherwise.
- Performance: p95 API response under 800 ms for the BFF, excluding calls to VeriData.
- Throughput: 4,000 applications a day at peak, 120 concurrent users, with 2x headroom.
- RPO 15 minutes, RTO 4 hours.
- Data retention: application data and documents 10 years after the relationship ends, per the bank's records policy.
- Audit: every status change and every human decision logged with user, time and reason.

## 6. Security notes

Documents (KTP images in particular) are sensitive personal data under the PDP Law (UU 27/2022). They are encrypted at rest in MinIO with keys in the HSM. Access to documents is through the Document service only, with role checks. The RM app stores captured documents encrypted locally and wipes them after successful sync or after 72 hours. The bank's security team (Pak Yusuf's team) wants a threat model before the ARB. We have a draft STRIDE analysis; the main open items are the offline storage on tablets and the OTP flow for merchants.

## 7. Infrastructure and cost

Production runs on the bank's OpenShift cluster in the Jakarta DC, with a DR environment in a second Indonesian region. The bank has two DR sites, Batam and Surabaya, and has not decided which one this platform will use. Batam has more spare capacity, Surabaya has lower latency to the back office. This matters because Kafka replication and Postgres streaming replication need to be set up to the chosen site, and the RPO depends on it.

Estimated monthly running cost for production (from the sizing sheet, v3): OpenShift capacity charge-back USD 9,800, managed Postgres USD 3,100, MinIO storage USD 1,200 (growing about USD 150 a month), Camunda enterprise licence USD 2,700, VeriData per-check fees not included (on the business budget), monitoring and logging USD 1,600. Total about USD 18,400 a month, under the USD 20,000 cap. Non-production environments (dev, SIT, UAT) add about USD 6,200 a month but are on the project budget.

## 8. Dependencies

- Core banking team: needs to expose a customer-create and account-open API on Kong (today it only exists on the ESB). Rina Wijaya (core banking product owner) has committed to 28 February 2027. This is on the critical path: without it, the Account service cannot be built against a real interface and SIT slips.
- VeriData: liveness and Dukcapil face match API. Contract question below.
- MMS vendor: needs an API for merchant creation; exists in version 7.2, the bank runs 7.0, upgrade planned for January.
- Bank's IAM team: Entra ID app registrations and role groups.
- Bank's network team: firewall rules for VeriData and Dukcapil endpoints.

## 9. Risks (from the workshop board, not yet scored properly)

- The VeriData contract ends in June 2027 and procurement has not started a renewal. If it lapses, eKYC stops and every application goes to manual review, which kills the 2-day target. Owner on the bank side is not clear; procurement says it is the SME unit's call.
- Core banking API delivery date (above).
- Camunda skills on the delivery team are thin; two engineers have production experience.
- Offline capture on tablets increases the attack surface (lost devices).
- Spiky load before Lebaran could exceed the shared Kafka cluster's quota; the platform team has asked for a load test.
- The 2023 failure has made some stakeholders sceptical; the back office team in particular is worried about losing headcount.

## 10. Assumptions

- RMs keep their current Android tablets (Android 12 or later); no new hardware.
- VeriData's API rate limit (50 requests a second) is enough for the peak.
- The risk team will own the Drools rules after go-live.
- MMS upgrade to 7.2 happens in January 2027.
- The bank's pen test vendor is available in May 2027.

## 11. Open questions and things we need decided

- DR site: Batam or Surabaya (needs the bank's infrastructure team and the ARB).
- Who owns the VeriData renewal (SME unit or procurement)?
- Does the merchant web form go on the public CDN (needs a separate public cloud approval) or the bank's own web servers?
- Do we need to support iOS for RMs in phase 1? (Two regions asked; current answer is no.)
- Retention: do OCR-extracted fields follow the same 10-year rule as the documents?

## 12. Timeline (indicative)

ARB review on 15 January 2027 is the next gate: the ARB needs to approve the target architecture so build can start on 1 February. Build in three increments through May, SIT in June, UAT in July, pen test in May (in parallel), and pilot in two regions (Jakarta and Surabaya) from August 2027. Full rollout depends on pilot results.

## 13. Misc notes

- Naming: the bank calls it "MOP" internally; the business calls it "Merchant Go".
- We should reuse the loan origination system's Camunda deployment patterns (Helm charts, monitoring dashboards).
- Someone asked about using a GenAI model for document extraction instead of OCR. Parked: the bank has no approved LLM platform for customer data yet.
- Pak Darmawan wants a demo of the RM app capture flow at the steering committee in March.
