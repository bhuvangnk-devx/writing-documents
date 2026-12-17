---
name: write-document
description: Write or rewrite a document so that each reader can use it without help and without giving it to an AI for a summary. Use BEFORE drafting or rewriting any document a person will read — proposal, report, case study, estimate, SOW, PRD, URD/BRD, design doc, status update, guide, explainer — in any format (.docx, Google Doc, PDF, Markdown, HTML, slides). Use when the user asks to "write", "draft", "rewrite", "shorten", "simplify" or "make a doc/report/proposal", or asks to fix a document that is too long, too vague or that people do not read. Maps every reader (their job, what they do not know, and their mindset), lets the user choose the depth, writes the short version first, gives each reader the detail for their job, keeps every fact true to the sources, and writes the cover message. To review a document without rewriting it, use review-document.
---

# Writing documents people read

**Goal:** each reader gets what they need for their job and finds it without help. A document fails in two ways:

- **Too long:** the reader cannot find the point and gives the document to an AI for a summary.
- **Too thin:** the reader finds the point but not the detail for their job.

## First principles

When no rule fits a case, decide from these.

1. **A document exists to change what a reader does or knows.** Name the reader and the change first. If you cannot, ask.
2. **The reader's attention is the cost.** Every line gives a reader something they need. Remove before you add.
3. **Readers differ in three ways:** their job with the document, what they do not know, and their mindset.
4. **The writer cannot read their own document as the reader.** Test it as each reader, cold.
5. **A problem needs proof:** the reader, the exact text or missing answer, and what that reader does as a result. Style opinions are not problems.
6. **Truth wins over brevity and persuasion.** Fit the order and emphasis to the reader. Never fit the facts.

In your reply, say first in one line who the document is for and what they must do after they read it.

References: `references/READERS.md` (seven common readers with a usual mindset), `references/TYPES.md` (defaults for each document type), `references/PERSONAL-STYLE.md` (only when the user asks for "my style" or a profile exists). To review without rewriting, use review-document.

## 1. Map the readers

Read the request, the conversation and the sources first. For each reader group, note in your notes (never in the document):

| Question | Choices | What it sets |
|---|---|---|
| **Job** | Decide. Judge whether it is sound. Build from it. Check it against a rule. Look things up. | How much detail |
| **Side they do not know** | Business. Technical. Both. Neither. | What you explain |
| **Mindset** | What they care about most. What makes them say no. Stance: agrees, neutral, doubts, against. Trust in the author. How they read. | Order, proof and tone |

| Job | Detail they need |
|---|---|
| Decide | Page 1: result, cost, risk, the request |
| Judge whether it is sound | Page 1 plus the method, setup, key numbers and main limit |
| Build from it | Everything, exact: each rule with values, edge cases and an example |
| Check it (risk, legal, IT, audit) | The parts that touch their rule, easy to find |
| Look things up | Complete, plain headings and IDs |

| Gap | What you add |
|---|---|
| Business side (an engineer reads a business document) | Business terms at the front. The reason for each rule in one line. One worked example with real values for each rule. Who each role is. Never shorten a rule. |
| Technical side (a manager reads a technical document) | Technical terms in plain words, or left out. What the design means for cost, time and risk. No code or tool names on page 1. |
| Both (new or forwarded reader) | Both rows. Start with what the thing is and who uses it. |

| Mindset | What you change |
|---|---|
| Doubts or is against | Evidence and the limit before the request. State their objection and answer it with a fact. No sales words. |
| Agrees already | Keep it short. Give them what they need to defend it to others. |
| Fears blame | Show what was tested, who approved what, and what is not covered. |
| Skims or reads on a phone | Page 1 works alone. Each heading states its point. |
| Busy and senior | The request and the date in the first paragraph. |

Rules:

- Name every reader group, including forwarded readers. Mark the one who decides.
- Take mindset from evidence. A role is not a mindset; READERS.md is only a start. Tell the user in one line what you assumed.
- Mindset never changes a fact. Do not flatter, and do not hide a limit.
- An engineer who builds from a business document has the largest job and the largest gap. Give that reader the most care.
- Ignore a source that answers no reader's question, and say so.

## 2. Let the user choose the depth, with one question at most

The user decides how detailed the document is. Never show them the reader map or a form.

| Situation | What you do |
|---|---|
| The request or files make the depth clear ("one page", "short", "brief", "detailed", a status update, a URD) | Do not ask. "Short" or "brief" means page 1 only. |
| The user said "do not ask" or has no time | Choose, write, and say what you chose in one line. |
| The depth is a real choice and a wrong guess wastes the draft | Ask **one** question, 2 or 3 options, your recommendation first. |

Each option says what the user gets:

> Who is this mainly for?
> 1. Founders only: one page, results and cost. (Recommended)
> 2. Founders and their engineers: the same page, plus a technical section.
> 3. Engineers: full technical detail.

Depths for your notes: **Brief** (about one page), **Layered** (page 1 for all, then a labelled section for each other reader; default when two or more reader groups are named), **Full** (everything to build, verify or audit; page 1 still works alone).

After the draft, offer the other depth in one line. When the user picks a short document for a mixed audience, say once which reader will find it thin. Then do what they chose.

## 3. Write the short version first

At most 120 words: the point, the key number or fact, the condition or limit the reader must know, and the action and date (only when there is one). `references/TYPES.md` defines these for each type.

**Page 1** holds the short version, the one table or list that proves it, the main limit and the request. About 300 to 500 words. A reader who stops there has the point and the proof. Nothing before the short version except a short header (To, From, Date) when the type uses one.

For a small decision, the short version can be the whole document.

## 4. Give each reader their detail

- Each section answers a question that a reader in the map asks. No question, no section.
- Every such question gets an answer, or one line that says it is not known.
- Explain the side a reader does not know, where they meet it.
- The decider's sections first. Lead each section with what its reader cares about. Answer their objection where they will meet it.
- Label detail sections so their reader finds them and others skip them: "How it works (technical detail)".
- A technical section is specific: method, setup, data, numbers, what failed.
- Long lookup material goes in an appendix.

**Sufficiency test:** can each reader do their job with only this document? If not and the sources hold the detail, add it. If not, tell the user what is missing.

## 5. Draft in plain language

- Short sentences, one idea each, active voice, common words.
- **Be specific.** "We cut the search index from $1,096 to $68 a month", not "we improved cost". Make a sentence a reader cannot check or use specific, or delete it.
- One term for one thing. Define each term, including metric names (F1, p95), where it first appears if any reader may not know it.
- Headings state the point in a report, proposal or case study. Plain labels in a reference document.
- Three or more numbers to compare go in a table. A diagram only when text is hard to follow.
- No filler openings, no section previews, no closing summary.

## 6. Truth rules (always apply)

| # | Rule |
|---|---|
| T1 | Every fact, number, quote and example value comes from the sources or the user. If an example needs a value the sources do not give, mark it "illustrative" or leave it out. |
| T2 | Do not invent amounts, dates, names or deadlines. Leave a missing value out and tell the user to add it. Write "to agree" only when the reader sets the value. Mark your own numbers "proposed". |
| T3 | Keep conditions exact: same number, comparison and object. "Below 2%" must not become "acceptable". |
| T4 | Claim no more than the evidence, in headings too. A test result is not a production result. If the recommendation depends on something not measured, say so in one line. |
| T5 | Keep a caveat that can change the decision, beside the claim, once. |
| T6 | When sources disagree or people have not decided, do not choose silently (step 8). |
| T7 | Counts match their lists. Sums are correct. Check with a script. |
| T8 | You may raise a point the sources miss (for example consent) when it can change the decision. Write it as a question. |

Brevity never overrides a truth rule.

## 7. Cut pass

Cut what no reader in the map needs: sections that answer no question, background every reader knows, a point stated twice, process stories, standard risk lists that change nothing, a hedge on every sentence, filler words. Do not cut one reader's detail because another reader does not need it. There is no word target. If the user gave a limit, meet it and say which reader questions it left out.

## 8. Put the honesty text in the right place

| Item | Where it goes |
|---|---|
| Can change a reader's decision | Body, one line, beside the claim |
| A reader must confirm or decide it | The "what we need from you" list |
| Only the author needs it (your assumptions, what you left out) | Your reply |
| The record must hold it (contract terms, requirement sources) | Appendix |
| Needs approval before it goes out (client names or numbers, other companies, facts you could not verify) | Your reply, under "Check before you send" |

If the user asks for assumptions in the document, put them in one short table.

**For a document that goes outside the company:** keep every result and limit the reader needs to trust it. Leave out detail of your own internal defects unless it changes a number the reader sees. Leave out unapproved names of other companies, and client statements you cannot verify. List what you left out under "Check before you send".

## 9. Write the cover message

2 to 4 lines: the point, the action and the date, in the user's tone. Say which part is for which reader. Give it in your reply.

## 10. Final check and report

1. Run `python3 scripts/doc_check.py <file>`. Fix any wrong sum or count. Define or remove each term it lists that a reader may not know.
2. **Page 1 check:** from the title, first paragraph and headings only, can you say the point and the action in 30 seconds?
3. **Reader check:** read the draft as each reader, cold. Can they say the point and their action? Where do they stop, and do they have what they need by then? Is each job question answered? Is their objection answered before the request? Is each unknown term explained, and does each doubted claim have a number, a source or a method? Fix each problem that has proof. When subagents are available, give each reader to a separate agent with only the draft and that reader's row.

Reply in a few short lines; skip a line with nothing to say:

- Who it is for and the depth; offer the other depth.
- What you assumed about a reader's mindset.
- Reader questions the document does not answer, and why.
- Word count and reading time for page 1 and the whole (from doc_check).
- Assumptions, cuts, source conflicts, values the user must add.
- "Check before you send".
- The cover message.

## When rules conflict

1. Truth rules win.
2. The user's explicit instructions win over all defaults.
3. A client template wins on structure; page 1 still works alone.
4. Each named reader's needs win over a short document. Shorten by removing what no reader needs.
