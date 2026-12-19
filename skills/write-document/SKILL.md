---
name: write-document
description: Write or rewrite a document so that each reader gets the point in 30 seconds, can use it without help, and does not need an AI to summarize it. Use BEFORE drafting or rewriting any document a person will read — proposal, report, case study, estimate, SOW, PRD, URD/BRD, design doc, status update, client update email, guide, explainer — in any format (.docx, Google Doc, PDF, Markdown, HTML, slides). Use when the user asks to "write", "draft", "rewrite", "shorten", "simplify", "add a TL;DR", "make it skimmable" or "make a doc/report/proposal", or says a document is too long, too vague, or that the client will not read it. Keeps the standard structure of each type, leads with the point only in status updates and emails, maps every reader, keeps the key numbers, owners, dates and requests explicit so an AI summary cannot drop them, keeps every fact true to the sources, and tests the draft with a summary test. To review a document without rewriting it, use review-document.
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
7. **Assume the reader skims it or pastes it into an AI.** The request and the must-keep facts must be explicit, short and easy to find, so that both a skimming reader and an AI summary keep them. Where they go depends on the type (step 3).

In your reply, say first in one line who the document is for and what they must do after they read it.

References: `references/READ-FAST.md` (openings, the optional summary block, scannable layout, summary survival, story order), `references/TYPES.md` (section order, placement and length limits for each document type), `references/READERS.md` (seven common readers with a usual mindset), `references/PERSONAL-STYLE.md` (optional; only when the user asks for "my style" or `~/.claude/writing-style/PROFILE.md` exists). To review without rewriting, use review-document.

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

Rules:

- Name every reader group, including forwarded readers. Mark the one who decides.
- Take mindset from evidence. A role is not a mindset; READERS.md is only a start, and it says what to change for each mindset. Tell the user in one line what you assumed.
- Mindset never changes a fact. Do not flatter, and do not hide a limit.
- An engineer who builds from a business document has the largest job and the largest gap. Give that reader the most care.
- Ignore a source that answers no reader's question, and say so.

## 2. Show the outline and get it confirmed before you draft

Think from first principles about the source the user gave, even when it is large (for example a full architecture with every detail). Ask: who reads this, what each reader needs to do, and which content serves that. Start from the standard structure for the type (`references/TYPES.md`). Adapt it to this content: rename headings to state their point, drop sections no reader needs, and add sub-headings where the content is large.

Show the user the outline as a sample of the output: each heading and sub-heading in order, with one line under it that says what goes there. Add one line on who it is for and the depth. Do not show the reader map table, and do not draft any section yet. End with "Is this good enough for you?". Change the outline as the user asks, and show it again if the change is large. Draft only after the user confirms.

Depths for your notes: **Brief** (about one page), **Layered** (page 1 for all, then a labelled section for each other reader; default when two or more reader groups are named), **Full** (everything to build, verify or audit; page 1 still works alone).

Example:

> **Outline: Briefing Service caching design** (design doc, for the engineering manager who approves it, the tech lead and the security team; layered depth, about 1,200 words)
>
> 1. **Context and scope**: what the Briefing Service does and why briefings take 14.2 s today.
> 2. **Goals and non-goals**: under 2 s on a cache hit, LLM cost back under USD 1,200 a month; not a rewrite of the data warehouse calls.
>    - 2.1 How we measure it: p95 latency and monthly LLM cost.
> 3. **Design: a shared Redis cache keyed on the input data**: the request flow, key design, expiry rules and what happens on a miss.
> 4. **Alternatives considered**: per-pod in-memory cache, and precomputed nightly briefings, with why we did not pick each.
> 5. **Trade-offs and risks**: stale data after a portfolio change, Redis as a new dependency.
> 6. **Security**: what is stored, encryption at rest, who can read the cache (for the security team).
> 7. **Open questions and approvals**: approve the design by 6 January; security confirms encryption; notifications team approves sharing their Redis cluster.
>
> Is this good enough for you? Tell me what to add, drop or move.

When the user said "do not ask" or has no time: show the outline in your reply, say you went ahead with it, and draft. After the draft, offer the other depth in one line. When the user picks a short document for a mixed audience, say once which reader will find it thin. Then do what they chose.

## 3. Follow the type's structure, and make the key facts explicit

1. **Must-keep list (your notes).** At most 10 lines: the request (who, what, by when), the key numbers, the owners, the dates, and the limit that can change the decision. Each line must appear explicitly in the document, in the section where the type puts it. `python3 scripts/summary_test.py extract <source>` lists candidates.
2. **Keep the type's standard structure** from `references/TYPES.md` (for example the Google design doc structure, common SOW and PRD templates, a RAG status report). A template from the user, client or company wins over it. The structure wins over "lead with the point". The skill makes the text clear inside the structure; it does not reorder, rename or drop standard sections that a reader needs.
   - **Lead with the point** only in a status update, a client update email, any short email and the cover message: the first paragraph states the status or the request.
   - **In every other type** (proposal, design doc, PRD, SOW, estimate, report and others), the opening is the type's first standard section (for example "Context and scope" in a design doc), in concrete terms and numbers. The decisions and requests go in the type's own section ("Open questions", "Next steps", "Approvals"), usually the last. Each request is explicit: who, what, by when.
3. **No filler openings in any type.** No greeting, no "this document describes", no history of the project. Before the opening, only a title and a short header (To, From, Date) when the type uses one.
4. **A separate summary block on top (TL;DR) is optional.** Add it only when the user asks for one. Otherwise offer it in one line in your reply.
5. **The user's order wins.** When the user asks for the ask on top, or names a template, use it.

`references/READ-FAST.md` gives the openings, a before and after example, the rules for the optional summary block, and the story order (context, problem, turn, ask) for a document that must persuade. Page-1 and whole-document length limits for each type are in `references/TYPES.md`.

For a status update, the first paragraph can be the whole document.

## 4. Give each reader their detail

- Each section answers a question that a reader in the map asks. No question, no section.
- Every such question gets an answer, or one line that says it is not known.
- Explain the side a reader does not know, where they meet it.
- Keep the type's section order. Inside it, lead each section with what its reader cares about. Answer their objection where they will meet it.
- Label detail sections so their reader finds them and others skip them: "How it works (technical detail)".
- A technical section is specific: method, setup, data, numbers, what failed.
- Long lookup material goes in an appendix.

**Sufficiency test:** can each reader do their job with only this document? If not and the sources hold the detail, add it. If not, tell the user what is missing.

## 5. Draft in plain language

- Short sentences, one idea each, active voice, common words.
- **Be specific.** "We cut the search index from $1,096 to $68 a month", not "we improved cost". Make a sentence a reader cannot check or use specific, or delete it.
- One term for one thing. Define each term, including metric names (F1, p95), where it first appears if any reader may not know it.
- Headings state the point in a report, proposal, design doc, status update or case study where it helps the reader ("Service account blocks go-live", not "Challenges and risks"). Keep the standard section names when readers look for them ("Goals and non-goals", "Alternatives considered"); you may add the point after the name. Plain labels in a reference document.
- Paragraphs of at most 4 sentences. One fact per bullet. Three or more numbers to compare go in a table. A diagram only when text is hard to follow.
- **Write each must-keep fact so it survives alone:** the number with its unit, the owner by name, an exact date (not "soon"), the condition beside the claim, the result and not the activity. A request reads as a request ("We need X from Y by Z"), not as a hope. Rules and examples: `references/READ-FAST.md` part 3.
- No filler openings, no section previews, no closing summary that the type does not have, no sales adjectives in place of evidence. A standard section such as "Team and relevant experience" holds facts with numbers, not praise.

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

Cut what no reader in the map needs: sections that answer no question, background every reader knows, a point stated twice, process stories, standard risk lists that change nothing, a hedge on every sentence, filler words. Do not cut one reader's detail because another reader does not need it.

`references/TYPES.md` gives a length limit for page 1 and for the whole document of each type. A limit is a ceiling, not a target. A rewrite is shorter than its source unless a reader in the map lacked an answer; if your draft is longer, say which reader needed the added text. If the user gave a limit, meet it and say which reader questions it left out.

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

1. Run `python3 scripts/doc_check.py <file>`. Fix any wrong sum or count. Define or remove each term it lists that a reader may not know. Fix the opening if it is filler, or if it does not follow the type's placement (TYPES.md). Split each paragraph it flags, and turn each label heading it flags into a point, unless the document is a reference document.
2. **Scan check:** from the title, the first paragraph and the headings only, can you say what the document is about, and find the request in 30 seconds? For a status update or an email, the request must be in the first paragraph. For other types, it must be in its own clearly named section.
3. **Summary test:** give the draft to a fresh model with the prompt from `python3 scripts/summary_test.py prompt <file>`, then run `summary_test.py compare` with your must-keep list. Fix each lost or blurred fact by stating it explicitly or giving it its own line, not by adding text or breaking the type's order. Steps and the fallback when no fresh model is available: `references/READ-FAST.md`, "The summary test".
4. **Reader check:** read the draft as each reader, cold. Can they say the point and their action? Where do they stop, and do they have what they need by then? Is each job question answered? Is their objection answered before the request? Is each unknown term explained, and does each doubted claim have a number, a source or a method? Fix each problem that has proof. When subagents are available, give each reader to a separate agent with only the draft and that reader's row.

Reply in a few short lines; skip a line with nothing to say:

- Who it is for and the depth; offer the other depth. Offer a 2-3 line summary on top if the document has none.
- What you assumed about a reader's mindset.
- Reader questions the document does not answer, and why.
- Word count and reading time for page 1 and the whole (from doc_check), against the source length when you rewrote one.
- Summary test result: how many must-keep facts survived, and what you changed.
- Assumptions, cuts, source conflicts, values the user must add.
- "Check before you send".
- The cover message.

## When rules conflict

1. Truth rules win.
2. The user's explicit instructions win over all defaults.
3. A client template wins on structure; page 1 still works alone.
4. Each named reader's needs win over a short document. Shorten by removing what no reader needs.
