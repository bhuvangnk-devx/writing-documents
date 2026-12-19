# AI-writing patterns

Pattern list adapted from the no-ai-slop skill.

Use this list as the last check on a document. Each pattern makes a reader skim or trust the text less. For each hit, quote the line, name the pattern, and give the plain fix.

These skills serve the reader, not the writer's voice. Fix a pattern even when it sounds like the author.

## Our rules win

Where a pattern here conflicts with a rule in SKILL.md, the template or the user's instructions, follow that rule.

- **Structure stays.** Template headings, standard section names, tables for 3 or more numbers, and required lists are not formatting slop.
- **Em dashes: none.** Our rule bans them in every document. The source allows 1 or 2 in long text; we do not.
- **Required numbers stay.** Numbered steps, requirement IDs and ranked items are load-bearing, not index marks.
- **Quoted text stays.** Do not change a quote, a contract term or a source title.
- **Truth rules win.** When you cut puffery or a weasel phrase, do not invent a fact or a source to replace it. Ask the user.

## Words to cut

**Banned words:** delve, foster, leverage, utilize, facilitate, empower, streamline, robust, cutting-edge, paradigm shift, game changer, this is huge, this changes everything, tapestry, realm, beacon, multifaceted, meticulous, intricate, paramount, transformative, elevate, embark, supercharge, harness, ever-evolving. Use the plain word ("use", "help", "strong") or a fact.

**Empty adverbs:** just, literally, honestly, simply, actually, truly, fundamentally, importantly, crucially, inherently, inevitably. Cut each one that adds no meaning.

**Filler phrases:** it's worth noting, it's important to note, at the end of the day, when it comes to, at its core, in today's world, in the age of, in the world of, the reality is, the truth is, in terms of, with regard to, in order to, going forward, in this article, let's dive in. Cut them and start with the point.

## Patterns to cut

| Pattern | Example | Fix |
|---|---|---|
| Binary contrast | "This is not X. It's Y." / "It's not just X but Y." | State Y: "The eval matters more than the model." |
| Matched pair | "Tests tell you what broke. Logs tell you why." | Keep the half with new information, or join both in one plain sentence. |
| Negative listing | "Not a X. Not a Y. A Z." | Say Z. |
| Throat-clearing opener | "Here's the thing", "Let me be clear", "The uncomfortable truth is" | Cut it and state the point. |
| Faux-insight setup | "What most people get wrong", "Here's what nobody tells you" | Cut the setup. Let the claim stand alone. |
| Rhetorical setup | "What if I told you...", "Think about it:", "Plot twist:", a question the text then answers | Make the point directly. |
| Colon reveal | "The best part: it learns." | Write a plain sentence. Use colons for lists, labels and quotes. |
| Superficial analysis | "..., highlighting the team's commitment to quality" | Cut the `-ing` clause, or state the real result. |
| Importance puffery | "marks a pivotal moment", "plays a vital role", "stands as a testament" | State the fact: "It is the company's first paid product." |
| Weasel attribution | "Experts agree", "studies show", "widely regarded as" | Name the source, or cut the claim. If there is no source, ask the user. |
| Fake-strong verb | "serves as a centralized hub" | Use "is" or "has", or say what it does. |
| Synonym cycling | "The agent... The assistant... The tool..." for one thing | Use one term every time. |
| Dramatic fragments | "X. And Y. And Z." / "That's it. That's the whole thing." | Write complete sentences. |
| Fake-profound kicker | A short mic-drop last line or aphorism: "That's your job. Lock it in." | Delete it. End on the last concrete point or the next action. |
| Summary-recap ending | "In conclusion", "Ultimately", "Overall", or a last paragraph that repeats the text | End on the last concrete point, the request or the next action. Keep a summary section only when the template has one. |
| Robotic symmetry | Every paragraph or bullet has the same shape and length; stacked punchy fragments | Vary the shape where it helps the point. |

## Formatting to cut

| Pattern | Example | Fix |
|---|---|---|
| Formatting slop | Emoji in headings, bold mid-sentence for emphasis, a heading over a two-sentence section, bullets for two short ideas | Let the content set the format. Template headings and required tables stay (see "Our rules win"). |
| All-caps label | `KEY FINDINGS`, `THE OPPORTUNITY` as a heading, eyebrow or slide label | Use sentence case. Keep caps only for abbreviations or a design system that already uses them. |
| Numbered index mark | `01`, `02`, `03` in front of headings for decoration | Use a plain heading. Keep numbers that readers refer to (steps, IDs, ranks). |
| Em dash | `—` anywhere | Use a colon, comma, parentheses or a period. |

## What `doc_check.py` flags

`doc_check.py` flags some patterns as candidates: banned words and filler phrases, "not just" and "not only" contrasts, em dashes, all-caps headings and zero-padded heading numbers. Check the rest of this list by reading. Ignore a hit inside a quote or a source title.
