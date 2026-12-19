# Heading templates for delivery documents

Use this file in SKILL.md step 2 as a starting point for the outline. Each template lists the usual headings for one document type, with one line on what goes under each. They come from published standards and common templates (sources at the end). They guide; they do not bind.

## How to use a template

- Start from the nearest type. The user decides what to keep, drop, rename or add.
- Sections marked "(optional)" are often left out. Keep a section when a reader needs it.
- Risks, assumptions, dependencies, constraints and open questions are easy to forget. Consider them for every type, and say in the outline if you leave them out.
- Show dropped sections as one line in the outline, so the user can put them back.
- A template from the user, the client or the company wins over this file. So does an RFP's own order.

### Parts that most documents share

- **Document control** (at the top, in a small table): title, version, status (draft, for review, approved), date, author, reviewers, approvers. Add a change history table for documents that have versions.
- **Glossary**: each term and abbreviation that a reader may not know, in one line each.
- **References**: linked documents, with version or date.
- **Appendices**: content that one reader needs and others skip: full tables, detailed diagrams, raw data, traceability. Name them Appendix A, B, C. Keep the main text readable without them.

The templates below name these parts where the type uses them.

## Contents

| Phase | Types |
|---|---|
| Pre-sales | [Proposal or RFP response](#proposal-or-rfp-response), [Estimate](#estimate), [Statement of work (SOW)](#statement-of-work-sow), [Discovery or assessment report](#discovery-or-assessment-report), [Gap analysis](#gap-analysis), [Business case or decision memo](#business-case-or-decision-memo) |
| Requirements | [BRD or URD](#brd-or-urd-business-or-user-requirements), [FRD or SRS](#frd-or-srs-functional-or-software-requirements), [PRD](#prd-product-requirements-document) |
| Design | [System design or solution architecture (HLD)](#system-design-or-solution-architecture-hld), [Design doc (lightweight)](#design-doc-lightweight), [Low-level design (LLD)](#low-level-design-lld), [ADR](#adr-architecture-decision-record), [Data model specification](#data-model-specification), [API specification](#api-specification), [Security design and threat model](#security-design-and-threat-model) |
| Build and test | [Test plan](#test-plan), [UAT plan](#uat-plan), [Deployment, release or cutover plan](#deployment-release-or-cutover-plan), [Runbook](#runbook) |
| Governance | [Project charter or initiation document](#project-charter-or-initiation-document), [Status report](#status-report), [Steering committee update](#steering-committee-update), [RAID log](#raid-log), [Change request](#change-request) |
| Closure | [Handover to operations](#handover-to-operations), [Project closure report](#project-closure-report), [Post-mortem](#post-mortem-incident-review), [Case study](#case-study) |
| Any phase | [Guide, how-to or explainer](#guide-how-to-or-explainer) |

---

## Pre-sales

### Proposal or RFP response

Sources: Shipley proposal guidance; common RFP response templates. When there is an RFP, its order and numbering win over this list.

1. **Executive summary**: the client's goal, what we propose, the price and timeline, and why us, in their terms.
2. **Understanding of your need**: their situation and problem, with their numbers, in their words.
3. **Proposed solution**: what we build or do, and how it solves the problem.
   - 3.1 Approach and method
   - 3.2 Architecture or solution overview (one diagram)
4. **Scope and deliverables**: what is in, what is out.
5. **Implementation plan and timeline**: phases, milestones, dates.
6. **Team and relevant experience**: named roles, and one or two similar projects with results.
7. **Security, compliance and support** (optional): how we meet their rules; SLAs, training, warranty.
8. **Pricing and commercial terms**: price table, payment milestones, validity.
9. **Assumptions, dependencies and exclusions**: what the price and dates depend on, and what the client provides.
10. **Risks** (optional): main delivery risks and how we handle them.
11. **Next steps**: what we need from the client, by when.
- **Appendix A: Compliance matrix** (for an RFP): each requirement, our response, the section reference.
- **Appendix B: Case studies, CVs, certificates.**

### Estimate

Sources: PMBOK "basis of estimates"; common software estimate templates.

1. **Summary**: the total, what it buys, and what the number is (effort, price or dates; do not mix them), with its range and confidence.
2. **Scope estimated**: features or work packages included, with the source document and version.
3. **Breakdown**: a table by work package or role: effort, rate, cost.
4. **Method**: how you estimated (bottom-up, comparison with a past project, three-point).
5. **Assumptions**: each one that changes the number, and by how much if it is false.
6. **Dependencies**: inputs from the client or third parties, with dates.
7. **Exclusions**: what the number does not cover.
8. **Risks and contingency**: the main risks, and the contingency amount and how you set it.
9. **Validity**: how long the estimate holds, and what triggers a new one.
- **Appendix A: Detailed work breakdown.**

### Statement of work (SOW)

Sources: US GSA SOW/PWS template; CGI sample SOW; university procurement SOW guidance.

1. **Introduction and background**: the parties, the agreement this SOW sits under, why the work is needed.
2. **Objectives**: what the work must achieve, measurably.
3. **Scope of work**: the tasks, by phase.
   - 3.1 In scope
   - 3.2 Out of scope
4. **Deliverables**: a table: deliverable, description, format, due date, acceptance criteria.
5. **Schedule and milestones**: period of performance, milestone dates.
6. **Roles and responsibilities**: supplier, client, third parties (a RACI table if needed).
7. **Client responsibilities and dependencies**: access, data, environments, people, decisions, with dates.
8. **Assumptions**: each one, and what happens if it is false (change request, new date, new price).
9. **Constraints**: location, working hours, tools, regulatory rules.
10. **Acceptance process**: how each deliverable is reviewed, how long the client has, what happens on silence.
11. **Project management and governance**: meetings, reports, escalation path.
12. **Change control**: how scope, time or price changes.
13. **Pricing and payment terms**: fixed price or time and materials, payment milestones, expenses, invoicing.
14. **Risks** (optional): known risks at signing.
15. **Sign-off**: names, roles, signatures, dates.
- **Appendix A: Detailed requirements or rate card.**

### Discovery or assessment report

Sources: TOGAF baseline and target approach; common consulting assessment report structure (executive summary, current state, findings, recommendations, roadmap).

1. **Executive summary**: the main findings, the recommendation, and what it needs from the client.
2. **Objectives and scope**: what was assessed, what was not, and the questions it answers.
3. **Approach**: who you talked to, what you reviewed, the dates, the limits.
4. **Current state**: processes, systems, data, team, with numbers.
5. **Findings**: one per heading, ranked by impact, each with its evidence.
6. **Options** (optional): the main ways forward, with cost, benefit and risk.
7. **Recommendations**: what to do, in order, with effort and owner.
8. **Roadmap**: phases and the first 90 days.
9. **Risks, assumptions and dependencies**: what the recommendations depend on.
10. **Next steps**: decisions needed, by whom, by when.
- **Appendix A: Interviews and documents reviewed.**
- **Appendix B: Detailed data and inventories.**

### Gap analysis

Sources: TOGAF gap analysis; BABOK current state and future state analysis.

1. **Summary**: the main gaps and what closing them takes.
2. **Scope and method**: what was compared, against which standard or target.
3. **Current state**: what exists today.
4. **Target state**: what is required, and the source of the requirement.
5. **Gap table**: area, current, target, gap, impact, priority.
6. **Actions to close the gaps**: action, owner, effort, date.
7. **Risks, assumptions and dependencies.**
8. **Next steps.**
- **Appendix A: Detailed requirement-by-requirement comparison.**

### Business case or decision memo

Sources: BABOK business case (need, desired outcomes, alternatives, recommended solution); PRINCE2 business case.

1. **Decision needed**: what, from whom, by when. (A decision memo states this first. That is its standard.)
2. **Background and need**: the problem, with its number.
3. **Desired outcomes**: measurable.
4. **Options**: two to four, including "do nothing", each with cost, benefit, risk and timeline.
5. **Recommendation and reason.**
6. **Costs and benefits**: one-off and running cost, benefit, payback.
7. **Risks, assumptions and dependencies.**
8. **Next steps.**
- **Appendix A: Cost model.**

---

## Requirements

### BRD or URD (business or user requirements)

Sources: ISO/IEC/IEEE 29148:2018 business and stakeholder requirements specifications (BRS, StRS); BABOK.

1. **Introduction**
   - 1.1 Purpose
   - 1.2 Scope: in scope and out of scope
   - 1.3 Definitions (or point to the glossary)
2. **Business context**
   - 2.1 Business objectives: measurable
   - 2.2 Stakeholders and users: roles, needs, how many
3. **Current process**: how the work is done today, with a process diagram.
4. **Future process**: how the work is done after the change.
5. **Business requirements**: each with an ID, the requirement, the reason, priority, and a pass or fail check.
6. **User requirements** (URD): each with an ID, written as what the user must be able to do.
7. **Business rules**: each rule with values and one worked example.
8. **Non-functional requirements**: performance, availability, security, compliance, with measures.
9. **Data and reporting requirements** (optional).
10. **Assumptions, constraints and dependencies.**
11. **Risks and open issues**: each with an owner and date.
12. **Approval**: names, roles, dates.
- **Glossary.**
- **Appendix A: Process diagrams.**
- **Appendix B: Sample reports or screens.**

### FRD or SRS (functional or software requirements)

Sources: ISO/IEC/IEEE 29148:2018 software requirements specification outline.

1. **Introduction**
   - 1.1 Purpose
   - 1.2 Scope
   - 1.3 Product overview: perspective, main functions, user types, limits
   - 1.4 Definitions
2. **References.**
3. **Functional requirements**: grouped by feature; each with an ID, description, inputs, processing, outputs, errors, and the business requirement it traces to.
4. **External interface requirements**: user interface, system interfaces, APIs.
5. **Data requirements**: logical data model, retention.
6. **Non-functional requirements**: performance, usability, reliability, security, maintainability, each measurable.
7. **Design constraints**: standards, platforms, regulations.
8. **Verification**: how each requirement is tested or checked.
9. **Assumptions and dependencies.**
10. **Open issues.**
- **Glossary.**
- **Appendix A: Traceability matrix** (business requirement to functional requirement to test).

### PRD (product requirements document)

Sources: common product PRD templates (Atlassian, product management practice).

1. **Overview and background**: what and why now.
2. **Problem**: who has it, with evidence.
3. **Goals and success metrics**: each with a target.
4. **Non-goals**: what this release does not do.
5. **Users and use cases**: personas and user stories.
6. **Requirements**: functional (with priority) and non-functional.
7. **Design and user experience**: links to designs, key flows.
8. **Release plan and milestones.**
9. **Risks, assumptions and dependencies.**
10. **Open questions**: each with an owner.
11. **Approvals.**
- **Appendix A: Research and data.**

---

## Design

### System design or solution architecture (HLD)

Use this for the main architecture document of an enterprise delivery: a high-level design (HLD) or solution architecture document (SAD). For a short design for one change, use the lightweight design doc below.

Sources: arc42 (12 sections); ISO/IEC/IEEE 42010 (stakeholders, concerns, views, rationale); IEEE 1016-2009 (design description); TOGAF Architecture Definition Document; the C4 model (context, container, component diagrams); "Design Docs at Google" (goals and non-goals, alternatives considered, cross-cutting concerns).

- **Document control**: version, status, authors, reviewers, approvers, change history.

1. **Executive summary**: what the system does, for whom, the main design choice, and its main numbers (cost, latency, availability).
2. **Introduction and goals**
   - 2.1 Purpose and scope: what the document covers, what it does not
   - 2.2 Business context and drivers: why the system is needed
   - 2.3 Goals and non-goals
   - 2.4 Stakeholders and their concerns: who reads this and what each needs from it
   - 2.5 Quality goals: the top 3 to 5 qualities, each with a measure (for example "p95 response under 2 s")
3. **Requirements summary**
   - 3.1 Key functional requirements: the main capabilities, with IDs from the BRD or FRD
   - 3.2 Non-functional requirements: performance, availability, scalability, security, compliance, with targets
4. **Constraints, assumptions and dependencies**
   - 4.1 Constraints: technical, organizational and regulatory (for example data residency, approved cloud, bank policies)
   - 4.2 Assumptions: each with an owner and what changes if it is false
   - 4.3 Dependencies: systems, teams and vendors, each with what we need and by when
5. **Context and scope**
   - 5.1 System context diagram (C4 level 1): users and external systems
   - 5.2 External interfaces: a table: system, direction, data, protocol, owner
6. **Solution strategy**: the main approach decisions (technology, patterns, build or buy) and the reason for each.
7. **Architecture overview**
   - 7.1 Container view (C4 level 2): applications, services, data stores, and how they talk
   - 7.2 Component view (C4 level 3): only for the containers that need it
   - 7.3 Key flows: sequence of the main scenarios, including one failure case
8. **Data architecture**: main entities, data stores, data flows, data classification, retention, residency.
9. **Integration and APIs**: interfaces, protocols, contracts, error handling, versioning.
10. **Infrastructure and deployment**
    - 10.1 Deployment view: environments, regions, network zones
    - 10.2 CI/CD and release approach
11. **Cross-cutting concerns**
    - 11.1 Security: identity and access, encryption in transit and at rest, secrets, threat model summary
    - 11.2 Privacy and compliance: personal data, regulatory rules and how the design meets them
    - 11.3 Observability: logs, metrics, traces, alerts
    - 11.4 Reliability and disaster recovery: availability target, backup, RPO and RTO (recovery point and time objectives)
    - 11.5 Performance and scalability: expected load, capacity, scaling approach
    - 11.6 Cost (optional): one-off and running cost, and what drives it
12. **Alternatives considered and decisions**: the main other options and why not; a list of architecture decisions (ADRs) with links.
13. **Risks and technical debt**: a table: ID, risk, likelihood, impact, mitigation, owner.
14. **Implementation and migration** (optional): phases, transition states, cutover approach.
15. **Open questions and decisions needed**: each with an owner and a due date.
16. **Glossary.**
17. **References**: BRD, FRD, standards, related designs, with versions.
- **Appendix A: Detailed diagrams and models** (optional; component diagrams, ER diagram, detailed sequences).
- **Appendix B: Requirements traceability** (optional) (requirement ID to design element).
- **Appendix C: Capacity and cost calculations.** (optional)
- **Appendix D: Architecture decision records** (optional) (full text).

### Design doc (lightweight)

Sources: "Design Docs at Google" (Malte Ubl, 2020); Google's "mini design doc" for small changes.

1. **Context and scope**: the system today, the problem, with its number.
2. **Goals and non-goals.**
3. **The design**: overview first, then detail: system diagram, APIs, data storage, key flows.
4. **Alternatives considered**: each option and why not.
5. **Cross-cutting concerns**: security, privacy, observability.
6. **Risks and trade-offs.**
7. **Open questions and decisions needed**: each with an owner and a date.
- **Appendix** (optional): detailed calculations or diagrams.

### Low-level design (LLD)

Sources: IEEE 1016-2009 design views (composition, interface, structure, interaction, state, algorithm); common LLD templates.

1. **Introduction**: the component, its scope, the HLD it refines (link and version).
2. **Component overview**: responsibilities, and what it does not do.
3. **Module structure**: modules or classes, and their relations (diagram).
4. **Interfaces**: each API or method: inputs, outputs, errors, examples.
5. **Data design**: tables or schemas, fields, types, keys, indexes.
6. **Processing logic**: the main algorithms and sequences, with edge cases.
7. **State handling** (optional): states and transitions.
8. **Error handling and logging.**
9. **Security controls**: authentication, authorization, input validation.
10. **Configuration**: parameters, defaults, environments.
11. **Performance considerations.**
12. **Unit test approach.**
13. **Assumptions, dependencies and open issues.**
- **Appendix A: Detailed schemas and payload samples.**

### ADR (architecture decision record)

Sources: Michael Nygard's ADR format; MADR (Markdown Architectural Decision Records).

- **Title**: the decision as a short phrase.
- **Status, date, decision-makers**: proposed, accepted, superseded (by which ADR).
1. **Context and problem**: the forces and the question.
2. **Decision drivers**: the criteria that matter.
3. **Considered options.**
4. **Decision outcome**: the chosen option and why.
   - 4.1 Consequences: good and bad
   - 4.2 Confirmation: how we check that it is followed
5. **Pros and cons of the options.**
6. **More information**: links, when to revisit.

### Data model specification

Sources: common data dictionary and ER model practice; DAMA data management practice (not fetched in this research).

1. **Purpose and scope**: which system and which data.
2. **Conceptual model**: main entities and relations (diagram).
3. **Logical model**: entities, attributes, keys, relations.
4. **Physical model** (optional): tables, types, indexes, partitions.
5. **Data dictionary**: a table: field, type, meaning, allowed values, source, owner.
6. **Data classification and privacy**: sensitive fields, masking, access.
7. **Data lineage and flows**: sources, transformations, consumers.
8. **Retention and archival.**
9. **Data quality rules.**
10. **Assumptions and open issues.**
- **Appendix A: Sample data.**

### API specification

Sources: OpenAPI Specification structure (info, servers, paths, components, security); common API reference practice (not fetched in this research).

1. **Overview**: what the API does, who uses it.
2. **Base URLs and environments.**
3. **Authentication and authorization.**
4. **Conventions**: versioning, pagination, dates, idempotency, rate limits.
5. **Endpoints**: one sub-heading for each: method and path, purpose, parameters, request body, responses, errors, example.
6. **Data models (schemas).**
7. **Errors**: codes, meanings, what the client does.
8. **Change log and deprecation policy.**
- **Appendix A: Full OpenAPI file** (link).

### Security design and threat model

Sources: Microsoft STRIDE threat modeling; OWASP practice (not fetched in this research).

1. **Scope and assets**: the system, the data and what must be protected.
2. **Data classification.**
3. **Architecture and trust boundaries**: data flow diagram with boundaries.
4. **Threat model**: a table: threat (STRIDE category), component, likelihood, impact, control, status.
5. **Security controls**
   - 5.1 Identity and access management
   - 5.2 Encryption in transit and at rest, key management
   - 5.3 Secrets management
   - 5.4 Network security
   - 5.5 Logging, monitoring and audit
6. **Compliance mapping**: each regulation or policy rule, and the control that meets it.
7. **Residual risks and exceptions**: each with an owner and the person who accepted it.
8. **Open issues.**
- **Appendix A: Detailed control checklist.**

---

## Build and test

### Test plan

Sources: ISO/IEC/IEEE 29119-3:2021 test plan (replaces IEEE 829).

1. **Context of testing**: project, test items, scope (in and out).
2. **Assumptions and constraints.**
3. **Stakeholders.**
4. **Testing communication**: reports, meetings, who gets what.
5. **Risk register**: product and project risks that drive the testing.
6. **Test strategy**
   - 6.1 Test levels and types (unit, integration, system, performance, security)
   - 6.2 Test design techniques
   - 6.3 Test data
   - 6.4 Test environment
   - 6.5 Entry, exit and completion criteria
   - 6.6 Retesting and regression
   - 6.7 Suspension and resumption criteria
   - 6.8 Metrics
   - 6.9 Test deliverables
7. **Testing activities and estimates.**
8. **Staffing**: roles, responsibilities, training.
9. **Schedule.**
- **Appendix A: Requirements to test coverage.**

### UAT plan

Sources: US HUD test plan (UAT section); British Columbia government UAT plan guide; Florida PALM UAT plan template.

1. **Objectives and scope**: business processes to test, and what is not tested.
2. **Roles and responsibilities**: business testers, test lead, support, sign-off authority.
3. **Entry criteria**: what must be true before UAT starts.
4. **Test approach**: rounds (usually at least two), scenarios, scripts.
5. **Test environment and data.**
6. **Schedule and logistics.**
7. **Defect management**: how to log, severity levels, fix and retest.
8. **Pass, fail and exit criteria.**
9. **Risks, assumptions and dependencies.**
10. **Sign-off**: who signs, on what evidence.
- **Appendix A: Test scenarios and scripts.**
- **Appendix B: Test data.**
- **Appendix C: Defect report form.**

### Deployment, release or cutover plan

Sources: common release and cutover plan practice in IT services (not fetched in this research).

1. **Summary**: what is released, when, the downtime, the go or no-go time.
2. **Scope of the release**: components, versions, changes.
3. **Prerequisites and dependencies**: approvals, data, vendor actions.
4. **Roles and contacts.**
5. **Cutover timeline**: a table: step, time, owner, duration, check.
6. **Go or no-go criteria.**
7. **Verification after deployment**: smoke tests, business checks.
8. **Rollback plan**: trigger, steps, time needed.
9. **Communication plan.**
10. **Risks and mitigations.**
11. **Hypercare**: support after go-live, how long, who.

### Runbook

Sources: GitLab runbook service template; Skelton and Thatcher runbook template (Team Guide to Software Operability).

1. **Service overview**: what it does, business owner, technical owner, SLAs.
2. **Architecture and dependencies**: upstream and downstream systems.
3. **Contacts and escalation.**
4. **Monitoring and alerts**: each alert, what it means, what to do.
5. **Routine operations**: start, stop, deploy, rollback, routine checks.
6. **Troubleshooting**: symptom, check, fix.
7. **Backup and restore.**
8. **Failover and disaster recovery.**
9. **Access and security**: how to get access (never secrets in the document).
10. **References and change history.**

---

## Governance

### Project charter or initiation document

Sources: PMI project charter contents (Process Groups Practice Guide, 2023); PRINCE2 project initiation documentation.

1. **Project purpose and business case**: why the project exists.
2. **Objectives and success criteria**: measurable.
3. **Scope**: high-level description, boundaries, key deliverables, exclusions.
4. **High-level requirements.**
5. **Summary milestone schedule.**
6. **Budget**: approved financial resources.
7. **Stakeholders.**
8. **Governance and organization**: sponsor, project manager and their authority, steering committee, decision rights.
9. **Assumptions and constraints.**
10. **Overall project risks.**
11. **Approval requirements and exit criteria**: what counts as success, who signs it off.
12. **Sign-off.**

### Status report

Sources: PRINCE2 highlight report; common RAG (red, amber, green) project status reports.

This type leads with the point (TYPES.md).

1. **Overall status**: green, amber or red, the date at stake, and the reason.
2. **Decisions and help needed**: who, what, by when.
3. **Progress this period**: completed, and planned but not done.
4. **Next period**: planned work.
5. **Schedule and budget**: actual against plan.
6. **Risks and issues**: the top items, each with an owner.
7. **Change requests** (optional).

### Steering committee update

Sources: PRINCE2 highlight and exception reports; common steering committee pack practice.

1. **Decisions needed from this committee**: each with options and a recommendation.
2. **Overall status**: RAG for scope, schedule, budget, quality.
3. **Key achievements since the last meeting.**
4. **Milestones**: plan, forecast, actual.
5. **Budget**: spent, forecast, variance.
6. **Top risks and issues**: escalated items only.
7. **Change requests for approval.**
8. **Next period focus.**
- **Appendix: Detailed RAID extract.**

### RAID log

Sources: common RAID (risks, assumptions, issues, dependencies) log templates.

One table, or one tab for each of the four parts. Columns:

| Column | What goes there |
|---|---|
| ID | R-01, A-01, I-01, D-01 |
| Type | Risk, assumption, issue, dependency |
| Description | The event and its effect, in one sentence |
| Owner | One named person |
| Likelihood and impact | For risks: a score on the project's scale |
| Response or next action | What is done, by whom |
| Due or confirm-by date | When it must be resolved or confirmed |
| Status | Open, closed, and the date last reviewed |
| Linked item | Related risk, issue or change request |

### Change request

Sources: PRINCE2 issue report (request for change).

1. **Change ID, date raised, raised by.**
2. **Description**: what changes and why.
3. **Impact analysis**: time, cost, scope, quality, risk, benefits.
4. **Options** (optional).
5. **Recommendation.**
6. **Priority and severity.**
7. **Decision**: approve, reject or defer; decided by; date.
8. **Implementation and closure**: who, when, date closed.

---

## Closure

### Handover to operations

Sources: service handover and handover-to-operations templates (Techies Help, cloud-migrations.au, Documentation Services Lab); ITIL service transition practice.

1. **Handover summary**: what is handed over, go-live date, hypercare period.
2. **Service overview and architecture summary**: link to the as-built design.
3. **Deliverables and documentation**: each item, where it is, accepted or not.
4. **Support model and contacts**: who does what at each support level.
5. **Runbook index.**
6. **Monitoring and alerts.**
7. **Access and accounts**: the access model, never secrets.
8. **Backup, recovery and maintenance.**
9. **Training completed.**
10. **Known issues and open items**: each with impact, owner after handover, target date.
11. **Licences, suppliers and contracts**: dates and owners.
12. **Acceptance criteria and sign-off.**

### Project closure report

Sources: PRINCE2 end project report and lessons report.

1. **Summary**: what was delivered, against the plan.
2. **Review of objectives**: time, cost, quality, scope, benefits, risk: planned against actual.
3. **Review of the business case**: benefits achieved and still expected.
4. **Products delivered**: acceptance status, off-specifications.
5. **Open items and follow-on actions**: each with an owner.
6. **Lessons learned**: what went well, what did not, recommendations.
7. **Team performance** (optional).
8. **Formal closure and sign-off.**

### Post-mortem (incident review)

Sources: Google SRE book example postmortem.

- **Title, incident ID, date, authors, status.**
1. **Summary.**
2. **Impact**: users, duration, money, data.
3. **Root causes.**
4. **Trigger.**
5. **Detection.**
6. **Resolution.**
7. **Action items**: a table: item, type (mitigate, prevent, process), owner, due date, ticket.
8. **Lessons learned**: what went well, what went wrong, where we got lucky.
9. **Timeline.**
- **Supporting information.**

### Case study

Sources: common challenge, solution, results case study structure.

1. **Client and context**: one line on who and the situation.
2. **Challenge**: the problem, with its number.
3. **Solution**: what we did.
4. **Results**: a table of before and after numbers.
5. **Limits**: what the results do and do not show.
6. **What it means for a reader with the same problem.**

---

## Any phase

### Guide, how-to or explainer

Sources: Diátaxis (tutorial, how-to guide, reference, explanation). Decide which of the four the document is, and do not mix them.

1. **What this covers and who it is for.**
2. **Before you start**: access, tools, knowledge.
3. **Steps**: numbered, one action each, with the expected result.
4. **Check that it worked.**
5. **Troubleshooting.**
6. **Related documents.**

---

## Sources

| Source | Used for | Checked in this research |
|---|---|---|
| arc42 template, docs.arc42.org | System design: 12 sections incl. constraints, quality, risks and technical debt, glossary | Yes |
| ISO/IEC/IEEE 42010, iso-architecture.org/42010 | System design: stakeholders, concerns, views, rationale, known issues | Yes |
| IEEE 1016-2009 software design description | System design, LLD: identification, stakeholders, viewpoints, rationale, glossary, change history | Yes (summary) |
| TOGAF Architecture Definition Document, pubs.opengroup.org | System design, assessment, gap analysis: scope, constraints, baseline and target, gap and impact | Yes |
| C4 model, c4model.com | System design: context, container, component diagrams | Yes |
| "Design Docs at Google", Malte Ubl, industrialempathy.com | System design, lightweight design doc | Yes |
| MADR, adr.github.io/madr; Michael Nygard's ADR | ADR | Yes |
| ISO/IEC/IEEE 29148:2018 | BRD, URD, FRD, SRS | Yes |
| ISO/IEC/IEEE 29119-3:2021 | Test plan | Yes (table of contents) |
| PMI Process Groups Practice Guide 2023, pmi.org | Project charter | Yes |
| PRINCE2 2017 product descriptions (highlight report, end project report, lessons report, issue report) | Status report, steering update, closure report, change request | Yes |
| US GSA SOW/PWS template; CGI sample SOW; Colorado State University SOW guidance | SOW | Yes |
| Shipley Proposal Writer Playbook; Spendflo and Pelican Bid RFP response templates | Proposal or RFP response | Yes |
| Google SRE book, example postmortem, sre.google | Post-mortem | Yes |
| GitLab runbook template; Skelton and Thatcher runbook template | Runbook | Yes |
| US HUD test plan; British Columbia UAT guide; Florida PALM UAT template | UAT plan | Yes |
| Techies Help, cloud-migrations.au, Documentation Services Lab handover templates | Handover | Yes |
| SmartSuite and GroupMap RAID log templates | RAID log | Yes |
| BABOK v3, PMBOK basis of estimates, OpenAPI, STRIDE and OWASP, DAMA, Diátaxis | Business case, estimate, API spec, security design, data model, guide | No: from general knowledge; check before you rely on a detail |
