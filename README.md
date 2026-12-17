# writing-documents

An agent plugin with two skills. **write-document** writes a document that each reader can use without help. **review-document** reads a document as each of its readers and tells you what they will do with it.

## The problem

You write a document for a client. The client finds it too long and does not read it. The client gives it to an AI model and reads the summary instead. Your document did not do its job.

This skill makes the agent write the document for its readers the first time:

- **Page 1 works alone.** It holds the main point, the proof, the main limit and the request. It is about 300 to 500 words.
- **Each reader gets their detail.** A manager reads page 1. An engineer gets a labelled technical section after it.
- **The agent invents nothing.** Facts come from your sources. The agent leaves out a missing amount or date and tells you.

Everybody also wants to check a document before they send it. A general review gives style opinions. This review starts from the readers:

- **It models each reader.** Their job with the document, what they do not know, and (when writing) their mindset: what they care about and what makes them say no.
- **It reads the document as each reader, cold.** It does not use what the author meant.
- **It reports only findings with proof.** Each finding names the reader, the exact text, and what that reader does as a result. Findings are ranked: blocks the reader, loses the reader, or slows the reader.

Both skills use the same reader model.

## Install

**Claude Code plugin:**

```text
/plugin marketplace add bhuvangnk-devx/writing-documents
/plugin install writing-documents@writing-documents
```

**Other agents (Cursor, Codex and more)** with the `skills` command from [skills.sh](https://skills.sh):

```bash
npx skills add bhuvangnk-devx/writing-documents
```

To install by hand, copy `skills/write-document/` and `skills/review-document/` into `~/.claude/skills/`.

## Use

Ask your agent for a document. Give it the source files and say who reads the document.

```text
Write a proposal for the founder and the CTO of Northwind. Use the files in ./notes.
```

The agent loads write-document for a report, a proposal, an estimate, a statement of work, a requirements document, a design document, a case study or a guide.

Ask for a review. Say who reads the document and anything you know about them.

```text
Review this proposal before I send it. The founder decides and is careful with money. Their CTO also reads it.
```

The agent loads review-document. You get a verdict for each reader, at most seven findings with a fix for each, what to keep, and what the agent assumed.

## How write-document works

| Step | What the agent does |
|---|---|
| 1. Map the readers | For each reader: the job they do with the document, and the side they do not know (business or technical) |
| 2. Choose the depth | Asks you one question at most, and only when the depth is a real choice |
| 3. Write the short version | States the main point in 120 words or fewer, before the full draft |
| 4. Give each reader their detail | Adds only the sections that answer a reader's question |
| 5. Draft in plain language | Uses short sentences, specific words and defined terms |
| 6. Apply the truth rules | Takes facts from sources, keeps exact conditions, and checks counts and sums |
| 7. Cut | Removes what no reader needs |
| 8. Place the honesty text | Puts limits and assumptions where the right person sees them |
| 9. Write the cover message | Writes 2 to 4 lines that say which part is for whom |
| 10. Check and report | Checks page 1 and each reader, then gives you a short report |

## How review-document works

| Step | What the agent does |
|---|---|
| 1. Build the reader model | For each reader: their job, the side they do not know, and any concern you state about them |
| 2. Reader pass | Reads the document as each reader, cold, one at a time (a separate subagent for each reader when possible) |
| 3. Truth pass | Checks numbers, conditions and sums against the sources, and finds contradictions |
| 4. Keep findings with proof | Drops style opinions, merges findings with one cause, and ranks the rest |
| 5. Report | Gives a verdict for each reader, the findings, what to keep, what it assumed and what it checked |

## Files

| File | Content |
|---|---|
| `.claude-plugin/plugin.json` | The plugin manifest |
| `.claude-plugin/marketplace.json` | Lets Claude Code install the plugin from this repository |
| `skills/write-document/SKILL.md` | The 10 write steps and the truth rules |
| `skills/write-document/references/TYPES.md` | Defaults for each document type |
| `skills/write-document/references/PERSONAL-STYLE.md` | How to make a style profile from your own documents |
| `skills/write-document/scripts/style_profile.py` | Measures the style of sample documents |
| `skills/*/scripts/doc_check.py` | Page-1 and total word counts, table totals, list counts, undefined terms (one copy in each skill) |
| `skills/review-document/SKILL.md` | The reader model and the 5 review steps |
| `skills/*/references/READERS.md` | Starting points for 7 common readers (write-document's copy also has usual mindsets) (one copy in each skill, so each skill works alone) |

## Status

These skills are new. The write tests used AI models as writers and as judges, on 5 document cases. The review skill has one test run on one document. No test with human readers is complete. Tell us what fails: open an issue.

## License

MIT
