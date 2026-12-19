# writing-documents

One document skill for the whole team. It has two parts:

- **write-document** writes or rewrites a document so each reader gets the point in 30 seconds and finds the detail for their job.
- **review-document** reads a document cold as each of its readers, predicts what they do next, and reports ranked findings with proof.

## The problem

Teams write more documents now, and the documents get longer. Clients do not read walls of text. They skim, or they paste the file into an AI and ask "what was this doc about?". The summary keeps the general topic and blurs the details: the number, the owner, the date, the condition, the request.

These skills solve that problem from first principles:

- **Outline and word budget confirmed first.** Before drafting, the agent measures the source with `doc_check.py`, proposes a lean outline and a word budget, and asks "Is this good enough for you?". It drafts only after you confirm.
- **Flexible industry templates, never rigid checklists.** `TEMPLATES.md` indexes 30 consulting and IT delivery document types across pre-sales, requirements, design, build and test, governance, and closure. Each template marks 3 to 6 core headings as a starting point. Your own, your client's, or your company's template always wins. Each type keeps its standard order: a status update or email leads with the point and the request, while a design doc or proposal explains first and puts decisions at the end. A 2 to 3 line summary on top is optional: you decide.
- **Short, scannable, and stated once.** Every fact, target and caveat lives in one section instead of repeating across chapters. `doc_check.py` checks total and page-1 word counts against the confirmed budget, and flags filler openings, em dashes, paragraphs over 70 words, sentences or bullets over 30 words, label headings, vague words, wrong table sums, mismatched list counts, and undefined terms.
- **Zero invented facts.** Every number, date, owner and condition comes from your sources. Missing values stay open for you to fill.
- **What our tests show.** Across 4 verbose sample documents (status update, proposal, design doc, and 2,173-word system design workshop notes), every final rewrite was 21% to 63% shorter than its source, stayed at or under its confirmed word budget, kept page 1 under 170 words, and passed `doc_check.py` with zero issues. In open AI summaries of the three shorter documents, zero of 42 must-keep facts were dropped, while 3-bullet summaries and the 1,700-word system design still lost or blurred facts within 2-run smoke-test noise. Full numbers: `tests/RESULTS.md`.

## Install

Pick one method. Each takes about a minute.

**Claude Code (recommended):**

```text
/plugin marketplace add bhuvangnk-devx/writing-documents
/plugin install writing-documents@writing-documents
```

Restart Claude Code. Type `/` and check that `write-document` and `review-document` appear in the list.

**Other agents (Codex, Cursor, Gemini CLI and more)** with the `skills` CLI from [skills.sh](https://skills.sh). We verified Codex (`codex-cli 0.177.4`): it discovered `write-document`, measured the source, showed a clean outline with no em dashes, and wrote a 160-word status email within its 180-word budget (`tests/RESULTS.md`). Cursor was not tested end-to-end in CLI mode.

```bash
npx skills add bhuvangnk-devx/writing-documents
```

**By hand:** copy `skills/write-document/` and `skills/review-document/` into `~/.claude/skills/`, `.agents/skills/`, or the skills folder of your agent.

The scripts need Python 3 standard library only.

### Make it the default for every document (optional)

Add these lines to `AGENTS.md` or `~/.claude/CLAUDE.md`:

```markdown
## Documents
Before you write or rewrite any document a person will read (report, proposal, estimate,
SOW, design doc, system design, status update, client email, guide), load write-document.
Before you review one, load review-document.
```

## Use

Ask for a document. Give the source files and name the readers.

```text
Write a proposal for the founder and the CTO of Northwind. Use the files in ./notes.
```

```text
Rewrite this status update for the client sponsor, who reads it on a phone.
```

Ask for a review. Name the readers and any concern they have.

```text
Review this proposal before I send it. The founder decides and is careful with money.
```

You get a one-line verdict per reader, at most seven ranked findings with concrete fixes, and an AI summary check showing which key facts a cold summary drops or blurs.

## Personal style (optional)

By default, the skill writes in plain company style.

To write in your own style, say "build my writing style profile". The agent measures 3 to 5 of your documents and saves a profile at `~/.writing-style/PROFILE.md` (it also reads `~/.claude/writing-style/PROFILE.md`). A team or client profile can live in `<project>/.writing-style/PROFILE.md` (or `<project>/.claude/writing-style/PROFILE.md`). Details: `skills/write-document/references/PERSONAL-STYLE.md`.

## How write-document works

| Step | What the agent does |
|---|---|
| 1. Map readers and measure source | Maps each reader's job, knowledge gap and mindset, and measures source words with `doc_check.py` |
| 2. Confirm outline and budget | Proposes a lean outline from the type's flexible template and a measured word budget, asks "Is this good enough for you?", and waits |
| 3. Follow the type's structure | Keeps the type's standard order, leads with the ask only in updates and emails, and states each fact once |
| 4. Give each reader their detail | Includes only sections that answer a reader's question, and labels technical detail |
| 5. Draft in plain language | Writes short paragraphs and sentences, defines unfamiliar terms once, and uses no em dashes |
| 6. Apply the truth rules | Uses only source facts, keeps exact conditions, and leaves missing values open |
| 7. Cut to budget | Removes repetition and filler so the draft stays at or under the confirmed budget |
| 8. Place honesty text | Puts caveats beside claims, open decisions in Open questions, and author notes in the reply |
| 9. Write cover message | Gives 2 to 4 lines in the reply stating the action, date, and which section is for whom |
| 10. Check and report | Runs `doc_check.py --budget`, scan check, summary test, cold reader check, and a final budget gate |

## How review-document works

| Step | What the agent does |
|---|---|
| 1. Build the reader model | Records each reader's job, knowledge gap, and mindset |
| 2. Reader pass | Reads cold as each reader, and runs the AI summary pass |
| 3. Truth and scan pass | Runs `doc_check.py` and checks every number, date and condition against sources |
| 4. Keep findings with proof | Drops style opinions, merges shared causes, and ranks findings by reader impact |
| 5. Report | Gives one verdict per reader, at most 7 findings with fixes, what to keep, and summary survival |

## Files

| File | Content |
|---|---|
| `skills/write-document/SKILL.md` | The 10 write steps and truth rules |
| `skills/write-document/references/READ-FAST.md` | Openings, optional summary block, scannable layout, summary survival, story order |
| `skills/write-document/references/TEMPLATES.md` | Index of flexible heading templates for 30 delivery document types, with sources |
| `skills/write-document/references/templates/` | Phase template files: pre-sales, requirements, design, build-and-test, governance, closure-and-guides |
| `skills/write-document/references/TYPES.md` | Request placement, length ceilings, and document kinds |
| `skills/write-document/references/READERS.md` | Starting rows and mindsets for 7 common readers |
| `skills/write-document/references/PERSONAL-STYLE.md` | Optional workflow to build a personal or project writing style profile |
| `skills/write-document/scripts/style_profile.py` | Measures style metrics across sample documents |
| `skills/review-document/SKILL.md` | The 3-part reader model and 5 review steps |
| `skills/review-document/references/READERS.md` | Starting rows and mindsets for 7 common readers (synced) |
| `skills/*/scripts/doc_check.py` | Word counts and `--budget` gate, prose opening, em dashes, long paragraphs/sentences, label headings, vague words, table totals, list counts, undefined terms |
| `skills/*/scripts/summary_test.py` | Extracts candidate must-keep facts, prints the summary prompt, and compares summaries |
| `tests/` | Four sample documents, must-keep facts, evaluation scripts, before/after comparison, and test results |

Each skill carries its own copy of `doc_check.py`, `summary_test.py` and `READERS.md` so either skill works standalone. Keep the copies identical.

## Test it yourself

`tests/README.md` explains how to run the two-turn rewrite and summary evaluation across the 4 sample documents.

## Status

Verified with AI writers, summarizers and judges on 4 sample documents in Claude Code (`claude -p`) and a two-turn sanity check in Codex (`codex exec`); see `tests/RESULTS.md`. Human reader testing is not yet complete. Open an issue when a case fails.

## License

MIT
