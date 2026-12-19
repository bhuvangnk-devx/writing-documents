# Heading templates: Requirements

Read only the template for your type. Cover the content of the (core) headings in their order. The heading names are examples: write plain headings that fit this document. Add another heading only when the source has distinct facts for it and a reader needs it; merge sections that would repeat each other. How to use a template, the parts most documents share, and the sources: `../TEMPLATES.md`.

## BRD or URD (business or user requirements)

Sources: ISO/IEC/IEEE 29148:2018 business and stakeholder requirements specifications (BRS, StRS); BABOK.

Note: two readers. Business approvers know the domain, not the system. Engineers know the system, not the domain. Write each requirement in business words, then add the exact value, the reason in one line and one example with real values.

1. **Introduction** (core)
   - 1.1 Purpose
   - 1.2 Scope: in scope and out of scope
   - 1.3 Definitions (or point to the glossary)
2. **Business context** (core)
   - 2.1 Business objectives: measurable
   - 2.2 Stakeholders and users: roles, needs, how many
3. **Current process**: how the work is done today, with a process diagram.
4. **Future process**: how the work is done after the change.
5. **Business requirements** (core): each with an ID, the requirement, the reason, priority, and a pass or fail check.
6. **User requirements** (URD): each with an ID, written as what the user must be able to do.
7. **Business rules**: each rule with values and one worked example.
8. **Non-functional requirements** (core): performance, availability, security, compliance, with measures.
9. **Data and reporting requirements**.
10. **Assumptions, constraints and dependencies** (core)
11. **Risks and open issues** (core): each with an owner and date.
12. **Approval**: names, roles, dates.
- **Glossary.**
- **Appendix A: Process diagrams.**
- **Appendix B: Sample reports or screens.**
## FRD or SRS (functional or software requirements)

Sources: ISO/IEC/IEEE 29148:2018 software requirements specification outline.

1. **Introduction** (core)
   - 1.1 Purpose
   - 1.2 Scope
   - 1.3 Product overview: perspective, main functions, user types, limits
   - 1.4 Definitions
2. **References.**
3. **Functional requirements** (core): grouped by feature; each with an ID, description, inputs, processing, outputs, errors, and the business requirement it traces to.
4. **External interface requirements** (core): user interface, system interfaces, APIs.
5. **Data requirements**: logical data model, retention.
6. **Non-functional requirements** (core): performance, usability, reliability, security, maintainability, each measurable.
7. **Design constraints**: standards, platforms, regulations.
8. **Verification**: how each requirement is tested or checked.
9. **Assumptions and dependencies** (core)
10. **Open issues** (core)
- **Glossary.**
- **Appendix A: Traceability matrix** (business requirement to functional requirement to test).
## PRD (product requirements document)

Sources: common product PRD templates (Atlassian, product management practice).

Note: each requirement has a check that a tester can mark pass or fail.

1. **Overview and background**: what and why now.
2. **Problem** (core): who has it, with evidence.
3. **Goals and success metrics** (core): each with a target.
4. **Non-goals** (core): what this release does not do.
5. **Users and use cases**: personas and user stories.
6. **Requirements** (core): functional (with priority) and non-functional.
7. **Design and user experience**: links to designs, key flows.
8. **Release plan and milestones.**
9. **Risks, assumptions and dependencies.**
10. **Open questions** (core): each with an owner.
11. **Approvals.**
- **Appendix A: Research and data.**
