# Document types: placement, length limits and kinds

This file sets where the opening and the request go, how long each type can be, and how each kind ends. The section order for each type is in `TEMPLATES.md`. It is the only place for section order.

## Placement

Each type keeps its standard section order. Do not move the request or the decisions to the top of a type that puts them at the end. Readers of that type look for them there.

| Placement | Types | The first paragraph | Where the request goes |
|---|---|---|---|
| **Lead with the point** | Status update, client update email, any short email, cover message | Status update: on track, at risk or late, why, and the request. Email or cover message: the request (who must do what, by when) and the main reason, with its number. | In the first paragraph |
| **Follow the type's order** | All other types | The first section of the template, in concrete terms and numbers, with no filler. Design doc: context and scope, with the problem and its number. Proposal or report: the executive summary. Decision memo: the decision needed, by whom, by when (its standard). Reference type: what it covers, who uses it, what is still open. | In the type's own section ("Next steps", "Open questions", "Approvals"), usually at the end |

In both placements, the request is explicit: who, what, by when, one item per line. An AI summary keeps a clear "Next steps" or "Open questions" section. It drops a hope that is hidden in a paragraph.

The user's order wins, for example "put the ask on top". A 2-3 line summary on top is optional for every type (READ-FAST.md).

## Length limits

A limit is a ceiling, not a target. Most documents need far less. Measure the source first with `scripts/doc_check.py`: when you rewrite an existing draft, set your word budget below the source word count; when you turn rough notes into a structured document, set the tightest budget that holds the source facts without repetition or padding. Go over a ceiling only when a named reader needs the text to do their job, and tell the user which reader. The user's own limit wins over this table. An appendix does not count.

"Page 1" is the first screen of the document: the title and the first sections in the type's order.

| Type | Page 1 | Whole document |
|---|---|---|
| Status update, client update email | The whole update | 250 words |
| Decision memo, business case, ADR | 300 words | 600 words (business case: 1,500) |
| Change request | 200 words | 600 words |
| Steering committee update | 300 words | 800 words |
| Proposal | 400 words | 1,200 words |
| Estimate | 300 words | Page 1 plus the breakdown table |
| SOW | 300 words | No limit: it is a contract |
| Project charter, project closure report | 300 words | 1,500 words |
| Design doc | 400 words | 1,500 words |
| System design (HLD), security design | 400 words | 5,000 words; put detail in appendices |
| Case study | 300 words | 800 words |
| Report, analysis, gap analysis, post-mortem | 400 words | 1,500 words |
| Handover to operations | 300 words | 2,000 words |
| PRD | 400 words | No limit after page 1 (reference) |
| BRD, URD, FRD, LLD, data model, API specification, test plan, UAT plan, cutover plan, runbook, guide | 300 words | No limit after page 1 (reference) |

A type that is not in this table: find its kind below and use the nearest row of that kind. Decision: 300 words on page 1, 1,200 in all. Record: 400 and 1,500. Reference: 300 words on page 1, no limit after it. Tell the user which row you used.

`scripts/doc_check.py <file> --budget <words>` checks the page-1 and total word counts against your budget.

## Kinds

| Kind | The reader's job | How it ends |
|---|---|---|
| Decision | Approve, choose or reply | With what you need from the reader: who, what, by when (a status update, an email and a decision memo also state it first) |
| Record | Know what happened and how far to trust it | On the last real point. No action plan. No invented call to action. |
| Reference | Look things up while they work | With the last section. Page 1 says what the document covers and what is still open. |
