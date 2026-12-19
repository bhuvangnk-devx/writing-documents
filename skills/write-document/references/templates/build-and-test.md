# Heading templates: Build and test

Read only the template for your type. Cover the content of the (core) headings in their order. The heading names are examples: write plain headings that fit this document. Add another heading only when the source has distinct facts for it and a reader needs it; merge sections that would repeat each other. How to use a template, the parts most documents share, and the sources: `../TEMPLATES.md`.

## Test plan

Sources: ISO/IEC/IEEE 29119-3:2021 test plan (replaces IEEE 829).

1. **Context of testing** (core): project, test items, scope (in and out).
2. **Assumptions and constraints** (core)
3. **Stakeholders.**
4. **Testing communication**: reports, meetings, who gets what.
5. **Risk register** (core): product and project risks that drive the testing.
6. **Test strategy** (core)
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
9. **Schedule** (core)
- **Appendix A: Requirements to test coverage.**
## UAT plan

Sources: US HUD test plan (UAT section); British Columbia government UAT plan guide; Florida PALM UAT plan template.

1. **Objectives and scope** (core): business processes to test, and what is not tested.
2. **Roles and responsibilities** (core): business testers, test lead, support, sign-off authority.
3. **Entry criteria** (core): what must be true before UAT starts.
4. **Test approach** (core): rounds (usually at least two), scenarios, scripts.
5. **Test environment and data.**
6. **Schedule and logistics.**
7. **Defect management**: how to log, severity levels, fix and retest.
8. **Pass, fail and exit criteria** (core)
9. **Risks, assumptions and dependencies.**
10. **Sign-off** (core): who signs, on what evidence.
- **Appendix A: Test scenarios and scripts.**
- **Appendix B: Test data.**
- **Appendix C: Defect report form.**
## Deployment, release or cutover plan

Sources: cutover plan templates (Techies Help; DeliveryDesk): readiness and go or no-go criteria, timeline, rollback with a point of no return, communications, hypercare with exit criteria.

1. **Summary** (core): what is released, when, the downtime, the go or no-go time.
2. **Scope of the release**: components, versions, changes.
3. **Prerequisites and dependencies** (core): approvals, data, vendor actions.
4. **Roles and contacts.**
5. **Cutover timeline** (core): a table: step, time, owner, duration, check. Mark the point of no return.
6. **Go or no-go criteria** (core)
7. **Verification after deployment**: smoke tests, business checks.
8. **Rollback plan** (core): trigger, steps, time needed.
9. **Communication plan.**
10. **Risks and mitigations.**
11. **Hypercare**: support after go-live, how long, who, and the exit criteria.
## Runbook

Sources: GitLab runbook service template; Skelton and Thatcher runbook template (Team Guide to Software Operability).

1. **Service overview** (core): what it does, business owner, technical owner, SLAs.
2. **Architecture and dependencies**: upstream and downstream systems.
3. **Contacts and escalation** (core)
4. **Monitoring and alerts** (core): each alert, what it means, what to do.
5. **Routine operations** (core): start, stop, deploy, rollback, routine checks.
6. **Troubleshooting** (core): symptom, check, fix.
7. **Backup and restore.**
8. **Failover and disaster recovery.**
9. **Access and security**: how to get access (never secrets in the document).
10. **References and change history.**
