# AI-writing patterns

Pattern list adapted from the no-ai-slop skill.

This check changes words inside sentences only, and may split a long sentence. It never changes headings, section order, tables, lists, bold labels, the opening or summary block, length, or any fact, number, date, owner or caveat. Skip any fix that would.

Use this list as the last check. Each pattern makes a reader skim or trust the text less. For each hit, quote the line, name the pattern and give the plain fix.

## Our rules win

When a pattern conflicts with SKILL.md, the template or the user's instructions, follow those.

- **Quoted text stays.** Do not change a quote, a contract term or a source title.
- **Truth rules win.** When you cut puffery or a weasel phrase, do not invent a fact or source. Ask the user.

## Sentence style (from ASD-STE100)

- One idea per sentence, about 20 words at most. Keep a join that gives a reason or result ("so", "because", "if ... then"); split facts that do not depend on each other.
- Full sentences with a subject and a verb: "we" for us, "you" or the client's name for them. A bold label before a full sentence is fine; reword only a fragment after it ("**Risk:** vendor delay" becomes "**Risk:** the vendor can be 2 weeks late").
- Active voice, simple tenses, verbs not nouns ("we sign", not "signing"). Give each percentage its base: "40% of tickets", not "40%".
- Common words ("uses", not "is powered by"); instructions as commands ("Approve by 3 March").
- No hedges ("where possible", "subject to"). State a condition once: "If X, then Y."
- State a risk's size where you first mention it (how long, how much, what moves), not in a later section.

## Words to cut

**Banned words:** delve, foster, leverage, utilize, facilitate, empower, streamline, robust, cutting-edge, paradigm shift, game changer, this is huge, this changes everything, tapestry, realm, beacon, multifaceted, meticulous, intricate, paramount, transformative, elevate, embark, supercharge, harness, ever-evolving. Use the plain word ("use", "help", "strong") or a fact.

**Empty adverbs:** just, literally, honestly, simply, actually, truly, fundamentally, importantly, crucially, inherently, inevitably. Cut each one that adds no meaning.

**Filler phrases:** it's worth noting, it's important to note, at the end of the day, when it comes to, at its core, in today's world, in the age of, in the world of, the reality is, the truth is, in terms of, with regard to, in order to, going forward, in this article, let's dive in. Cut them and start with the point.

## Patterns to cut

| Pattern | Example | Fix |
|---|---|---|
| Binary contrast | "This is not X. It's Y." / "It's not just X but Y." | State Y: "The eval matters more than the model." |
| Matched pair | "Tests tell you what broke. Logs tell you why." | Keep the half with new information, or join both plainly. |
| Negative listing | "Not a X. Not a Y. A Z." | Say Z. |
| Throat-clearing opener | "Here's the thing", "Let me be clear" | Cut it and state the point. |
| Faux-insight setup | "What most people get wrong", "Here's what nobody tells you" | Cut the setup. |
| Rhetorical setup | "What if I told you...", "Think about it:", "Plot twist:", a question the text then answers | Make the point directly. |
| Colon reveal | "The best part: it learns." | Write a plain sentence. Bold labels such as "**Owner:**" are fine; flag only a punchline colon inside a sentence. |
| Superficial analysis | "..., highlighting the team's commitment to quality" | Cut the `-ing` clause, or state the real result. |
| Importance puffery | "marks a pivotal moment", "plays a vital role", "stands as a testament" | State the fact: "It is the company's first paid product." |
| Weasel attribution | "Experts agree", "studies show", "widely regarded as" | Name the source. If there is none, ask the user or cut the claim. |
| Fake-strong verb | "serves as a centralized hub" | Use "is" or "has", or say what it does. |
| Synonym cycling | "The agent... The assistant... The tool..." for one thing | Use one term every time. |
| Dramatic fragments | "X. And Y. And Z." / "That's it. That's the whole thing." | Write complete sentences. |
| Empty lead-in or count | "The system has four parts:" before every list | Cut it if the heading says what follows. Count only when the reader needs the number. |
| Fake-profound kicker | A short mic-drop last line or aphorism: "That's your job. Lock it in." | Delete it. End on the last point or the next action. |

## What `doc_check.py` flags

`doc_check.py` flags candidates: banned words, filler phrases, "not just" and "not only" contrasts, and sentences over 25 words. Check the rest by reading. Ignore hits inside a quote or source title.
