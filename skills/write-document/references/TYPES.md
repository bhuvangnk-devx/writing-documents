# Document types: defaults

Use this file as a menu. The parts listed for a type are the usual ones. Include a part only when a reader in the reader map needs it (SKILL.md steps 1 and 4). The length comes from the readers' questions and the depth the user chose (step 2). The table below sets the ceiling.

## Length limits

A limit is a ceiling, not a target. Most documents need less. Go over a limit only when a named reader needs the text to do their job, and tell the user which reader. The user's own limit wins over this table. An appendix does not count, but nothing on page 1 may depend on it.

| Type | Page 1 (opening, proof and request) | Whole document |
|---|---|---|
| Status update, client update email | The whole update | 200 words |
| Decision memo, recommendation | 300 words | 600 words |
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
| Decision | Approve, choose or reply | With what you need from the reader: who, what, by when |
| Record | Know what happened and how far to trust it | On the last real point. No action plan. No invented call to action. |
| Reference | Look things up while they work | With the last section. Page 1 says what the document covers and what is still open. |

## Decision documents

### Proposal, recommendation, decision memo

- **First paragraph:** what you need approved, by when, and what it costs.
- **Usual parts:** the reason for the choice against the main other option; the cost; the main risk and what you do about it; what you need from the reader.
- **Order:** when the reader is neutral or doubts, use the story order after the first paragraph: context, problem with a number, turn with proof, ask (READ-FAST.md).
- **Leave out by default:** the history of the project, the method, risks that are standard, options that nobody considers, an "about us" or "why us" section, sales adjectives.
- **Scope lists** ("in scope", "out of scope") only when the reader could expect more than you offer.

### Estimate, SOW (statement of work)

- **First paragraph:** the total, what it buys, and what the number means (effort, price or dates; do not mix them).
- **Usual parts:** breakdown by item in a table; assumptions that change the number; what is excluded; what the client must provide and when.
- **Rules:** give a range when the number is uncertain, and say what moves it. Show one buffer line; do not pad each task. A SOW is also a contract: be complete on scope, deliverables and acceptance, and keep page 1 short.

### Status update, client update email

- **First paragraph:** on track, at risk or late (with the date at stake), and the request with its owner. One to three sentences.
- **Then:** what changed, each item with its number; what blocks you, with the owner and the date it must clear by; open decisions. Use short labelled bullets ("Blocker:", "Ask:", "Done:", "Next:").
- **Leave out:** greetings, "I hope", background the reader knows, thanks, a list of everything done, "please reach out" closings.

### PRD (product requirements document)

- **First paragraph:** what the product or phase does, for whom, and the decision you need (approve scope, fund, start).
- **Usual parts:** the problem with evidence; in scope and out of scope; requirements with a check for each that a tester can mark pass or fail; success measures; open questions with owners.
- **Note:** a PRD is a decision document on page 1 and a reference document after it. Keep page 1 enough for the approver. Reviewers (IT, risk) and builders need their own detail after it.

## Record documents

### Case study

- **First paragraph:** the result with its number, and the condition it holds under (a test or production, the sample, the period).
- **Usual parts:** the client's problem in their terms; what was done, in brief; results in a table; limits; what it means for a reader with the same problem.
- **Technical readers:** when an engineer or a technical buyer will read it, add a section "How it works (technical detail)": the architecture, the method, the test setup, the full numbers and what failed. Without it the case study is vague to them.
- **Leave out by default:** the project timeline. Leave out the full method and the tools list only when no technical reader is in the reader map.
- **Ending:** the last real point. One contact line is allowed; if the user gave no contact, tell the user to add one.
- **Reader action:** a case study has no request in the text. The action in the reader map (for example "reply to sales") belongs in the cover message.

### Report of findings, analysis, post-mortem

- **First paragraph:** the main finding and how sure you are.
- **Usual parts:** findings in order of importance, each with its evidence; limits; recommendations only if the user asked for them.
- **Rule:** separate what you measured from what you infer.

## Reference documents

### URD / BRD (user or business requirements document)

- **Page 1:** what the system must do, in a few lines; the key rules with their thresholds; what is still open.
- **Usual parts:** terms (at the front, when readers come from different fields); the process, with a diagram when it has many steps or roles; requirements in a table with an ID and a pass/fail check for each; open items with owners.
- **Two readers, two gaps:** the business approvers know the domain and not the system. The engineers who build from it know the system and not the domain. Write each requirement in business words, then give the engineer what they need beside it: the exact value, the reason for the rule in one line, and one example with real values.
- **Rules:** follow the client template if there is one. Label headings plainly so readers can find sections. Every rule matches the sources exactly (truth rule T3). Where sources disagree, add an open item.

### Design doc

- **First paragraph:** the decision you need from reviewers and by when, and the chosen design in one line with its main number (cost, latency, risk).
- **Page 1:** the problem with its number, the main trade-off, and open items with an owner each.
- **Usual parts:** options considered with the reason for the choice; the design; risks; open questions.

### Guide, how-to, explainer

- **Start:** what the reader can do after they finish, and what they need before they start.
- **Rules:** steps as numbered commands, one action each. Keep explanation apart from steps. Show the expected result of a step when the reader can check it.

## A type that is not listed

Decide the kind (decision, record or reference). Use the reader's job and the ending for that kind. Then follow SKILL.md steps 3 and 4.
