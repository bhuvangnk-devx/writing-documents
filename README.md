# writing-documents

One document skill for the whole team. It has two parts:

- **write-document** writes or rewrites a document that a reader gets in 30 seconds and can use without an AI in the middle.
- **review-document** reads a document as each of its readers, and tells you what they will do with it.

## The problem

Everybody writes more documents now, and the documents get longer. Clients do not read them. A client sees a wall of text, pastes it into an AI, and asks "what was this doc about?". The AI keeps the topic and drops the details: the number, the owner, the date, the condition, the request.

These skills make the agent write for that reader:

- **Each type starts from a standard template.** The agent shows you an outline first, built from a heading template for the type. `TEMPLATES.md` has templates for 30 consulting and IT services types, from proposal and SOW to system design, test plan, runbook and handover. We built them from published standards and common industry templates: arc42, ISO/IEC/IEEE 42010 and 29148, IEEE 1016, TOGAF, the C4 model, Google design docs, ISO/IEC/IEEE 29119-3, PMI, PRINCE2, the US GSA SOW template, Shipley proposals and the Google SRE book. Each template names its sources. Each template marks 3 to 6 core headings; the agent adds the others only when a reader needs them. You keep, drop or change sections, and your own template wins. A status update or an email leads with the status or the request. A 2-3 line summary on top is optional: the agent offers it, and you decide.
- **What our tests show.** Page 1 got shorter, the documents are easy to scan (no paragraph over 70 words, no vague words), and every fact comes from the source. The agent also runs an AI summary test: a fresh model summarizes the draft, and a script checks which must-keep facts survived. In our tests, AI summaries kept more facts only for the long system design, and we ran each test twice only. See `tests/RESULTS.md`.
- **Short and scannable.** Each document type has a length limit. Headings state the point. Paragraphs are short. A script flags walls of text, filler openings and vague words.
- **Each reader gets their detail.** A manager reads page 1. An engineer gets a labelled technical section after it.
- **The agent invents nothing.** Facts come from your sources. The agent leaves out a missing amount or date and tells you.

## Install

Pick one. Each takes about a minute.

**Claude Code (recommended):**

```text
/plugin marketplace add bhuvangnk-devx/writing-documents
/plugin install writing-documents@writing-documents
```

Restart Claude Code. Type `/` and check that `write-document` and `review-document` are in the list.

**Other agents (Codex, Cursor, Gemini CLI and more)** with the `skills` command from [skills.sh](https://skills.sh). We tested Codex: it found and used write-document without being told (see `tests/RESULTS.md`). Cursor is not tested yet.

```bash
npx skills add bhuvangnk-devx/writing-documents
```

**By hand:** copy `skills/write-document/` and `skills/review-document/` into `~/.claude/skills/` (or the skills folder of your agent).

The scripts need Python 3 and nothing else.

### Make it the default for every document (optional)

The agent loads the skill when you ask for a document. To make sure it always does, add these lines to `~/.claude/CLAUDE.md` (Claude Code) or `AGENTS.md` (other agents):

```markdown
## Documents
Before you write or rewrite any document a person will read (report, proposal, estimate,
SOW, design doc, status update, client email, guide), load the write-document skill.
Before you review one, load the review-document skill.
```

## Use

Ask for a document. Give the source files and say who reads it.

```text
Write a proposal for the founder and the CTO of Northwind. Use the files in ./notes.
```

```text
Rewrite this status update for the client sponsor, who reads it on a phone.
```

Ask for a review. Say who reads the document and anything you know about them.

```text
Review this proposal before I send it. The founder decides and is careful with money.
```

You get a verdict for each reader, at most seven findings with a fix for each, and an AI summary test: which key facts an AI summary of your document drops.

## Personal style (optional)

The skill writes in plain company style by default. Nothing in it is personal to one writer.

If you want documents in your own style, say "build my writing style profile". The agent asks for 3 to 5 of your documents and saves a profile at `~/.claude/writing-style/PROFILE.md`. Only your own documents use it. A team or client style can live in `<project>/.claude/writing-style/PROFILE.md`. Details: `skills/write-document/references/PERSONAL-STYLE.md`.

## How write-document works

| Step | What the agent does |
|---|---|
| 1. Map the readers | For each reader: the job they do with the document, and the side they do not know (business or technical) |
| 2. Confirm the outline | Starts from the core headings of the template for the type (`TEMPLATES.md`: 30 consulting and IT services types, from proposal to handover). You keep, drop or change sections. Shows you the headings in order, with one line on what goes under each, and asks "Is this good enough for you?". Drafts only after you confirm. |
| 3. Follow the type's structure | Lists the must-keep facts. Keeps the type's section order. Leads with the point only in updates and emails. Offers an optional summary block. |
| 4. Give each reader their detail | Adds only the sections that answer a reader's question |
| 5. Draft for fast reading | Short paragraphs, headings that state the point, every key fact explicit |
| 6. Apply the truth rules | Takes facts from sources, keeps exact conditions, and checks counts and sums |
| 7. Cut | Removes what no reader needs. Keeps within the length limit for the type. |
| 8. Place the honesty text | Puts limits and assumptions where the right person sees them |
| 9. Write the cover message | Writes 2 to 4 lines that say which part is for whom |
| 10. Check and report | Runs the scan checks and the summary test, reads as each reader, then gives you a short report |

## How review-document works

| Step | What the agent does |
|---|---|
| 1. Build the reader model | For each reader: their job, the side they do not know, and any concern you state about them |
| 2. Reader pass | Reads as each reader, cold. Runs the AI summary pass. |
| 3. Truth and scan pass | Checks numbers and sums against the sources. Flags walls of text and vague words. |
| 4. Keep findings with proof | Drops style opinions, merges findings with one cause, and ranks the rest |
| 5. Report | A verdict for each reader, the findings, what to keep, what it assumed, what it checked, and the summary test result |

## Files

| File | Content |
|---|---|
| `skills/write-document/SKILL.md` | The 10 write steps and the truth rules |
| `skills/write-document/references/READ-FAST.md` | Openings, the optional summary block, scannable layout, summary survival, story order |
| `skills/write-document/references/TEMPLATES.md` | Index of the heading templates for 30 delivery document types, how to use them, and their sources |
| `skills/write-document/references/templates/` | The templates, one file for each phase: pre-sales, requirements, design, build and test, governance, closure. The agent reads only the file for its type. |
| `skills/write-document/references/TYPES.md` | Placement of the request, length limits and kinds for each document type |
| `skills/write-document/references/READERS.md` | Starting points for 7 common readers, with usual mindsets |
| `skills/write-document/references/PERSONAL-STYLE.md` | Optional: build a style profile from your own documents |
| `skills/write-document/scripts/style_profile.py` | Measures the style of sample documents |
| `skills/review-document/SKILL.md` | The reader model and the 5 review steps |
| `skills/review-document/references/READERS.md` | Starting points for 7 common readers |
| `skills/*/scripts/doc_check.py` | Word counts, the opening, long paragraphs and sentences, label headings, vague words, table totals, list counts, undefined terms |
| `skills/*/scripts/summary_test.py` | Lists candidate must-keep facts, prints the summary prompt, and checks which facts a summary kept |
| `tests/` | Sample documents, must-keep facts, the before and after test, and its results |

Each skill has its own copy of the scripts, so each skill works alone. Keep the copies the same.

## Test it yourself

`tests/README.md` explains how to run the before and after test on the sample documents. It uses `claude -p`.

## Status

The write tests used AI models as writers, summarizers and judges, on 3 sample documents (`tests/RESULTS.md`). No test with human readers is complete. Tell us what fails: open an issue.

## License

MIT
