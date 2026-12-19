---
name: review-document
description: Review, check, critique or proofread any document a person will read (proposal, estimate, SOW, BRD, URD, PRD, design doc, system design, HLD, status update, report, case study, guide, email, slides), or answer "is this ready to send", "will the client read this", "is this too long" or "what will an AI summary say". Reads the document cold as each reader and reports ranked findings with proof. Does not rewrite unless asked; to write or rewrite, use write-document.
---

# Review a document as its readers

**Goal:** predict what each reader does with the document, and show the user the few changes that alter that result. A review is not a list of style opinions.

## First principles

Every rule here comes from these five. When no rule fits a case, decide from them.

1. **A document exists to change what a reader does or knows.** Name the reader and the change before you review.
2. **The reader's attention is the cost.** A finding that adds text must change a reader's next action.
3. **Readers differ in three ways:** their job with the document, what they do not know, and their mindset.
4. **The author cannot read their own document as the reader.** Read it as each reader, cold, one reader at a time.
5. **A finding needs proof:** the reader, the exact text or the missing answer, and what that reader does as a result. A point without all three is not a finding. "No findings" is a valid result.

Truth wins over brevity and persuasion: a wrong fact is always the top finding.

In your reply, say first in one line who the document is for and what they must do after they read it. Never use em dashes (`—`) in your report or suggested fixes; use colons, commas, parentheses or periods.

## 1. Build the reader model

Take it from the document, the request, the conversation and any files. For each reader group, write in your notes:

| Question | Choices | What it tells you |
|---|---|---|
| **Job with the document** | Decide. Judge whether it is sound. Build from it. Check it against a rule (risk, legal, IT, audit). Look things up. | Which questions the document must answer |
| **Side they do not know** | Business. Technical. Both. Neither. | Which terms and reasons the document must explain |
| **Mindset** | What evidence or the user says this reader cares about, doubts or will say no to (`references/READERS.md` gives starting points). | Which objection the document must answer early |

Questions for each job:

| Job | The reader asks |
|---|---|
| Decide | What do you recommend? What does it cost? What is the risk? What do you need from me, by when? |
| Judge whether it is sound | How does it work? How did you measure it? What can fail? |
| Build from it | What exactly must it do? What happens in this edge case? What is still open? |
| Check it | Which rule applies? Where does the data go? Who approved what? |
| Look things up | Where is the rule for X? |

Rules:

- Name every reader group, including people who get it forwarded. Mark the reader who decides.
- `references/READERS.md` gives starting rows and usual mindsets for seven common readers (founder, manager, manager with technical depth, CTO, tech lead, engineer, engineer who builds from a business document). Take mindset from evidence first.
- If you cannot tell who reads the document, ask one question: "Who reads this, and what must they do after?" Do not ask more. Assume the rest and report what you assumed.
- Do not ask the author what they meant. The reader cannot ask either.

## 2. Reader pass: read as each reader, one at a time

Do one separate pass for each reader. Start each pass cold: use only the document and that reader's row. Do not use what you know from the sources or from the author.

When you can start subagents, give each reader to a different agent. Give the agent only the document and that reader's row, not the author's intent and not the other passes. When you cannot, do the passes one after the other, and finish the 30-second look for every reader before you read the full document.

In each pass, act as the reader and record:

| Check | What you record |
|---|---|
| **30-second opening check.** Read only the title and the opening (or Executive summary). | Can this reader name the purpose, impact, action, owner and deadline? IF a condition or caveat could change the decision (such as an untested live case or an expiring contract), is it right beside the claim? Missing caveats beside claims are rank 1 or 2 findings. |
| **Skim check.** Read only the headings and first sentences of each section. | Can this reader find the rationale, trade-offs, dependencies and next steps? Flag headings or missing pointers that hide them. |
| **Stop point.** Read on as this reader reads. | Where this reader stops or starts to skim, and why. |
| **Job questions.** | For each question of this reader's job: answered or not, where, and whether the answer is specific enough to use. |
| **Mindset and objections.** | Whether the document answers this reader's main objection or stated concern, and where. An answer after the request is late. |
| **Unknown words.** | Each term this reader does not know and the document does not explain. |
| **Trust.** | Each claim this reader will not believe as written: no number, no source, no method, or a claim larger than its evidence. |
| **Next action.** | What this reader does after reading: acts, asks a question (which one), forwards it, ignores it, or gives it to an AI for a summary. |

### The AI summary pass

Many readers paste a long document into an AI and ask "what was this doc about?". Test that reader too.

1. Write the must-keep list: at most 10 facts the decider must not lose (the request with owner and date, the key numbers, the main limit). `python3 scripts/summary_test.py extract <file>` lists candidates.
2. Give the document to a fresh model that has seen nothing else (a subagent, a CLI call, or a new chat) with the prompt from `python3 scripts/summary_test.py prompt <file>`.
3. Run `python3 scripts/summary_test.py compare <facts.txt> <summary.txt>`, then read each BLURRED or DROPPED fact yourself.

Each lost fact is an AI-summary finding (proof: the summary text). Separate AI summary losses from draft omissions: a fact missing from the document itself belongs in the Truth pass (step 3), whereas a fact present in the document that the summary dropped or blurred belongs here. When no fresh model is available, skip this pass and say so in the report.

## 3. Truth pass

First run `python3 scripts/doc_check.py <file>` on a Markdown copy. It reports page-1 and total word counts, the opening, filler openings, em dashes, paragraphs over 70 words, sentences or bullets over 30 words, label headings, vague words, table totals that do not add up, counts that do not match their list, and terms with no definition nearby. Treat its output as candidates: a flagged item is a finding only when it changes what a reader in the model does (for example, a status update hides the request in its last paragraph, so the busy decider never sees it). Do not flag a design doc, proposal or other structured type because its request is at the end, and do not ask to reorder a standard structure: that is its usual order. Flag it only when the request is missing, vague or hidden in a paragraph.

- With the sources: privately check every distinct substantive source detail (numbers, dates, names, owners, scope and exclusions, conditions, exceptions, uncertainties, and rejected-option trade-offs) against the document. Flag any silent omission, weakened condition ("below 2%" turned into "acceptable"), or claim separated from a qualification that can change the decision.
- Without the sources: check that counts match their lists and sums are correct (`doc_check.py` checks both). Flag any headline claim whose qualification sits only in a later section or is missing, and list important claims with no evidence. Say that you could not check facts against sources.
- Check for internal contradictions or schedule collisions across sections (for example, a vendor contract expiring before the pilot or launch date).

## 3b. AI-pattern pass (last)

Read the document once against `references/AI-PATTERNS.md`, and check the AI-writing patterns that `doc_check.py` lists. Each hit is a finding when it makes a reader skim or trust the text less. Proof: the quoted line and the pattern name. Merge hits of one pattern into one finding. These are usually rank 3 (Slows); rank 2 when they fill page 1. Do not flag template headings, required tables or required lists: the type's structure rules win.

## 4. Keep only the findings with proof

For each candidate, write the reader, the text and the result. Drop it when one of the three is missing. Drop it also when:

- It is a style preference that changes nothing for a reader.
- It asks for detail that no reader in the model needs.
- It makes the document longer and does not change a reader's next action.

Merge findings with one cause. Five undefined terms are one finding: "no definitions for the engineer". Count what you dropped.

Rank by the result for the reader:

| Rank | Result for the reader |
|---|---|
| 1. Blocks | The reader cannot do their job: cannot decide, builds the wrong thing, refuses, or holds the decision until the author answers a question. A wrong fact, or two statements that contradict each other on a fact, is always rank 1. |
| 2. Loses | The reader stops reading, or gives the document to an AI. The AI summary drops or blurs a must-keep fact. A wall of text before the point. |
| 3. Slows | The reader gets there, with extra work or a question that does not hold the decision. |

## 5. Report

Give the user this, and nothing more:

1. **Frame:** who the document is for and what it must achieve. One line.
2. **Verdict for each reader:** one line. What this reader does next, and why. Example: "CTO: holds approval. The failover claim has no test result."
3. **Findings:** a table, rank 1 first, at most seven rows. Columns: rank, reader, the text or the missing answer, what the reader does, the fix. Give the count of findings that did not fit, in one line.
   For an AI-pattern finding, put the quoted line and the pattern name in the text column, and a short plain rewrite as the fix.
4. **Keep:** at most three things that work for a reader and must stay in a rewrite.
5. **Assumed:** what you assumed about the readers and about unclear words in the request.
6. **Facts:** what you checked (counts, sums, sources) and what you could not check.
7. **AI summary:** how many must-keep facts survived the summary test, and which were lost. Or one line that you could not run it.

Then say in one line that this is a prediction from a model of the readers. The real test is one real reader: ask them to say the point back after page 1.

Rules for the report:

- Quote the text exactly. Give the section name so the user can find it.
- Give each fix as a concrete change: the new sentence, the section to move, the number to add. Not "make it clearer". Use no em dashes (`—`).
- Do not invent a value for a fix. Write a placeholder in square brackets and say that the author must fill it.
- Do not rewrite the document unless the user asked. Offer the rewrite in one line. When the user asks to "review and fix", apply the fixes with the write-document skill if it is installed, and list what you changed.
- Do not soften a rank 1 finding. Do not add praise to balance the list.
- When two readers need opposite things, do not choose for the user. Name the readers that conflict and give the layered fix: one page 1 for all, then one labelled section for each reader.
- Never put the reader model or your guesses about a person into the document.
