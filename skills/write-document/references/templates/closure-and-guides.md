# Heading templates: Closure and any phase

Read only the template for your type. Cover the content of the (core) headings in their order. The heading names are examples: write plain headings that fit this document. Add another heading only when the source has distinct facts for it and a reader needs it; merge sections that would repeat each other. How to use a template, the parts most documents share, and the sources: `../TEMPLATES.md`.

## Closure

### Handover to operations

Sources: service handover and handover-to-operations templates (Techies Help, cloud-migrations.au, Documentation Services Lab); ITIL service transition practice.

1. **Handover summary** (core): what is handed over, go-live date, hypercare period.
2. **Service overview and architecture summary**: link to the as-built design.
3. **Deliverables and documentation** (core): each item, where it is, accepted or not.
4. **Support model and contacts** (core): who does what at each support level.
5. **Runbook index.**
6. **Monitoring and alerts.**
7. **Access and accounts**: the access model, never secrets.
8. **Backup, recovery and maintenance.**
9. **Training completed.**
10. **Known issues and open items** (core): each with impact, owner after handover, target date.
11. **Licences, suppliers and contracts**: dates and owners.
12. **Acceptance criteria and sign-off** (core)
### Project closure report

Sources: PRINCE2 end project report and lessons report.

1. **Summary** (core): what was delivered, against the plan.
2. **Review of objectives** (core): time, cost, quality, scope, benefits, risk: planned against actual.
3. **Review of the business case**: benefits achieved and still expected.
4. **Products delivered**: acceptance status, off-specifications.
5. **Open items and follow-on actions** (core): each with an owner.
6. **Lessons learned** (core): what went well, what did not, recommendations.
7. **Team performance**.
8. **Formal closure and sign-off** (core)
### Post-mortem (incident review)

Sources: Google SRE book example postmortem.

Note: blameless. Name systems and decisions, not people at fault.

- **Title, incident ID, date, authors, status.**
1. **Summary** (core)
2. **Impact** (core): users, duration, money, data.
3. **Root causes** (core)
4. **Trigger.**
5. **Detection.**
6. **Resolution.**
7. **Action items** (core): a table: item, type (mitigate, prevent, process), owner, due date, ticket.
8. **Lessons learned**: what went well, what went wrong, where we got lucky.
9. **Timeline** (core)
- **Supporting information.**
### Case study

Sources: common challenge, solution, results case study structure.

Note: the title may state the main result with its number. For a technical reader, add "How it works". The text has no request; the reader action goes in the cover message.

1. **Client and context** (core): one line on who and the situation.
2. **Challenge** (core): the problem, with its number.
3. **Solution** (core): what we did.
4. **Results** (core): a table of before and after numbers.
5. **Limits** (core): what the results do and do not show.
6. **What it means for a reader with the same problem.**

## Any phase

### Guide, how-to or explainer

Sources: Diátaxis, diataxis.fr (tutorial, how-to guide, reference, explanation). Decide which of the four the document is, and do not mix them.

Note: a how-to title says "How to <do the task>". Steps are actions only; link to the explanation. For a branch, write "If you want X, do Y".

1. **What this covers and who it is for** (core)
2. **Before you start** (core): access, tools, knowledge.
3. **Steps** (core): numbered, one action each, with the expected result.
4. **Check that it worked** (core)
5. **Troubleshooting.**
6. **Related documents.**
