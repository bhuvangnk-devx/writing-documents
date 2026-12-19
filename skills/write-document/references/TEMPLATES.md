# Heading templates for delivery documents

Use this file in SKILL.md step 2 as a flexible starting point for the outline, not a fixed rule. Each template lists the usual headings for one document type, with one line on what goes under each. They come from published standards and common industry templates (sources at the end).

## How to use a template

1. Find the type in the table below. Read only that phase file, and only the template for your type.
2. Cover the content of the headings marked **(core)**, in the template's order. Their names are examples, not required labels: use plain, natural headings. Merge or drop a heading when the source has no facts for it or two headings would repeat the same list.
3. Add a non-core heading only when the source has distinct facts for it that do not fit inside a core heading, and a named reader needs them. Do not list the headings you leave out.
4. A template from the user, the client or the company wins over these files. So does an RFP's own order.

| Phase | Types | File |
|---|---|---|
| Pre-sales | Proposal or RFP response, estimate, statement of work (SOW), discovery, assessment or findings report, gap analysis, business case or decision memo | `templates/pre-sales.md` |
| Requirements | BRD or URD, FRD or SRS, PRD | `templates/requirements.md` |
| Design | System design or solution architecture (HLD), design doc (lightweight), low-level design (LLD), ADR, data model specification, API specification, security design and threat model | `templates/design.md` |
| Build and test | Test plan, UAT plan, deployment, release or cutover plan, runbook | `templates/build-and-test.md` |
| Governance | Project charter or initiation document, status update or status report, steering committee update, RAID log, change request | `templates/governance.md` |
| Closure and any phase | Handover to operations, project closure report, post-mortem, case study, guide or how-to | `templates/closure-and-guides.md` |

A type that is not listed: use the standard structure for that type in the reader's company or field. If you do not know one, take the nearest type above, and use the ending for its kind (TYPES.md).

## Parts that most documents share

Add these only when the type and reader need them:

- **Document control** (at the top of a formal versioned spec such as an HLD or SOW, not a short design doc, proposal or update): title, version, status, review date, authors or approvers. Include only rows the source gives.
- **Glossary**: use only when the document defines 10 or more domain terms; otherwise define each term once inline where it first appears. Never define every term in both places.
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
