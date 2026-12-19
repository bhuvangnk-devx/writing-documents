# Heading templates: Design

Read only the template for your type. Cover the content of the (core) headings in their order. The heading names are examples: write plain headings that fit this document. Add another heading only when the source has distinct facts for it and a reader needs it; merge sections that would repeat each other. How to use a template, the parts most documents share, and the sources: `../TEMPLATES.md`.

## System design or solution architecture (HLD)

Use this for the main architecture document of an enterprise delivery: a high-level design (HLD) or solution architecture document (SAD). For a short design for one change, use the lightweight design doc below.

Sources: arc42 (12 sections); ISO/IEC/IEEE 42010 (stakeholders, concerns, views, rationale); IEEE 1016-2009 (design description); TOGAF Architecture Definition Document; the C4 model (context, container, component diagrams); "Design Docs at Google" (goals and non-goals, alternatives considered, cross-cutting concerns).

- **Document control**: include only fields the source gives (such as status and review date).

1. **Executive summary** (core): what the system does, for whom, the chosen option, the headline cost and timeline, any blocker or expiring dependency that puts those dates or targets at risk, and the decision needed. Keep the full quality-targets table in 2.2.
2. **Introduction and goals** (core)
   - 2.1 Scope and business drivers: what phase 1 covers, what is out of scope, the current problem and business targets with numbers
   - 2.2 Quality goals and non-functional targets: one table for availability, latency, throughput, RPO, RTO, retention and audit. State these numbers once here; other sections point here and never repeat them.
3. **Functional requirements summary**: the main capabilities (include BRD or FRD IDs only when the source gives them).
4. **Constraints, assumptions and dependencies** (core)
   - 4.1 Constraints: technical, organizational and regulatory rules (data residency, approved cloud, stack, cost cap)
   - 4.2 Assumptions: list what the source states; add owner or impact columns only when the source gives them
   - 4.3 Dependencies: external systems, teams and vendors, with what we need, owner and date
5. **Context and external interfaces**: include only when external interfaces are not already covered in 4.3 and 7.1, and use only columns present in the source.
6. **Solution strategy and alternatives** (core): the chosen option and stack choices with reasons, and the rejected options with why each lost (use section 12 only when separate ADRs exist).
7. **Architecture overview** (core)
   - 7.1 Container view (C4 level 2): channels, orchestrator, services, events and data stores
   - 7.2 Component view (C4 level 3): only for containers that need it
   - 7.3 Key flows: happy path and main failure case
8. **Data architecture**: data classification, retention and residency rules not already stated in 7.1.
9. **Integration and APIs**: gateway, contract, idempotency or retry rules not already stated in 4.1 and 7.3.
10. **Infrastructure and deployment**: production and DR regions, environments and release reuse (omit CI/CD if unstated).
11. **Cross-cutting concerns**: include only the sub-sections the source and readers need
    - 11.1 Security: identity, encryption, access controls, threat model status and open security items
    - 11.2 Privacy and compliance: personal data and regulatory rules (point to 4.1 and 11.1 instead of repeating them)
    - 11.3 Observability: logs, metrics, traces, alerts
    - 11.4 Reliability and disaster recovery: replication and failover approach, and any open dependency against the targets in 2.2 (do not restate the target numbers)
    - 11.5 Performance and scalability: peak pattern, bottlenecks and load testing
    - 11.6 Cost: production cost breakdown, exclusions and non-production cost
12. **Architecture decision records**: links or summaries when separate ADRs exist (otherwise cover alternatives in section 6).
13. **Risks and technical debt** (core): active risks, mitigations and owners; include likelihood and impact columns only when scored in the source.
14. **Implementation and timeline**: key milestones, build phases, testing and pilot dates.
15. **Open questions and decisions needed** (core): who decides what, by when (note missing dates once).
16. **Glossary**: include only when defining 10 or more domain terms here instead of inline.
17. **References**: linked specs or standards, only when the source names versions.
- **Appendix A: Detailed diagrams and models** (component diagrams, ER diagram, detailed sequences).
- **Appendix B: Requirements traceability** (requirement ID to design element).
- **Appendix C: Capacity and cost calculations.**
- **Appendix D: Architecture decision records** (full text).
## Design doc (lightweight)

Sources: "Design Docs at Google" (Malte Ubl, 2020); Google's "mini design doc" for small changes.

Note: explain first, with no Document control table unless asked. Context and scope come first, with the problem and its number; the decisions needed come last. Goals are measurable. Each alternative says why it lost, with its number.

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
