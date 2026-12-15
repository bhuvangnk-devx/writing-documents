# writing-documents

An agent skill that writes a document each reader can use without help.

## The problem

You write a document for a client. The client finds it too long and does not read it. The client gives it to an AI model and reads the summary instead. Your document did not do its job.

This skill makes the agent write the document for its readers the first time:

- **Page 1 works alone.** It holds the main point, the proof, the main limit and the request. It is about 300 to 500 words.
- **Each reader gets their detail.** A manager reads page 1. An engineer gets a labelled technical section after it.
- **The agent invents nothing.** Facts come from your sources. The agent leaves out a missing amount or date and tells you.

## Install

```bash
npx skills add bhuvangnk-devx/writing-documents
```

The `skills` command installs the skill for Claude Code, Cursor, Codex and other agents. See [skills.sh](https://skills.sh).

To install by hand, copy `skills/writing-documents/` into `~/.claude/skills/`.

## Use

Ask your agent for a document. Give it the source files and say who reads the document.

```text
Write a proposal for the founder and the CTO of Northwind. Use the files in ./notes.
```

The agent loads the skill for a report, a proposal, an estimate, a statement of work, a requirements document, a design document, a case study or a guide.

## How it works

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

## Files

| File | Content |
|---|---|
| `skills/writing-documents/SKILL.md` | The 10 steps and the truth rules |
| `skills/writing-documents/references/READERS.md` | Starting points for 7 common readers |
| `skills/writing-documents/references/TYPES.md` | Defaults for each document type |
| `skills/writing-documents/references/PERSONAL-STYLE.md` | How to make a style profile from your own documents |
| `skills/writing-documents/scripts/style_profile.py` | Measures the style of sample documents |

## Status

This skill is new. The tests so far used AI models as writers and as judges, on 5 document cases. No test with human readers is complete. Tell us what fails: open an issue.

## License

MIT
