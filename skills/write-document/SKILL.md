---
name: write-document
description: Write or rewrite a document so that each reader can use it without help and without giving it to an AI for a summary. Use BEFORE drafting or rewriting any document a person will read — proposal, report, case study, estimate, SOW, PRD, URD/BRD, design doc, status update, guide, explainer — in any format (.docx, Google Doc, PDF, Markdown, HTML, slides). Use when the user asks to "write", "draft", "rewrite", "shorten", "make a doc/report/proposal", or says a document is too long, too verbose, too vague or that people do not read it. Maps every reader (their job, what they do not know, and their mindset), lets the user choose the depth, writes the short version first, gives each reader the detail for their job, keeps every fact true to the sources, and writes the cover message. To review a document without rewriting it, use review-document.
---

# Writing documents people read

**Goal:** each reader gets what they need for their job, and can find it without help. One reader must decide. Another reader must understand how the thing works. A document fails in two ways:

- **Too long:** the reader cannot find the point, so they give the document to an AI for a summary.
- **Too thin:** the reader finds the point but not the detail for their job, so the document is vague to them.

**Method:** start from the readers, not from a template and not from a word limit. Give every reader a short first page. Then give each reader the detail for their job, in a section they can find. The length is a result of what the readers need. The user chooses the depth.

## First principles

Every rule in this skill comes from these six. When no rule fits a case, decide from them.

1. **A document exists to change what a reader does or knows.** Name the reader and the change before you write. If you cannot, ask.
2. **The reader's attention is the cost.** Every line must give a reader something they need. Remove before you add.
3. **Readers differ in three ways:** their job with the document, what they do not know, and their mindset. Build the document from these three, not from a template.
4. **The writer cannot read their own document as the reader.** So test it: read it as each reader, cold, one reader at a time.
5. **A problem needs proof:** the reader, the exact text or the missing answer, and what that reader does as a result. An opinion about style is not a problem.
6. **Truth wins over brevity and over persuasion.** Fit the order and the emphasis to the reader. Never fit the facts.

In your reply, say first in one line who the document is for and what they must do after they read it.

To review a document without rewriting it, use the review-document skill. Type defaults: `references/TYPES.md`. Personal style: `references/PERSONAL-STYLE.md` (only when the user asks for "my style" or a profile exists).

## Steps

### 1. Map the readers

Read the request, the conversation and the source files first. There are many kinds of reader and many kinds of document. Do not learn a rule for each pair. Answer two questions for each reader group, in your notes:

| Question | Choices | What it sets |
|---|---|---|
| **What is their job with this document?** | Decide. Judge whether it is sound. Build from it. Check it against a rule. Look things up. | How much detail they get |
| **Which side do they not know?** | The business side (the domain, its terms, its rules and why they exist). The technical side (how the system works). Both. Neither. | What you must explain to them |

Name every reader group, including people who get the document forwarded. Mark the reader who decides.

**The job sets the detail:**

| Job | Detail they need | Typical questions |
|---|---|---|
| Decide | Page 1: result, cost, risk, the request | What do you recommend? What does it cost? What do you need from me? |
| Judge whether it is sound | Page 1, plus one section: the method, the setup, the key numbers, the main limit | How does it work? How did you measure it? What can fail? |
| Build from it | Everything, exact: each rule with its values, its edge cases and an example | What exactly must it do? What happens in this case? What is still open? |
| Check it (risk, legal, IT, audit) | The parts that touch their rule, easy to find | Which rule applies? Where does the data go? Who approved what? |
| Look things up | Complete, with plain headings and IDs | Where is the rule for X? |

**The side they do not know sets the explanation:**

| The reader does not know | What you add for them |
|---|---|
| The business side (an engineer who reads a business or requirements document) | Each business term in plain words, at the front. The reason behind each rule, in one line. One worked example with real values for each rule that has a number or a condition. Who each role is and what they do. Do not shorten a rule: the engineer builds exactly what the text says. |
| The technical side (a manager or a client who reads a technical document) | Each technical term in plain words, or leave the term out. What the design means for cost, time and risk. A comparison with something they know. No code and no tool names on page 1. |
| Both sides (a new team member, a forwarded reader) | Both lists above. Start with what the thing is and who uses it. |
| Neither side | Do not explain. Give the facts and the numbers. |

**The mindset sets the order, the proof and the tone.** Two readers with the same job read differently. Write down for each reader, in your notes:

| Question | Why it matters |
|---|---|
| What do they care about most? (cost, revenue, risk, the date, their team's workload, compliance, their own reputation) | The first proof on page 1 is in that unit. |
| What makes them say no, or stop reading? | Answer their strongest objection early, in one line, before they raise it. |
| Where do they stand on the message? (agrees, neutral, doubts, against) | See the table below. |
| Do they know and trust the author? | A new reader needs the method and the source of each number. A reader who trusts the author needs less. |
| How do they read? (skims on a phone, reads closely, gets it forwarded, searches it later) | It sets how much page 1 and the headings must carry. |

| Mindset | What you change |
|---|---|
| Doubts or is against | Put the evidence and the limit before the request. State their objection and answer it with a fact. No sales words. |
| Agrees already | Keep it short. Give them what they need to defend the decision to other people. |
| Fears blame (risk, audit, a manager who reports upward) | Show what was tested, who approved what, and what is not covered. |
| Skims, or reads on a phone | Page 1 works alone. Each heading states its point. |
| Gets it forwarded, with no context | Say what the thing is and who uses it, in the first lines. |
| Busy and senior | The request and the date are in the first paragraph. |

Rules for mindset:

- Take it from evidence: the request, the emails and notes in the files, what the user says about the person. Mark each item "stated" or "assumed" in your notes.
- A role is not a mindset. `references/READERS.md` gives a usual mindset for each role as a start. Replace it when the evidence says something else.
- If the mindset of the reader who decides can change the document and you cannot tell it, it can be the one question in step 2.
- The mindset changes order, emphasis, proof and tone. It never changes a fact (truth rules, step 6). Do not flatter the reader and do not hide a limit because the reader will not like it.
- Never write the mindset into the document. Tell the user in your reply which parts you assumed.

A reader can have a large job and a large gap at once. An engineer who builds from a user requirements document is the common case: the document is full of business terms, and a rule that the engineer reads wrongly becomes a bug. Give that reader the most care.

`references/READERS.md` lists seven common readers (founder, manager, manager with technical depth, CTO, tech lead, engineer, engineer who builds from a business document) with a starting row and a usual mindset for each. Read it when the request names one of them.

Do not drop a reader: a named reader with no answers to their questions is the "too thin" failure. A source file that does not bear on any reader's questions can be ignored. Say so in your reply.

### 2. Let the user choose the depth, with one question at most

"The user" is the person who asks for the document. They decide how simple or how detailed it is. Do not make them work for it: the reader map and your notes stay in your notes. Never show the user the map, a form, or a list of questions.

Work out the readers, their jobs and the depth yourself, from the request and the files. Then do one of these:

| Situation | What you do |
|---|---|
| The request or the files make the depth clear ("one page", "detailed", a status update, a URD) | Do not ask. Write it. |
| The user said "do not ask" or has no time | Do not ask. Choose, write, and say in one line of your reply what you chose. |
| The depth is a real choice and a wrong guess wastes the draft (for example a case study for founders that engineers may also read) | Ask **one** question, with 2 or 3 options and your recommendation first. |

The one question is short and in plain words. Each option says what the user gets, not the name of a depth. Example:

> Who is this mainly for?
> 1. Founders only: one page, results and cost. (Recommended)
> 2. Founders and their engineers: the same page, plus a technical section on how it works.
> 3. Engineers: full technical detail.

Rules:

- One question for each document, at most. If two things are unclear, ask the one that changes the document more and choose a default for the other.
- Never ask what you can find in the request, the conversation or the files.
- After the draft, add one line in your reply that offers the other depth ("Say if you want a technical section for engineers"). The user can change the depth then, with no cost.
- When the user chooses a short document for a mixed audience, tell them once which reader will find it thin. Then do what they chose.

The three depths (names for your notes, not for the user):

| Depth | What it holds | Who it serves | It is thin for |
|---|---|---|---|
| Brief | The short version and the key evidence. About one page. | The reader who decides, when the decision is small or they trust the author. | Technical readers and anyone who must check or build. |
| Layered | Page 1 for everyone, then a labelled detail section for each other reader. | A mixed audience. This is the default when two or more reader groups are named. | Nobody, if the sections cover each reader's questions. |
| Full | Everything a reader needs to build, verify or audit. Page 1 still works alone. | Reference documents (URD, SOW, design doc) and expert reviewers. | Nobody, but a busy reader reads only page 1. |

The user can mix depths: "one page for the founder, full detail for the engineers". Then write a layered document, or two documents if the user asks.

### 3. Write the short version first

Write the full message in at most 120 words:

- The point: the result, the recommendation or the request.
- The key number or fact that supports it.
- The condition or the limit that the reader must know.
- What the reader must do, and by when. Only when the document asks for an action.

`references/TYPES.md` says what these four items are for each type. If there are too many items for 120 words, keep the ones the decision depends on. The others go in the first section.

For a small decision at Brief depth, the short version can be the whole document. Send it as a message or a half-page.

**What page 1 holds.** Page 1 is the part that every reader reads. It holds the short version, the one table or list that proves the point (the results, the cost, or the key rules), the main limit, and the request if there is one. Aim for one screen: about 300 to 500 words. A reader who stops after page 1 must have the point and the proof.

The short version becomes the first paragraph of every longer document. Do not put a table, a history or metadata before it. A short header (To, From, Date, Subject) is fine when the type uses one. When readers come from different fields, a short list of terms can follow it.

### 4. Give each reader their detail

Go through the reader map. For each reader, turn their job and their gap into sections.

- Each section answers a question that a reader in the map will ask. No question, no section.
- Every such question gets an answer, or one line that says the answer is not known. Do not skip one silently.
- Close each reader's gap (step 1): explain the side they do not know, in the place where they meet it.
- Put the sections for the reader who decides first. Then the sections for the other readers.
- Fit each section to its reader's mindset (step 1): lead with what they care about, and answer their strongest objection where they will meet it.
- Label a detail section so its reader finds it and the others can skip it: "How it works (technical detail)", "Integration and data (for IT)".
- A technical section must be specific. Give the method, the setup, the data, the numbers and what failed. A summary of a summary is no use to an engineer.
- Take the usual parts for the type from `references/TYPES.md`. They are a menu, not a required list.
- Use an appendix for long material that readers look up: full tables, raw results, source lists. Say in one line what it holds.

**Sufficiency test.** For each reader, ask: can this person do their job with only this document? A decider can decide. An engineer can explain how it works and can check the numbers. A builder can start work. If the answer is no and the sources hold the detail, add it. If the sources do not hold it, say what is missing and tell the user.

### 5. Draft in plain language

- Short sentences. One idea in each sentence. Active voice. Common words.
- **Be specific, not general.** Give the number, the name, the example or the step. "We improved search cost" is vague. "We cut the search index from $1,096 to $68 a month" is not. If a reader cannot check or use a sentence, make it specific or delete it.
- One term for one thing. Define a term in a few words where it first appears, if any reader in the map may not know it. This includes metric names (F1, recall, p95).
- Headings tell the reader what the section holds. For a report, a proposal or a case study, a heading that states the point is better ("Self-hosting costs more below 20,000 images"). For a reference document, a plain label is better ("Approval rules").
- Three or more numbers that the reader compares go in a table.
- A diagram earns its place only when a process or a system is hard to follow in text.
- Bold only what the reader must not miss. At most a few items on a page.
- No filler openings, no summary of what the section will say, no closing paragraph that repeats the summary.
- Match each section to its reader. Do not explain the field to an expert. Do not use expert terms in the section for the decider.

### 6. Truth rules (always apply, for every type and every depth)

| # | Rule |
|---|---|
| T1 | Every fact, number and quote comes from the sources or the user. Do not add example details, motives or results that the sources do not give. |
| T2 | Do not invent amounts, dates, names or deadlines. If nobody gave one, leave it out of the document, and tell the user in your reply which values they must add before they send (for example the reply date). Write "to agree" in the document only when the reader must set the value. A number that you propose is marked "proposed". |
| T3 | Keep conditions and thresholds exact: the same number, the same comparison, the same object. "Below 2%" must not become "acceptable". |
| T4 | Claim no more than the evidence. A test result is not a production result. One client's result is not a general rule. Titles and headings follow the same rule. If the recommendation depends on a claim that the sources do not support, do not hide the gap: say in one line what is not measured. |
| T5 | Keep a caveat that can change the reader's decision. Put it beside the claim, in one line. |
| T6 | When the sources disagree, or the people have not decided, do not choose a side silently. See step 8 for where to say it. |
| T7 | Counts match their lists. Sums are correct. Check arithmetic with a script. |
| T8 | You may raise a point that the sources do not cover when it can change the decision (for example a legal or consent question). Write it as a question for the reader, not as a fact. |

Brevity never overrides a truth rule. Cut explanation, not accuracy.

### 7. Cut pass

Cut what **no reader in the map** needs. Do not cut one reader's detail because another reader does not need it; put it in that reader's section.

Remove:

1. Any section that answers no question in the map.
2. Background that every reader already knows.
3. A second statement of a point: summary repeated in the body, table repeated in prose, conclusion that repeats the summary.
4. Process story ("first we looked at…") when no reader needs the method. Keep the method for a technical reader, as facts and not as a story.
5. Lists of risks, assumptions or options that are standard and change nothing.
6. Hedges on every sentence. State the limit once.
7. Words: "in order to", "it is important to note", "as mentioned above".

There is no word target. Do not cut to reach a number, and do not add to reach one. If the user gave a length limit, meet it and tell the user which reader questions the limit left out.

### 8. Put the honesty text in the right place

Accuracy creates extra text: assumptions, caveats, open items, source conflicts. Sort each one:

| Item | Where it goes |
|---|---|
| It can change a reader's decision | Main body, one line, beside the claim. State it once: do not repeat it in a risk section. |
| A reader must confirm or decide it | The "what we need from you" list |
| Only the author needs it (your assumptions, source conflicts that do not affect any reader, what you left out) | Your reply to the user, not the document |
| The record must hold it (contract terms, requirement sources) | Appendix |
| Somebody must approve it before the document goes out (a client's name or numbers, a comparison that makes a client look bad, another company's name, a fact that you could not verify) | Your reply to the user, under "Check before you send" |

If the user asks for assumptions inside the document, put them in the document, in one short table.

**A document that goes outside the company** (a case study, a proposal, anything for a client or a prospect). The sources are often internal: an audit, a post-mortem, working notes. Do not copy their content or their tone without a check.

- Keep every result and every limit that the reader needs in order to trust the result (truth rules T4 and T5).
- Leave out the detail of your own internal defects, unless the defect changes a number the reader sees. Then say it in one line.
- Leave out the names of other clients and other companies that the user did not approve.
- Leave out a statement about the client that you cannot verify, or mark it as the client's own statement.
- List what you left out for this reason in your reply, under "Check before you send". The user decides.

### 9. Write the cover message

Most readers see the message before the file, and some read only the message. Write it with the document: 2 to 4 lines, the point, the action and the date, in the user's own tone. When readers have different jobs, say which part is for whom ("section 4 is for your engineering team"). Give it to the user in your reply.

### 10. Final check and report

Do two checks:

1. **Page 1 check.** Read only the title, the first paragraph and the headings. In 30 seconds, can you say the point and what the reader must do? If not, fix the first paragraph.
2. **Reader check.** Take each reader in the map in turn. Read the draft as that reader, cold: forget what the sources say and what you meant. Check:
   - **30-second look:** from the title, the first paragraph and the headings, can this reader say the point and their action?
   - **Stop point:** where does this reader stop or skim, and do they have what they need by then?
   - **Job questions:** is each question of their job answered, specifically enough to use?
   - **Objection:** is their strongest objection answered before the request?
   - **Words and trust:** is each term they do not know explained? Does each claim they will doubt have a number, a source or a method?
   Fix each problem that has proof. When subagents are available, give each reader to a separate agent with only the draft and that reader's row.

Then tell the user, in a few short lines. Leave out a line that has nothing to say:

- Who the document is for and how detailed you made it, in one line. Offer the other depth in one line.
- What you assumed about a reader's mindset, in one line, so the user can correct it.
- Any reader question that the document does not answer, and why.
- The word count, and the reading time for page 1 and for the whole document (about 200 words a minute).
- What you assumed, what you cut, any source conflict, and the values the user must add before they send.
- "Check before you send": the items that need approval (step 8).
- The cover message.

## When rules conflict

1. Truth rules win over everything.
2. The user's explicit instructions win over all defaults: depth, length, structure, style, and where assumptions go.
3. A client or company template wins on structure. Still make page 1 work alone.
4. Each named reader's needs win over a short document. Make the document shorter by the removal of what no reader needs, not by the removal of one reader's detail.
