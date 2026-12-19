# Common readers: starting rows

Use this file when the request names one of these readers. Each row is a start. Adjust it from the request and the files. The three questions in SKILL.md step 1 (the job, the side the reader does not know, and the mindset) decide every case that this table does not cover.

| Reader | Their job | What they want | What they skip | Default depth |
|---|---|---|---|---|
| Founder, business head | Decide; spend money | The result, the cost, the risk, what you need from them | How it works | Page 1 only |
| Manager (not technical) | Decide, report upward, follow progress | Status, scope, dates, cost, who does what, what blocks the work | Code, tools, architecture | Page 1, plus scope and plan |
| Manager with technical depth | Decide, and test whether the approach is sound | The above, plus the approach in brief, the trade-off and the main numbers | Line-by-line detail | Page 1, plus a short "how it works" (a few paragraphs, no code) |
| CTO | Approve the technical direction; own the risk | The chosen design against the other option, cost at scale, security and data, what can fail | Tutorial text, basic definitions | Page 1, plus trade-offs and risks. Detail in a section they can open. |
| Tech lead | Check that it works; plan the build | Architecture, interfaces, limits, edge cases, test results, open questions | Business background | The full technical section |
| Engineer | Build it, or learn from it | Exact method, setup, data, numbers, what failed and why | Business case | The full technical section |
| Engineer who builds from a business document (URD, BRD, process document) | Build exactly what the business asked for | Business terms in plain words, the reason for each rule, exact values, edge cases, one worked example for each rule, open items | Sales text, history of the project | Full. Terms at the front. |

- "Managers" is not one reader. Find out from the request or the files which kind of manager reads the document. If you cannot tell, write for the manager with technical depth: page 1 in plain words, then a short "how it works".
- "A founder and their engineers" is two readers. Use the layered depth: the founder's page first, then the technical section.
- A CTO or a technical manager reads page 1 like a manager and the detail like an engineer. Do not explain basics to them, and do not hide the numbers from them.
- An engineer does not know the client's business by default. In a requirements document, explain the business side to them even when the approvers know it well. Keep that explanation in the terms list and in one line beside each rule, so the approvers can skip it.

## Usual mindset for each reader

This table is a start, not a fact about a person. Use the evidence in the request and the files first (SKILL.md step 1).

| Reader | Often cares most about | Often says no, or stops reading, when | Often reads like this |
|---|---|---|---|
| Founder, business head | Money, growth, speed | The request or the cost is not on page 1. The text sounds like sales. | Skims, often on a phone. Forwards it. |
| Manager (not technical) | The date, the scope, what they must report upward | They cannot repeat the point to their own manager in one sentence. | Reads page 1 closely. Skims the rest. |
| Manager with technical depth | The above, and whether the approach is sound | A claim has no number, or the trade-off is hidden. | Reads page 1, then tests one section in depth. |
| CTO | Risk, cost at scale, security, what they must own later | A limit is missing, or the other option is not compared fairly. | Skims page 1. Goes straight to the weak point. |
| Tech lead | Whether the team can build it and operate it | Interfaces, edge cases or test results are vague. | Reads the technical section line by line. |
| Engineer | Exact facts they can use or check | The text is general, or a number has no method. | Reads closely. Searches it again later. |
| Engineer who builds from a business document | Building the right thing the first time | A business term is not explained, or a rule has no example. | Reads all of it. Returns to single rules many times. |

## What to change for each mindset

| Mindset | What you change |
|---|---|
| Doubts or is against | Evidence and the limit before the request. State their objection and answer it with a fact. No sales words. Order persuasive sections as context, problem, turn, ask. |
| Agrees already | Keep it short. Give them what they need to defend it to others. |
| Fears blame | Show what was tested, who approved what, and what is not covered. |
| Skims or reads on a phone | Page 1 works alone. Each heading states its point. |
| Busy and senior | The request and the date easy to find: in the first paragraph of an update or email, in the type's own "Next steps" or "Open questions" section in other types. |
