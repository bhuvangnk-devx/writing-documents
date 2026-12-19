---
name: write-document
description: Write, draft, rewrite, shorten or simplify any document a person will read (proposal, estimate, SOW, BRD, URD, PRD, design doc, system design, HLD, LLD, ADR, test plan, runbook, status update, report, handover, case study, guide, email) in Markdown, .docx, Google Docs, PDF or slides, or fix a draft that is too long or hard to skim. Shows an outline from the type's template for confirmation, keeps within a measured word budget, and states no invented facts. To review without rewriting, use review-document.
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
7. **Assume the reader skims it or pastes it into an AI.** Keep the request and the must-keep facts explicit, short and easy to find, in the place the document type puts them (step 3).

In your reply, say first in one line who the document is for and what they must do after they read it. Never use em dashes (`—`) in the outline, the document or your reply; use colons, commas, parentheses or periods.

References: `references/READ-FAST.md` (openings, the optional summary block, scannable layout, summary survival, story order), `references/TEMPLATES.md` (index of flexible heading templates by type; read only your type's file in `references/templates/`), `references/TYPES.md` (placement of the request, length ceilings, kinds), `references/READERS.md` (seven common readers with usual mindsets), `references/AI-PATTERNS.md` (AI-writing patterns for the last check in step 10), `references/PERSONAL-STYLE.md` (optional; only when the user asks for "my style" or `~/.writing-style/PROFILE.md` or `~/.claude/writing-style/PROFILE.md` exists). To review without rewriting, use review-document.

## 1. Map the readers and measure the source

Read the request, the conversation and the sources first. When a source is a Markdown or text file, run `python3 scripts/doc_check.py <source>` now and record its exact word count; never guess source length. For each reader group, note in your notes (never in the document):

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
- Take mindset from evidence. A role is not a mindset; `READERS.md` is only a start. Tell the user in one line what you assumed.
- Mindset never changes a fact. Do not flatter, and do not hide a limit.
- An engineer who builds from a business document has the largest job and the largest gap. Give that reader the most care.
- Ignore an unrelated source file that answers no reader's question, and say so.

## 2. Show the outline and get it confirmed before you draft

Think from first principles: ask who reads this, what each reader must do, and which facts serve that.

- IF the user, client or company gives a template, THEN use its headings and order.
- IF no template is given, THEN cover the content of the type's `(core)` headings in `references/TEMPLATES.md`, in its usual order. Their names are examples: write plain headings that fit this document. Merge, move or omit optional headings when useful, as long as each reader finds their content. Never force extra headings onto a short status update or email. Do not move the request to the top unless the type leads with the point or the user asks.

Set a word budget within the ceiling in `references/TYPES.md` (a ceiling is a maximum, never a target):

- IF you rewrite a verbose draft, THEN set the budget below the measured source by cutting filler and repetition.
- IF you turn dense notes into a structured document (such as an HLD), THEN set a budget large enough to hold every distinct substantive source detail without padding or repetition.

Show the user the outline as a sample of the output: each heading and sub-heading in order, with one line under it on what goes there. In the header line, state who it is for, the depth, the measured source word count (when from a source), and the word budget. Use no em dashes (`—`). Do not show the reader map table, and do not draft any section yet. End with "Is this good enough for you?". Draft only after the user confirms.

Depths for your notes: **Brief** (about one page), **Layered** (page 1 for all, then a section for each other reader; default when two or more reader groups are named), **Full** (everything to build, verify or audit; page 1 still works alone).

Example:

> **Outline: Webhook retry queue design** (design doc for the payments lead who approves it, the on-call engineer and security; layered depth; source: 740 words, budget: 480 words)
>
> 1. **4.1% of webhooks fail on timeouts**: how delivery works today and what fails.
> 2. **Goals and non-goals**: 99.9% delivery within 15 minutes, zero duplicate charges; no change to merchant payload format.
> 3. **Postgres outbox with backoff**: retry schedule, idempotency header and dead-letter handling.
> 4. **Alternatives considered**: synchronous retries in the API pod and a new Kafka cluster, with why each lost.
> 5. **Security and risks**: HMAC signature replay window and outbox table growth during a long outage.
> 6. **Open questions and decisions needed**: payments lead approves design by 14 March; security confirms the 15-minute replay window.
>
> Is this good enough for you? Tell me what to add, drop or move.

When the user said "do not ask" or has no time: show the outline in your reply, say you went ahead with it, and draft. After the draft, offer the other depth in one line. When the user picks a short document for a mixed audience, say once which reader will find it thin, then do what they chose.

## 3. Follow the type's structure, and state each fact once

1. **Must-keep list (your notes).** At most 10 lines: the request (who, what, by when), the key numbers, the owners, the dates, and the limit that can change the decision. Each line must appear explicitly in the document, in the section where the type puts it. `python3 scripts/summary_test.py extract <source>` lists candidates.
2. **Keep the structure the user confirmed** in step 2. Put the opening and the request where `references/TYPES.md`, "Placement", says. Only a status update, an update email, a short email and a cover message lead with the point. Each request is explicit: who, what, by when.
3. **No filler openings in any type.** No greeting, no "this document describes", no history of the project. Before the opening, put only a title and a short header (To, From, Date) when the type uses one.
4. **A separate summary block on top (TL;DR) is optional.** Add it only when the user asks for one. Otherwise offer it in one line in your reply.
5. **The user's order wins.** When the user asks for the ask on top, or names a template, use it.
6. **State each detailed table or list once**, in the section that owns it, and point there ("see section 2.2") instead of repeating it. **Keep critical qualifications beside every claim:** IF an executive summary or opening states a headline result, date or target, and a condition, test limit or expiring dependency can change the decision, THEN state that caveat in a few words beside the claim too, and point to the detailed section. Give the caveat in full in one section only; do not restate it in headings or other sections.
7. **Do not fill or narrate what the source does not have.** Leave out any template section, sub-section or table column whose facts are missing from the source. Do not invent consequences, do not repeat "to confirm" down a column, and never write "the source does not state" inside the document. Put real client decisions once under Open questions, and tell the author what you left out in your reply.

`references/READ-FAST.md` gives the openings, the rules for the optional summary block, and the story order (context, problem, turn, ask) for a document that must persuade.

## 4. Give each reader their detail

- Each section answers a question that a reader in the map asks. No question, no section.
- Explain the side a reader does not know, where they meet it.
- Keep the type's section order. Inside each section, lead with what its reader cares about and answer their objection where they meet it.
- Give a detail section a plain heading that says what is in it ("How order lookup works"). Do not add reader labels such as "(for Arjun)" or "(technical detail)".
- Keep technical sections specific: method, setup, data, numbers, what failed.
- Put long lookup material in an appendix.

**Sufficiency test:** can each reader do their job with only this document? If not and the sources hold the detail, add it. If not, tell the user what is missing.

## 5. Draft in plain language

- Write every sentence in the sentence style in `references/AI-PATTERNS.md`: one idea, about 20 words, active voice, "we" and "you", common words. Never use em dashes (`—`).
- **Be specific.** Write "We cut the search index from USD 1,096 to USD 68 a month", not "we improved cost". Make vague sentences specific, or delete them.
- One term for one thing. Define each unfamiliar term or metric (`p95`, `RPO`) once: inline where it first appears, or in a Glossary when the document defines 10 or more domain terms. Never define every term in both places.
- A heading is a few words (at most 8). Either state the point ("Service account blocks go-live", not "Challenges and risks") or keep the standard name readers look for ("Pricing", "Next steps"). Never both, and never a full sentence, date range, price or reader label. Use plain labels in a reference document.
- Paragraphs of at most 4 sentences (under 70 words). One fact per bullet (under 25 words). Put 3 or more numbers to compare in one compact table, without repeating the table in prose. Add a diagram only when text is hard to follow.
- **Write each must-keep fact so it survives alone:** the number with its unit, the owner by name, an exact date (not "soon"), the condition beside the claim, the result and not the activity. Write a request as a request ("We need X from Y by Z"), not as a hope (`references/READ-FAST.md` part 3).
- No filler openings, no section previews, no closing summary that the type does not have, and no sales adjectives in place of evidence.

## 6. Truth rules (always apply)

| # | Rule |
|---|---|
| T1 | Every fact, number, quote and example value comes from the sources or the user. If an example needs a value the sources do not give, mark it "illustrative" or leave it out. |
| T2 | Do not invent amounts, dates, names or deadlines. Leave a missing value out and tell the user to add it. Write "to agree" only when the reader sets the value. Mark your own numbers "proposed". |
| T3 | Keep conditions exact: same number, comparison and object. "Below 2%" must not become "acceptable". |
| T4 | Claim no more than the evidence, in headings too. A test result is not a production result. If the recommendation depends on something not measured, say so in one line. |
| T5 | Keep a caveat that can change the decision right beside every statement of that claim. |
| T6 | When sources disagree or people have not decided, do not choose silently (step 8). |
| T7 | Counts match their lists. Sums are correct. Check with `doc_check.py`. |
| T8 | You may raise a point the sources miss (for example consent) when it can change the decision. Write it as a question. |

Brevity never overrides a truth rule.

## 7. Cut pass

Cut repetition and filler first: sections that answer no question, prose that repeats a table, generic introductions or praise without evidence, hedges, filler words. Never silently delete a distinct substantive source detail (a fact, number, date, named party or owner, scope or exclusion, condition, exception, uncertainty, rejected-option trade-off, or schedule conflict) to meet a word budget.

- IF your outline budget is too tight to keep all substantive source details, THEN keep the details in the body or an appendix and tell the user why the draft is over the initial estimate (while staying within `references/TYPES.md` ceilings where possible).
- IF the user set a hard word limit that cannot fit every detail, THEN meet the hard limit, keep the decision-critical facts and caveats, and list every omitted source detail in your reply.

## 8. Put the honesty text in the right place

| Item | Where it goes |
|---|---|
| Can change a reader's decision | Body, one line, beside the claim |
| A reader must confirm or decide it | The open questions or decisions list |
| Only the author needs it (your assumptions, what you left out) | Your reply |
| The record must hold it (contract terms, requirement sources) | Appendix |
| Needs approval before it goes out (client names or numbers, other companies, facts you could not verify) | Your reply, under "Check before you send" |

If the user asks for assumptions in the document, put them in one short list or table using only columns the source supports.

**For a document that goes outside the company:** keep every result and limit the reader needs to trust it. Leave out internal defects unless they change a number the reader sees. Leave out unapproved names of other companies, and client statements you cannot verify. List what you left out under "Check before you send".

## 9. Write the cover message

Write 2 to 4 lines: the point, the action and the date, in the user's tone. Give it in your reply, never in the document.

## 10. Final check and report

1. **Mechanical check:** run `python3 scripts/doc_check.py <file> --budget <budget>`. Fix any wrong sum or count, em dash, filler opening, paragraph over 70 words, sentence or bullet over 25 words, label heading or heading over 8 words, or vague word. Define in a few words (or replace with plain words) every term it lists, so `doc_check.py` reports none.
2. **Opening and skim check:** read the opening (or Executive summary) alone: check that the reader can name the purpose, impact, action, owner, deadline, and any caveat that could change the decision. Read the headings and first sentences only: check that the reader can find the rationale, trade-offs, dependencies (including date conflicts such as a contract expiring before launch) and next steps; if not, sharpen the heading or add a short pointer.
3. **Source coverage check:** privately match every distinct substantive detail from the source (numbers, dates, scope and exclusions, conditions, exceptions, uncertainties, named parties and owners, rationale and trade-offs) to its place in the body or appendix. Restore any missing detail and remove any unsupported claim.
4. **Summary and reader check:** give the draft to a fresh model with `python3 scripts/summary_test.py prompt <file>`, then run `summary_test.py compare` with your must-keep list (`references/READ-FAST.md`). Read the draft cold as each reader (use subagents when available) to verify their job questions and objections are answered before the request. Separate draft omissions (fix in step 3) from AI summary losses (tighten wording in place).
5. **AI-pattern check:** fix sentence-style breaks and AI-writing patterns from `references/AI-PATTERNS.md` and `doc_check.py` by rewording the sentence in place. Do not change structure, length or facts.
6. **Final gate:** if steps 2 to 5 changed the file, run `python3 scripts/doc_check.py <file> --budget <budget>` and verify source coverage again after your last edit. Cut repetition first; IF a hard limit still conflicts with complete source coverage, THEN flag the conflict and list every omitted detail in your reply.

Reply in a few short lines (use no em dashes; skip a line with nothing to say):

- Who it is for and the depth; offer the other depth, and offer a 2-3 line summary on top if the document has none.
- What you assumed about a reader's mindset.
- Reader questions the document does not answer, and why.
- Exact page-1 and total word counts from the final `doc_check.py` run, against the measured source words and confirmed budget.
- Summary test result: how many must-keep facts survived, and what you changed.
- Assumptions, cuts, source conflicts, values the user must add.
- "Check before you send".
- The cover message.

## When rules conflict

1. Truth rules win.
2. The user's explicit instructions win over all defaults.
3. A client or company template wins on structure; page 1 still works alone. Our own templates are examples: plain, human prose wins over their labels.
4. Each named reader's needs win over a short document. Shorten by removing repetition and what no reader needs.
