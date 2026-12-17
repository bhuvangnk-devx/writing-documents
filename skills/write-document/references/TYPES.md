# Document types: defaults

Use this file as a menu. The parts listed for a type are the usual ones. Include a part only when a reader in the reader map needs it (SKILL.md steps 1 and 4). The length comes from the readers' questions and the depth the user chose (step 2), not from the type.

Each type is one of three kinds:

| Kind | The reader's job | How it ends |
|---|---|---|
| Decision | Approve, choose or reply | With what you need from the reader: who, what, by when |
| Record | Know what happened and how far to trust it | On the last real point. No action plan. No invented call to action. |
| Reference | Look things up while they work | With the last section. Page 1 says what the document covers and what is still open. |

## Decision documents

### Proposal, recommendation, decision memo

- **First paragraph:** what you recommend, what it costs, what you need approved.
- **Usual parts:** the reason for the choice against the main other option; the cost; the main risk and what you do about it; what you need from the reader.
- **Leave out by default:** the history of the project, the method, risks that are standard, options that nobody considers.
- **Scope lists** ("in scope", "out of scope") only when the reader could expect more than you offer.

### Estimate, SOW (statement of work)

- **First paragraph:** the total, what it buys, and what the number means (effort, price or dates; do not mix them).
- **Usual parts:** breakdown by item in a table; assumptions that change the number; what is excluded; what the client must provide and when.
- **Rules:** give a range when the number is uncertain, and say what moves it. Show one buffer line; do not pad each task. A SOW is also a contract: be complete on scope, deliverables and acceptance, and keep page 1 short.

### Status update

- **Whole document:** usually under 200 words. On track or not; what changed; what blocks you; what you need. No list of everything done.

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

- **Page 1:** the problem, the chosen design, the main trade-off, and the decision you need from reviewers.
- **Usual parts:** options considered with the reason for the choice; the design; risks; open questions.

### Guide, how-to, explainer

- **Start:** what the reader can do after they finish, and what they need before they start.
- **Rules:** steps as numbered commands, one action each. Keep explanation apart from steps. Show the expected result of a step when the reader can check it.

## A type that is not listed

Decide the kind (decision, record or reference). Use the reader's job and the ending for that kind. Then follow SKILL.md steps 3 and 4.
