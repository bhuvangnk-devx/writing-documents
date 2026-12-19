# Heading templates: Design

Read only the template for your type. Headings marked (core) go in every outline of that type. Add any other heading only when a reader needs it. How to use a template, the parts most documents share, and the sources: `../TEMPLATES.md`.

## System design or solution architecture (HLD)

Use this for the main architecture document of an enterprise delivery: a high-level design (HLD) or solution architecture document (SAD). For a short design for one change, use the lightweight design doc below.

Sources: arc42 (12 sections); ISO/IEC/IEEE 42010 (stakeholders, concerns, views, rationale); IEEE 1016-2009 (design description); TOGAF Architecture Definition Document; the C4 model (context, container, component diagrams); "Design Docs at Google" (goals and non-goals, alternatives considered, cross-cutting concerns).

- **Document control**: version, status, authors, reviewers, approvers, change history.

1. **Executive summary** (core): what the system does, for whom, the main design choice, and its main numbers (cost, latency, availability).
2. **Introduction and goals** (core)
   - 2.1 Purpose and scope: what the document covers, what it does not
   - 2.2 Business context and drivers: why the system is needed
   - 2.3 Goals and non-goals
   - 2.4 Stakeholders and their concerns: who reads this and what each needs from it
   - 2.5 Quality goals and non-functional requirements: the top 3 to 5 qualities first, each with a measure (for example "p95 response under 2 s"), then the other targets (performance, availability, scalability, security, compliance). This is the one place for these numbers; other sections point here.
3. **Functional requirements summary**: the main capabilities, with IDs from the BRD or FRD.
4. **Constraints, assumptions and dependencies** (core)
   - 4.1 Constraints: technical, organizational and regulatory (for example data residency, approved cloud, bank policies)
   - 4.2 Assumptions: each with an owner and what changes if it is false
   - 4.3 Dependencies: systems, teams and vendors, each with what we need and by when
5. **Context and scope**
   - 5.1 System context diagram (C4 level 1): users and external systems
   - 5.2 External interfaces: a table: system, direction, data, protocol, owner
6. **Solution strategy**: the main approach decisions (technology, patterns, build or buy) and the reason for each.
7. **Architecture overview** (core)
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
    - 11.4 Reliability and disaster recovery: backup and disaster recovery approach, and how it meets the availability, RPO and RTO (recovery point and time objectives) targets in 2.5
    - 11.5 Performance and scalability: expected load, capacity, scaling approach
    - 11.6 Cost: one-off and running cost, and what drives it
12. **Alternatives considered and decisions**: the main other options and why not; a list of architecture decisions (ADRs) with links.
13. **Risks and technical debt** (core): a table: ID, risk, likelihood, impact, mitigation, owner.
14. **Implementation and migration**: phases, transition states, cutover approach.
15. **Open questions and decisions needed** (core): each with an owner and a due date.
16. **Glossary.**
17. **References**: BRD, FRD, standards, related designs, with versions.
- **Appendix A: Detailed diagrams and models** (component diagrams, ER diagram, detailed sequences).
- **Appendix B: Requirements traceability** (requirement ID to design element).
- **Appendix C: Capacity and cost calculations.**
- **Appendix D: Architecture decision records** (full text).
## Design doc (lightweight)

Sources: "Design Docs at Google" (Malte Ubl, 2020); Google's "mini design doc" for small changes.

Note: explain first. Context and scope come first, with the problem and its number; the decisions needed come last. Goals are measurable. Each alternative says why it lost, with its number.

1. **Context and scope** (core): the system today, the problem, with its number.
2. **Goals and non-goals** (core)
3. **The design** (core): overview first, then detail: system diagram, APIs, data storage, key flows.
4. **Alternatives considered** (core): each option and why not.
5. **Cross-cutting concerns**: security, privacy, observability.
6. **Risks and trade-offs.**
7. **Open questions and decisions needed** (core): each with an owner and a date.
- **Appendix**: detailed calculations or diagrams.
## Low-level design (LLD)

Sources: IEEE 1016-2009 design views (composition, interface, structure, interaction, state, algorithm); common LLD templates.

1. **Introduction** (core): the component, its scope, the HLD it refines (link and version).
2. **Component overview**: responsibilities, and what it does not do.
3. **Module structure**: modules or classes, and their relations (diagram).
4. **Interfaces** (core): each API or method: inputs, outputs, errors, examples.
5. **Data design** (core): tables or schemas, fields, types, keys, indexes.
6. **Processing logic** (core): the main algorithms and sequences, with edge cases.
7. **State handling**: states and transitions.
8. **Error handling and logging** (core)
9. **Security controls**: authentication, authorization, input validation.
10. **Configuration**: parameters, defaults, environments.
11. **Performance considerations.**
12. **Unit test approach.**
13. **Assumptions, dependencies and open issues.**
- **Appendix A: Detailed schemas and payload samples.**
## ADR (architecture decision record)

Sources: Michael Nygard's ADR format; MADR (Markdown Architectural Decision Records).

Note: one decision for each record, at most one page.

- **Title**: the decision as a short phrase.
- **Status, date, decision-makers**: proposed, accepted, superseded (by which ADR).
1. **Context and problem** (core): the forces and the question.
2. **Decision drivers**: the criteria that matter.
3. **Considered options** (core)
4. **Decision outcome** (core): the chosen option and why.
   - 4.1 Consequences: good and bad
   - 4.2 Confirmation: how we check that it is followed
5. **Pros and cons of the options.**
6. **More information**: links, when to revisit.
## Data model specification

Sources: DAMA-DMBOK (conceptual, logical and physical data models); logical and physical data dictionary practice.

1. **Purpose and scope** (core): which system and which data.
2. **Conceptual model**: main entities and relations (diagram).
3. **Logical model** (core): entities, attributes, keys, relations.
4. **Physical model**: tables, types, indexes, partitions.
5. **Data dictionary** (core): a table: field, type, meaning, allowed values, source, owner.
6. **Data classification and privacy** (core): sensitive fields, masking, access.
7. **Data lineage and flows**: sources, transformations, consumers.
8. **Retention and archival.**
9. **Data quality rules.**
10. **Assumptions and open issues.**
- **Appendix A: Sample data.**
## API specification

Sources: OpenAPI Specification 3.1 (info, servers, paths, components, security, tags); common API reference practice.

1. **Overview** (core): what the API does, who uses it.
2. **Base URLs and environments.**
3. **Authentication and authorization** (core)
4. **Conventions**: versioning, pagination, dates, idempotency, rate limits.
5. **Endpoints** (core): one sub-heading for each: method and path, purpose, parameters, request body, responses, errors, example.
6. **Data models (schemas).**
7. **Errors** (core): codes, meanings, what the client does.
8. **Change log and deprecation policy.**
- **Appendix A: Full OpenAPI file** (link).
## Security design and threat model

Sources: OWASP Threat Modeling Cheat Sheet (system model with trust boundaries, STRIDE threats, responses, review and validation); Microsoft SDL threat modeling.

1. **Scope and assets** (core): the system, the data and what must be protected.
2. **Data classification.**
3. **Architecture and trust boundaries** (core): data flow diagram with boundaries.
4. **Threat model** (core): a table: threat (STRIDE category), component, likelihood, impact, control, status.
5. **Security controls** (core)
   - 5.1 Identity and access management
   - 5.2 Encryption in transit and at rest, key management
   - 5.3 Secrets management
   - 5.4 Network security
   - 5.5 Logging, monitoring and audit
6. **Compliance mapping**: each regulation or policy rule, and the control that meets it.
7. **Residual risks and exceptions** (core): each with an owner and the person who accepted it.
8. **Review and validation**: who reviewed the model, and how each mitigation is tested.
9. **Open issues.**
- **Appendix A: Detailed control checklist.**
