# Read fast, and survive an AI summary

Use this file at SKILL.md steps 3, 5 and 10. It has three parts:

1. The opening: structure first, lead with the point only in updates and emails, and the optional summary block.
2. Scannable layout: what a reader sees in the first 10 seconds.
3. Summary survival: how to state a fact so an AI summary keeps it.

## Why this matters

Two things happen to a long document:

- The reader sees a wall of text and skips it.
- The reader pastes it into an AI and asks "what was this doc about?". The AI keeps the general topic and drops or blurs the details: the number, the owner, the date, the condition, the request.

A document that a person can read in 30 seconds also survives an AI summary. Both readers take what is first, explicit and short.

## 1. The opening

### Structure first, then the point

The type's standard structure wins (TYPES.md, "Structure wins"). Only a status update, a client update email, a short email and a cover message lead with the point. Every other type opens with the first section of its standard structure, and puts the request in its own section, usually at the end.

| Placement | The first paragraph |
|---|---|
| Lead with the point: status update | On track, at risk or late, why, and the request if there is one |
| Lead with the point: email, cover message | The request (who must do what, by when) and the main reason, with its number |
| Follow the type: design doc | "Context and scope": the problem with its number. Concrete, short, no history. |
| Follow the type: proposal, report | The executive summary: the need or the main finding, with its number |
| Follow the type: PRD, SOW | The overview or the purpose, in concrete terms |
| Follow the type: decision memo | The purpose: the decision needed, by whom, by when (its standard) |
| Follow the type: case study | The client and the challenge, with its number |
| Follow the type: reference (URD/BRD, guide) | What the document covers, who uses it, and what is still open |

Before the opening, allow only a title and a short header (To, From, Date).

In any type, never open with: a greeting, "I hope", "I wanted to share", "As you may recall", "This document describes", "In today's ...", a company introduction, or the history of the project.

**Before (a status update):**

> I hope everyone had a great week! As we continue our journey on the RM Assistant engagement, I wanted to share a comprehensive overview of where things stand.

**After (a status update, so it leads with the point):**

> Phase 2 go-live on 15 January is at risk, because the production service account is not created yet. Pak Hendra, please escalate the request to Reza's manager, so the account exists by 23 December.

### Optional: a summary block on top

A separate 2 to 3 line summary at the very top (a "TL;DR" or "In short" block) is the user's choice. Do not add it by default.

- Add it when the user asks for a TL;DR, a summary on top, or a version for people who will not read on.
- Otherwise, offer it in one line in your reply: "Want a 2-3 line summary on top?"
- When you add it: 2 to 3 lines, the request and the must-keep facts only, no new facts, and do not repeat it word for word in the first paragraph. It sits above the type's first section and does not change the section order.

### Story order for a document that must persuade

Use this order inside the standard sections of a proposal ("Background", "Proposed solution"), a recommendation or a case study ("Challenge", "Solution", "Results"). It does not add sections. Keep each part short. The ask goes in the type's "Next steps" section and is explicit.

| Part | What it says | Example |
|---|---|---|
| Context | The situation the reader knows, in one line | "Lumen keys in 9,000 shipping documents a month by hand." |
| Problem | What it costs them, with a number | "Data errors caused SGD 38,000 in customs penalties last quarter." |
| Turn | What changes it, and the proof | "A pilot on 600 of your documents read 96.5% of fields correctly." |
| Ask | What you need, from whom, by when | "Sign by 20 January to start in February." |

No adjectives in place of evidence. "Transformative", "seamless", "cutting-edge", "world-class", "significant value" and "excited to partner" say nothing a reader can check. Delete them.

## 2. Scannable layout

| Rule | Limit | Why |
|---|---|---|
| Headings state the point in a decision or record document | "Service account blocks go-live", not "Challenges and risks" | A reader who reads only headings gets the story |
| Paragraph length | At most 4 sentences or about 70 words | A longer block reads as a wall and is skipped |
| Sentence length | Most under 20 words; none over 30 | Long sentences hide the fact in the middle |
| One fact per bullet | A bullet that holds two facts loses one in a summary | |
| Numbers to compare | 3 or more go in a table | A table is faster than prose for numbers |
| Bold | Only the key fact or the request, at most one bold phrase per paragraph | Bold everywhere is bold nowhere |
| Generic sections | No "About us", "Thank you" or "Conclusion" section unless the type's standard has it | They answer no reader question |

`scripts/doc_check.py` reports long paragraphs, long sentences, label headings, filler openings and vague words. Treat its output as candidates.

## 3. Summary survival

An AI summary keeps what is explicit and drops what the reader must infer. Write each must-keep fact so that it survives alone.

| Rule | Blurs in a summary | Survives |
|---|---|---|
| Put the number in the sentence, with its unit | "Costs were somewhat higher than estimated." | "LLM cost was USD 1,850 in November against a USD 1,200 budget." |
| Name the owner | "We need someone to escalate this." | "Pak Hendra: escalate the request to Reza's manager." |
| Give an exact date | "soon", "in the coming weeks", "ASAP" | "by 23 December" |
| Keep the condition beside the claim | Claim in section 2, limit in section 6 | "96.5% field accuracy on 600 historical documents (live documents not tested)." |
| Say the result, not the activity | "We had a productive session with compliance." | "Compliance requires Ibu Ratna's team to review recommendations before production." |
| Use the same term every time | "service account", then "the SA", then "access" | "service account" every time |
| No references back | "as discussed", "the above issue", "this" at the start of a section | Repeat the noun |
| State a request as a request | "We would really appreciate it if ..." | "Ask: ..." or "We need ..." |
| Mark what is decided and what is open | "We are looking at some options." | "Open: caching or shorter prompts. Decision by 10 January." |

### The summary test (SKILL.md step 10)

1. Write the must-keep list: at most 10 lines. Each line is one fact a reader must not lose: the request (who, what, by when), the key numbers, the owners, the dates, the main limit. `python3 scripts/summary_test.py extract <file>` lists candidates.
2. Give the document to a fresh model that has seen nothing else: a subagent, `claude -p`, or a new chat. Use the exact prompt from `python3 scripts/summary_test.py prompt <file>`. Save its answer.
3. Run `python3 scripts/summary_test.py compare <facts.txt> <summary.txt>`. Read each BLURRED or DROPPED line yourself; the script matches tokens, not meaning.
4. For each lost fact, make it explicit with the rules above: its own line, a number, an owner, a date. In a status update or an email, also move it higher. In other types, keep the type's standard order; an explicit "Open questions" or "Next steps" section at the end survives a summary. Do not add new text to fix it. Run the test once more.

When no fresh model is available, do the test yourself from the first screen only (title, first paragraph, headings). Tell the user that the test was not independent.

Pass: the request and every number, owner and date in the must-keep list survive. A lost limit is a fail when it can change the decision.
