# writing-documents

Write docs people actually read. Review a doc before you send it.

**Watch: why this exists (70 s)**

[![Watch: why this exists (70 s)](assets/docs-loop-poster.png)](https://cdn.jsdelivr.net/gh/bhuvangnk-devx/writing-documents@726267f/assets/docs-loop-explainer.mp4)

## Start in 3 steps

### 1. Install

**Claude Code:**

```text
/plugin marketplace add bhuvangnk-devx/writing-documents
/plugin install writing-documents@writing-documents
```

Then restart Claude Code.

**Cursor, Codex and other agents:**

```bash
npx skills add bhuvangnk-devx/writing-documents
```

### 2. Check it works

In Claude Code, type `/`. You should see `write-document` and `review-document` in the list.

### 3. Use it

Just ask in plain words. You don't need a command. Always say who will read the doc.

**To write a doc:**

```text
Write a proposal for the founder and the CTO of Northwind. Use the files in ./notes.
```

**To review a doc:**

```text
Review this proposal before I send it. The founder decides and is careful with money.
```

## What happens next

| You asked for | What you get |
|---|---|
| A new doc or a rewrite | An outline and a word count first. Say yes, then it writes the doc. |
| A review | One verdict per reader, up to 7 problems with fixes, and a check of what an AI summary would lose. |

## Why this exists

We write verbose docs with AI. Readers paste them into AI to get a summary. The number, owner or date that mattered gets lost on the way. This skill puts the point first and keeps the key facts where a summary can't lose them.

## Details

### Make it the default for every document (optional)

Add these lines to `AGENTS.md` or `~/.claude/CLAUDE.md`:

```markdown
## Documents
Before you write or rewrite any document a person will read (report, proposal, estimate,
SOW, design doc, system design, status update, client email, guide), load write-document.
Before you review one, load review-document.
```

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
| 10. Check and report | Runs `doc_check.py --budget`, scan check, summary test, cold reader check, AI-pattern check, and a final budget gate |

## How review-document works

| Step | What the agent does |
|---|---|
| 1. Build the reader model | Records each reader's job, knowledge gap, and mindset |
| 2. Reader pass | Reads cold as each reader, and runs the AI summary pass |
| 3. Truth and scan pass | Runs `doc_check.py` and checks every number, date and condition against sources |
| 3b. AI-pattern pass | Checks the document against `AI-PATTERNS.md` and reports each pattern with the quoted line and a fix |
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
| `skills/write-document/references/AI-PATTERNS.md` | AI-writing patterns for the last check (banned words, filler phrases, binary contrasts, puffery, formatting slop), adapted from the no-ai-slop skill |
| `skills/write-document/references/PERSONAL-STYLE.md` | Optional workflow to build a personal or project writing style profile |
| `skills/write-document/scripts/style_profile.py` | Measures style metrics across sample documents |
| `skills/review-document/SKILL.md` | The 3-part reader model and 5 review steps |
| `skills/review-document/references/READERS.md` | Starting rows and mindsets for 7 common readers (synced) |
| `skills/review-document/references/AI-PATTERNS.md` | AI-writing patterns (synced) |
| `skills/*/scripts/doc_check.py` | Word counts and `--budget` gate, prose opening, em dashes, long paragraphs/sentences, label headings, vague words, table totals, list counts, undefined terms, AI-writing patterns (banned words, filler phrases, "not just", all-caps and zero-padded headings) |
| `skills/*/scripts/summary_test.py` | Extracts candidate must-keep facts, prints the summary prompt, and compares summaries |
| `tests/` | Four sample documents, must-keep facts, evaluation scripts, before/after comparison, and test results |

Each skill carries its own copy of `doc_check.py`, `summary_test.py`, `READERS.md` and `AI-PATTERNS.md` so either skill works standalone. Keep the copies identical.

## Test it yourself

`tests/README.md` explains how to run the two-turn rewrite and summary evaluation across the 4 sample documents.

## Status

Verified with AI models and script checks only (`claude -p` with Sonnet and Haiku, and `codex exec`); see `tests/RESULTS.md`. No test with human readers has been run. Open an issue when a case fails.

## License

MIT
