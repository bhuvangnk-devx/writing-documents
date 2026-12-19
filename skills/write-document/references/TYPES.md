# Document types: standard structures and limits

Use this file as a menu. The parts listed for a type are the usual ones. Include a part only when a reader in the reader map needs it (SKILL.md steps 1 and 4). The length comes from the readers' questions and the depth the user chose (step 2). The table below sets the ceiling.

## Structure wins

Each type has a standard section order, used across the industry (see "Standard structures" below). Keep that order. Do not move the request or the decisions to the top of a type that puts them at the end. Readers of that type look for them there.

There are two placements:

| Placement | Types | The opening | Where the request goes |
|---|---|---|---|
| **Lead with the point** | Status update, client update email, any short email, cover message | The status or the request, in the first paragraph | In the first paragraph |
| **Follow the type's standard order** | All other types: proposal, decision memo, estimate, SOW, PRD, design doc, case study, report, post-mortem, URD/BRD, ADR, guide | The first section of the standard structure, written in concrete terms, with no filler | In the type's own section ("Next steps", "Open questions", "Approvals"), usually at the end. A decision memo states the decision needed first, because that is its standard. |

In both placements, the request is explicit: who, what, by when, one item per line. An AI summary keeps a clear "Next steps" or "Open questions" section at the end. It drops a hope that is hidden in a paragraph.

A user can ask for a different order, for example "put the ask on top". The user's order wins. A 2-3 line summary on top is optional for every type (READ-FAST.md).

## Length limits

A limit is a ceiling, not a target. Most documents need less. Go over a limit only when a named reader needs the text to do their job, and tell the user which reader. The user's own limit wins over this table. An appendix does not count.

"Page 1" is the first screen of the document: the title and the first sections in the type's order.

| Type | Page 1 | Whole document |
|---|---|---|
| Status update, client update email | The whole update | 200 words |
| Decision memo, recommendation, ADR | 300 words | 600 words |
| Proposal | 400 words | 1,200 words |
| Estimate | 300 words | Page 1 plus the breakdown table |
| SOW | 300 words | No limit: it is a contract |
| Design doc | 400 words | 1,500 words |
| Case study | 300 words | 800 words |
| Report, analysis, post-mortem | 400 words | 1,500 words |
| PRD | 400 words | No limit after page 1 (reference) |
| URD/BRD, guide | 300 words | No limit (reference) |

`scripts/doc_check.py` gives the page-1 and total word counts.

Each type is one of three kinds:

| Kind | The reader's job | How it ends |
|---|---|---|
| Decision | Approve, choose or reply | With what you need from the reader: who, what, by when (a status update, an email and a decision memo also state it first) |
| Record | Know what happened and how far to trust it | On the last real point. No action plan. No invented call to action. |
| Reference | Look things up while they work | With the last section. Page 1 says what the document covers and what is still open. |

## Standard structures

Each type below follows the standard structure that readers of that type expect. The sources are named where one exists. The skill makes the text clear inside that structure: plain words, short sentences, headings that are clear, key facts stated explicitly. It does not change the order of the sections.

This section gives a short order for each type. `TEMPLATES.md` gives the full heading templates (with sub-headings, appendices and sources) for more delivery types. Use those for the outline in step 2. Both are starting points; the user decides the final structure.

Rules for every type:

- When the user, the client or the company has a template, use it. It wins over this file.
- Leave out a section when no reader in the reader map needs it. Add a section when the user or a reader needs it.
- Keep the standard section names when readers look for them ("Goals and non-goals", "Alternatives considered"). You may add the point after the name: "Alternatives considered: why not a CDN".

## Decision documents

### Proposal (client or sales proposal)

- **Standard order:** executive summary; background and understanding of the client's need; proposed solution and approach; scope and deliverables; timeline; pricing; team and relevant experience; assumptions and terms; next steps.
- **Executive summary:** part of the standard. 3 to 5 sentences, with the need, the solution, the price and the timeline. It is not the optional TL;DR block.
- **Clarity inside it:** state the need with its number ("SGD 38,000 in penalties last quarter"). Prove the solution with evidence, not adjectives. "Team and relevant experience" holds past results with numbers, not praise. "Next steps" holds the request: who, what, by when.
- **Persuasion:** the background, the solution and the proof follow the story order in READ-FAST.md (context, problem, turn).

### Decision memo, recommendation

- **Standard order:** purpose (the decision needed, by whom, by when); background; options, each with its cost, benefit and risk; recommendation and the reason; next steps.
- **Note:** in this type the decision needed is the first section. That is its standard, not a rule that moves asks to the top of other types.

### Estimate

- **Standard order:** summary (the total, what it buys, and what the number means: effort, price or dates; do not mix them); breakdown by item in a table; assumptions that change the number; exclusions; risks and contingency; validity of the estimate.
- **Rules:** give a range when the number is uncertain, and say what moves it. Show one contingency line; do not pad each task.

### SOW (statement of work)

- **Standard order (common SOW templates):** purpose and background; scope of work; deliverables; schedule and milestones; acceptance criteria; client responsibilities and dependencies; assumptions; exclusions; pricing and payment terms; change control; sign-off.
- **Rules:** a SOW is a contract. Be complete on scope, deliverables and acceptance. Each deliverable has an acceptance check that both sides can mark pass or fail.

### Status update, client update email

- **Standard order (project status report, RAG style):** overall status (green, amber or red, and the date at stake); help or decisions needed; progress since the last update; risks and issues, each with an owner; next steps.
- **Placement:** lead with the point. The status and the request are in the first paragraph. This is the norm for this type.
- **Clarity inside it:** each item with its number; each blocker with its owner and the date it must clear by. Short labelled bullets ("Blocker:", "Ask:", "Done:", "Next:").
- **Leave out:** greetings, "I hope", background the reader knows, thanks, a list of everything done, "please reach out" closings.

### PRD (product requirements document)

- **Standard order (common PRD templates):** overview and background; problem; goals and success metrics; non-goals (out of scope); users and use cases (user stories); requirements, functional and non-functional; design and user experience (links); release plan and milestones; open questions with owners; approvals.
- **Rules:** each requirement has a check that a tester can mark pass or fail. The approver reads the overview, the problem and the goals. Reviewers (IT, risk) and builders need their own detail after it.

## Record documents

### Case study

- **Standard order:** the client (one line); the challenge; the solution; the results, in a table; limits; what it means for a reader with the same problem.
- **Title:** may state the main result with its number and condition ("96.5% field accuracy on 600 test documents").
- **Technical readers:** when an engineer or a technical buyer will read it, add a section "How it works (technical detail)": the architecture, the method, the test setup, the full numbers and what failed.
- **Ending:** the last real point. One contact line is allowed. A case study has no request in the text. The reader action belongs in the cover message.

### Report of findings, analysis

- **Standard order:** executive summary (the main finding and how sure you are); scope and method; findings in order of importance, each with its evidence; limits; conclusions; recommendations only if the user asked for them; appendices.
- **Rule:** separate what you measured from what you infer.

### Post-mortem (incident review)

- **Standard order (Google SRE postmortem):** summary; impact; root cause; trigger; detection; resolution; action items, each with an owner and a date; lessons learned; timeline.
- **Rule:** blameless. Name systems and decisions, not people at fault.

## Reference documents

### URD / BRD (user or business requirements document)

- **Standard order (IEEE 29148 and BABOK style):** introduction (purpose, scope, terms); business objectives; stakeholders; current process and future process; requirements, each with an ID and a pass or fail check; non-functional requirements; assumptions and constraints; open issues with owners; approval.
- **Two readers, two gaps:** the business approvers know the domain and not the system. The engineers who build from it know the system and not the domain. Write each requirement in business words, then give the engineer what they need beside it: the exact value, the reason for the rule in one line, and one example with real values.
- **Rules:** every rule matches the sources exactly (truth rule T3). Where sources disagree, add an open issue.

### Design doc

- **Standard order ("Design Docs at Google", Malte Ubl):** context and scope; goals and non-goals; the design (system diagram, APIs, data storage, key flows); alternatives considered; trade-offs; cross-cutting concerns (security, privacy, observability) and risks; open questions, with an owner each and the decisions needed from reviewers.
- **Explain first.** Context and scope come first. The decisions needed come at the end. Do not move them to the top.
- **Clarity inside it:** context and scope give the problem with its number. Goals are measurable ("p95 latency under 2 seconds"). Each alternative says why it lost, in one line with its number.

### ADR (architecture decision record)

- **Standard order (Michael Nygard's ADR):** title; status; context; decision; consequences.
- **Rule:** one decision for each record, at most one page.

### Guide, how-to, explainer

- **Standard (Diátaxis):** decide the form first: tutorial (learn by doing), how-to guide (do one task), reference (look up facts), explanation (understand why). Do not mix them in one section.
- **How-to order:** what the reader can do after they finish; what they need before they start; numbered steps, one action each, with the expected result where the reader can check it; what to do if it fails.

## A type that is not listed

Use the standard structure for that type in the reader's company or field. If you do not know one, decide the kind (decision, record or reference) and use the ending for that kind. Lead with the point only when the type is a short message whose reader acts on it at once.
