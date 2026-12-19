# Heading templates for delivery documents

Use this file in SKILL.md step 2 as the start of the outline. Each template lists the usual headings for one document type, with one line on what goes under each. They come from published standards and common templates (sources at the end). They guide; they do not bind.

## How to use a template

1. Find the type in the table below. Read only that phase file, and only the template for your type.
2. Put every heading marked **(core)** in the outline.
3. Add any other heading only when a reader in the reader map needs it. Do not list the headings you leave out.
4. A template from the user, the client or the company wins over these files. So does an RFP's own order.

| Phase | Types | File |
|---|---|---|
| Pre-sales | Proposal or RFP response, estimate, statement of work (SOW), discovery, assessment or findings report, gap analysis, business case or decision memo | `templates/pre-sales.md` |
| Requirements | BRD or URD, FRD or SRS, PRD | `templates/requirements.md` |
| Design | System design or solution architecture (HLD), design doc (lightweight), low-level design (LLD), ADR, data model specification, API specification, security design and threat model | `templates/design.md` |
| Build and test | Test plan, UAT plan, deployment, release or cutover plan, runbook | `templates/build-and-test.md` |
| Governance | Project charter or initiation document, status report, steering committee update, RAID log, change request | `templates/governance.md` |
| Closure and any phase | Handover to operations, project closure report, post-mortem, case study, guide or how-to | `templates/closure-and-guides.md` |

A type that is not listed: use the standard structure for that type in the reader's company or field. If you do not know one, take the nearest type above, and use the ending for its kind (TYPES.md).

## Parts that most documents share

Add these when a reader needs them:

- **Document control** (at the top, in a small table): title, version, status (draft, for review, approved), date, author, reviewers, approvers. Add a change history table for documents that have versions.
- **Glossary**: each term and abbreviation that a reader may not know, in one line each.
- **References**: linked documents, with version or date.
- **Appendices**: content that one reader needs and others skip: full tables, detailed diagrams, raw data, traceability. Name them Appendix A, B, C. Keep the main text readable without them.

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
| BABOK v3 technique 10.7, iiba.org | Business case | Yes |
| AACE recommended practice 34R-05, basis of estimate (table of contents) | Estimate | Yes |
| OpenAPI Specification 3.1.2, spec.openapis.org | API specification | Yes |
| OWASP Threat Modeling Cheat Sheet; Microsoft SDL threat modeling | Security design and threat model | Yes |
| DAMA-DMBOK guide; Dataedo, logical and physical data dictionary | Data model specification | Yes (summary) |
| Diátaxis, diataxis.fr | Guide or how-to | Yes |
| Techies Help cutover plan template; DeliveryDesk cutover plan | Deployment, release or cutover plan | Yes |
