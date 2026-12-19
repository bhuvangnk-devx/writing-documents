# AI-writing patterns

Pattern list adapted from the no-ai-slop skill.

This check changes words inside sentences only, and may split a long sentence. It never changes headings, section order, tables, lists, bold labels, the opening or summary block, length, or any fact, number, date, owner or caveat. If a fix would change any of those, skip it.

Use this list as the last check on a document. Each pattern makes a reader skim or trust the text less. For each hit, quote the line, name the pattern, and give the plain fix.

## Our rules win

Where a pattern here conflicts with a rule in SKILL.md, the template or the user's instructions, follow that rule.

- **Quoted text stays.** Do not change a quote, a contract term or a source title.
- **Truth rules win.** When you cut puffery or a weasel phrase, do not invent a fact or a source to replace it. Ask the user.

## Sentence style (from ASD-STE100)

- One idea per sentence, about 20 words at most. Split a sentence that joins two facts with "and", "which" or an `-ing` clause.
- Full sentences with a subject and a verb. Write "we" for us and "you" or the client's name for them. Not label fragments such as "Manual bottleneck: agents reply by hand".
- Active voice, simple tenses and verbs, not nouns made from verbs: "Kaya pays Meta directly", not "payment is made directly by Kaya".
- Common words ("uses", not "is powered by"), and instructions as commands ("Sign by 15 January").
- No hedges such as "provided that" or "subject to". State a condition once: "If X, then Y."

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
| Colon reveal | "The best part: it learns." | Write a plain sentence. Bold labels like "**Schedule risk:**" and "Owner:" are fine. Flag only a colon used as a punchline inside a sentence. |
| Superficial analysis | "..., highlighting the team's commitment to quality" | Cut the `-ing` clause, or state the real result. |
| Importance puffery | "marks a pivotal moment", "plays a vital role", "stands as a testament" | State the fact: "It is the company's first paid product." |
| Weasel attribution | "Experts agree", "studies show", "widely regarded as" | Name the source, or cut the claim. If there is no source, ask the user. |
| Fake-strong verb | "serves as a centralized hub" | Use "is" or "has", or say what it does. |
| Synonym cycling | "The agent... The assistant... The tool..." for one thing | Use one term every time. |
| Dramatic fragments | "X. And Y. And Z." / "That's it. That's the whole thing." | Write complete sentences. |
| Empty lead-in | "Delivery runs across four phases from kickoff to production:" before a table | Cut it when the heading already says what follows. |
| Fake-profound kicker | A short mic-drop last line or aphorism: "That's your job. Lock it in." | Delete it. End on the last concrete point or the next action. |

## What `doc_check.py` flags

`doc_check.py` flags some patterns as candidates: banned words, filler phrases, "not just" and "not only" contrasts, and sentences over 25 words. Check the rest of this list by reading. Ignore a hit inside a quote or a source title.
