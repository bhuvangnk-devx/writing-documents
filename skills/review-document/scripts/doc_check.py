#!/usr/bin/env python3
"""Mechanical checks for a Markdown document.

Usage: python3 doc_check.py <file.md> [--budget <words>] [--page1 <words>]

Reports:
  - total words against an optional word budget, and page-1 words (text before
    the second "## " heading), with reading time at 200 words a minute
  - the opening (first two prose lines), and filler openings
  - em dashes ("—")
  - long paragraphs (over 70 words) and long sentences or bullets (over 30 words)
  - label headings ("Challenges and risks", "About us") that state no point
  - vague words that an AI summary drops or blurs ("soon", "significant")
  - table "Total" rows whose number does not match the rows above
  - "N items:" style counts that do not match the list that follows
  - acronyms and metric names used without a definition in the document
  - AI-writing patterns (references/AI-PATTERNS.md): banned words and filler
    phrases, "not just" / "not only" contrasts, all-caps headings, and
    zero-padded heading numbers ("01", "02")
The script finds candidates. A person or the model decides what to fix.
"""
import argparse
import re
import sys

WPM = 200
NUM_WORDS = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
             "eight": 8, "nine": 9, "ten": 10}
COMMON = {
    "AI", "API", "PDF", "URL", "HTTP", "HTTPS", "TLS", "SSL", "SQL", "JSON",
    "XML", "CSV", "HTML", "CSS", "REST", "SDK", "CLI", "SSH", "DNS", "SHA",
    "AES", "SMS", "QR", "USD", "IDR", "INR", "SGD", "EUR", "GBP", "AUD", "JPY",
    "MYR", "OK", "FAQ", "CEO", "CTO", "CFO", "COO", "CIO", "CISO", "VP", "HR",
    "IT", "UI", "UX", "OS", "VM", "DB", "QA", "UAT", "IAM", "SLA", "SME", "PR",
    "ID", "IDS", "TODO", "N/A",
    "Q1", "Q2", "Q3", "Q4", "US", "UK", "EU", "PM", "AM", "UTC", "GMT", "WIB",
    "WITA", "WIT", "SGT", "IST", "README",
}

FILLER_OPEN = re.compile(
    r"\b(i hope|hope (you|everyone)|i wanted to|we wanted to|as you (may )?(recall|know)|"
    r"this document (describes|outlines|presents)|in today'?s|we are (delighted|pleased|excited)|"
    r"is delighted|thank you for|quick update|just a quick)\b", re.I)
# Headings that name a topic but state no point. Standard section names from the
# templates (Summary, Background, Next steps, Risks, Findings, Requirements, ...) are
# not listed: readers look for them by name.
LABELS = {"challenges", "challenges and risks", "about us", "why us", "details", "discussion",
          "updates", "update", "investment", "our proposed solution", "approach and timeline",
          "understanding your needs", "proposed design", "notes", "misc", "other", "general",
          "thoughts", "miscellaneous", "information"}
VAGUE = re.compile(
    r"\b(soon|shortly|asap|in the coming (days|weeks|months)|in due course|going forward|"
    r"significant(ly)?|a number of|various|some (issues|options|concerns|challenges)|"
    r"as discussed|as mentioned|the above|leverage|transformative|seamless|cutting-edge|"
    r"world-class|best-in-class|robust|synerg\w*|journey|comprehensive|really|very)\b", re.I)

# From references/AI-PATTERNS.md. Words already in VAGUE (leverage, robust,
# cutting-edge, transformative, going forward) are not repeated here.
AI_WORDS = re.compile(
    r"\b(delv(e|es|ed|ing)|foster(s|ed|ing)?|utili[sz](e|es|ed|ing)|facilitat(e|es|ed|ing)|"
    r"empower(s|ed|ing)?|streamlin(e|es|ed|ing)|paradigm shift|game[- ]changer|"
    r"this is huge|this changes everything|tapestry|realm|beacon|multifaceted|meticulous(ly)?|"
    r"intricate|paramount|elevat(e|es|ed|ing)|embark(s|ed|ing)?|supercharg(e|es|ed|ing)|"
    r"harness(es|ed|ing)?|ever-evolving|it'?s worth noting|it'?s important to note|"
    r"at the end of the day|when it comes to|at its core|in today'?s world|in the age of|"
    r"in the world of|the reality is|the truth is|in terms of|with regard to|in order to|"
    r"in this article|let'?s dive in|in conclusion)\b", re.I)
AI_CONTRAST = re.compile(r"\bnot (just|only|merely|simply)\b", re.I)


def words(text):
    return len(re.findall(r"[A-Za-z0-9][\w'’.,$%-]*", text))


def strip_code(text):
    return re.sub(r"```.*?```", "", text, flags=re.S)


def page_one(text):
    heads = [m.start() for m in re.finditer(r"^## ", text, flags=re.M)]
    return text[: heads[1]] if len(heads) >= 2 else text


NUM = r"-?\d+(?:\.\d+)?"


def to_range(cell):
    """'120,000' -> (120000, 120000); '10-12', '120,000 - 140,000', '3 to 5' -> (lo, hi).
    Returns None for an empty cell or a dash, and False for text that is not a number."""
    c = re.sub(r"\([^)]*\)", "", cell)
    c = re.sub(r"(?<=\d),(?=\d{3})", "", c)
    c = re.sub(r"[^\d.\s\-–—to]", "", c).strip().replace("–", "-").replace("—", "-")
    if c in ("", "-", "."):
        return None
    m = re.fullmatch(rf"({NUM})\s*(?:-|to)\s*({NUM})", c)
    if m:
        return float(m.group(1)), float(m.group(2))
    m = re.fullmatch(NUM, c)
    return (float(m.group(0)),) * 2 if m else False


def check_tables(lines):
    issues = []
    i = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|"):
            block = []
            start = i
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                block.append(lines[i])
                i += 1
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in block]
            rows = [r for r in rows if not all(re.fullmatch(r":?-+:?", c or "-") for c in r)]
            body = rows[1:]
            for k, row in enumerate(body):
                if row and re.search(r"\btotal\b", row[0], re.I):
                    above = body[:k]
                    for col in range(1, len(row)):
                        t = to_range(row[col])
                        vals = [to_range(r[col]) for r in above if col < len(r)]
                        if not t or False in vals:
                            continue
                        vals = [v for v in vals if v]
                        # A timeline column (weeks 1-4, 5-8, 9-12): each range starts at or after the
                        # previous end. Its total is the last end, the span, or first start to last end.
                        timeline = len(vals) >= 2 and all(v[0] < v[1] for v in vals) and all(
                            b[0] >= a[1] for a, b in zip(vals, vals[1:]))
                        if timeline and t in ((vals[-1][1],) * 2, (vals[-1][1] - vals[0][0] + 1,) * 2,
                                              (vals[0][0], vals[-1][1])):
                            continue
                        if timeline:
                            issues.append(f"line {start + 1}: table total {row[col]} in column {col + 1}, the rows above run from {vals[0][0]:g} to {vals[-1][1]:g}")
                            continue
                        lo, hi = sum(v[0] for v in vals), sum(v[1] for v in vals)
                        off = lambda a, b: abs(a - b) > 0.01 * max(1, abs(b))
                        single_in_range = t[0] == t[1] and lo - 0.01 * abs(lo) <= t[0] <= hi + 0.01 * abs(hi)
                        if len(vals) >= 2 and not single_in_range and (off(lo, t[0]) or off(hi, t[1])):
                            got = f"{lo:g}" if lo == hi else f"{lo:g} to {hi:g}"
                            issues.append(f"line {start + 1}: table total {row[col]} in column {col + 1}, rows above sum to {got}")
        else:
            i += 1
    return issues


def check_counts(lines):
    issues = []
    pat = re.compile(r"\b(two|three|four|five|six|seven|eight|nine|ten|\d+)\s+([a-z]+s)\b[^.]*:\s*$", re.I)
    for n, line in enumerate(lines):
        m = pat.search(line)
        if not m:
            continue
        want = m.group(1).lower()
        want = NUM_WORDS.get(want, int(want) if want.isdigit() else 0)
        got = 0
        for nxt in lines[n + 1:]:
            if re.match(r"^\s*([-*]|\d+[.)])\s+", nxt):
                if not re.match(r"^\s{2,}", nxt):
                    got += 1
            elif nxt.strip() == "" and got == 0:
                continue
            else:
                break
        if got and got != want:
            issues.append(f"line {n + 1}: says {m.group(1)} {m.group(2)}, list has {got}")
    return issues


def glossary_first_cells(lines):
    """Return text from the term column of glossary or definition tables."""
    cells = []
    in_glossary_sec = False
    i = 0
    while i < len(lines):
        line = lines[i]
        if re.match(r"^#+\s+", line):
            in_glossary_sec = bool(re.search(r"\b(glossary|definitions?|terms|abbreviations?|acronyms?)\b", line, re.I))
            i += 1
        elif line.lstrip().startswith("|"):
            block = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                block.append(lines[i])
                i += 1
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in block]
            rows = [r for r in rows if not all(re.fullmatch(r":?-+:?", c or "-") for c in r)]
            if not rows:
                continue
            head0 = rows[0][0] if rows[0] else ""
            is_term_table = in_glossary_sec or (
                len(rows[0]) == 2 and bool(re.fullmatch(r"\**(term|terms|acronym|abbreviation)s?\**", head0, re.I))
            )
            if is_term_table:
                for r in rows[1:]:
                    if r:
                        cells.append(r[0])
        else:
            i += 1
    return "\n".join(cells)


def check_terms(text, lines):
    found = {}
    body_found = {}
    for m in re.finditer(r"\b([A-Z][A-Z0-9]{1,}|p\d{2})s?\b", text):
        t = m.group(1)
        if t in COMMON or t.isdigit() or re.fullmatch(r"[A-Z]{1,2}-?\d+", t):
            continue  # skip IDs such as A1, D0, T4, R-12
        pos = m.start()
        found.setdefault(t, pos)
        line_start = text.rfind("\n", 0, pos) + 1
        line_end = text.find("\n", pos)
        cur_line = text[line_start: len(text) if line_end == -1 else line_end]
        if not cur_line.lstrip().startswith("#"):
            body_found.setdefault(t, pos)
    g_cells = glossary_first_cells(lines)
    issues = []
    for t, pos in sorted(found.items(), key=lambda x: x[1]):
        e = re.escape(t)
        positions = {pos}
        if t in body_found:
            positions.add(body_found[t])
        near = any(
            re.search(r"\b" + e + r"s?\s*(\(|:|—|–| - | is | means | stands for )",
                      text[max(0, p - 120): p + len(t) + 320])
            for p in positions
        )
        defined = (
            near
            or re.search(r"\(\s*" + e + r"s?\s*\)", text)
            or re.search(r"\(\s*" + e + r"s?\s+(?:means|is|stands for)\b", text)
            or re.search(r"\b" + e + r"s?(?:\s+[A-Za-z][a-z-]*){0,2}\s*\([^)\n]{4,100}\)", text)
            or re.search(r"\b" + e + r"\s+\d+(?:[/.-]\d+)+", text)
            or re.search(r"^\s*\|\s*\**" + e + r"s?\**\s*(\(|\|)", text, flags=re.M)
            or re.search(r"\*\*" + e + r"s?\*\*\s*[(:—–-]", text)
            or re.search(r"\b" + e + r"s?\b", g_cells)
        )
        if not defined:
            line = text.count("\n", 0, pos) + 1
            issues.append(f"line {line}: {t}")
    return issues


def prose_lines(lines):
    """Paragraphs: runs of non-blank lines that are not headings, tables, lists or quotes."""
    paras, cur, start = [], [], 0
    for n, line in enumerate(lines + [""]):
        plain = line.strip() and not re.match(r"^\s*(#|\||[-*]\s|\d+[.)]\s|>|---+\s*$)", line)
        if plain:
            if not cur:
                start = n
            cur.append(line.strip())
        elif cur:
            paras.append((start + 1, " ".join(cur)))
            cur = []
    return paras


def check_scan(text, lines):
    out = {}
    body = [l for l in lines if l.strip()
            and not re.match(r"^\s*(#|\||---+\s*$)", l)
            and not re.match(r"^\s*\**(to|from|date|cc|subject|for)\**\s*:", l, re.I)]
    first = " ".join(body[:2])
    out["first"] = first[:300]
    out["filler"] = [f"line {n + 1}: {m.group(0)}" for n, l in enumerate(lines[:12])
                     for m in [FILLER_OPEN.search(l)] if m]
    out["em_dashes"] = [f"line {n + 1}: {l.strip()[:80]}" for n, l in enumerate(lines) if "—" in l]
    paras = prose_lines(lines)
    out["long_paras"] = [f"line {n}: {words(p)} words" for n, p in paras if words(p) > 70]
    sents = []
    for n, p in paras:
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", p):
            if words(s) > 30:
                sents.append(f"line {n}: {words(s)} words: {s[:70]}...")
    for n, l in enumerate(lines):
        m = re.match(r"^\s*[-*]\s+(.*)", l)
        if m and words(m.group(1)) > 30:
            sents.append(f"line {n + 1}: {words(m.group(1))} words (bullet): {m.group(1)[:70]}...")
    out["long_sents"] = sents
    heads = [(n + 1, re.sub(r"^#+\s*(\d+[.)]?\s*)?", "", l).strip().rstrip(":"))
             for n, l in enumerate(lines) if re.match(r"^#{2,4}\s", l)]
    out["labels"] = [f"line {n}: {h}" for n, h in heads if h.lower() in LABELS]
    out["n_heads"] = len(heads)
    vague = {}
    for n, l in enumerate(lines):
        for m in VAGUE.finditer(l):
            vague.setdefault(m.group(0).lower(), []).append(n + 1)
    out["vague"] = [f"{w} (line {', '.join(map(str, ns[:5]))})" for w, ns in vague.items()]
    ai = {}
    for n, l in enumerate(lines):
        for m in list(AI_WORDS.finditer(l)) + list(AI_CONTRAST.finditer(l)):
            ai.setdefault(m.group(0).lower(), []).append(n + 1)
    for n, l in enumerate(lines):
        m = re.match(r"^#{1,6}\s+(.*)", l)
        if not m:
            continue
        h = m.group(1).strip()
        letters = re.sub(r"[^A-Za-z]", "", h)
        if len(letters) >= 4 and letters.isupper() and len(h.split()) >= 2:
            ai.setdefault("all-caps heading", []).append(n + 1)
        if re.match(r"0\d\b", h):
            ai.setdefault("zero-padded heading number", []).append(n + 1)
    out["ai"] = [f"{w} (line {', '.join(map(str, ns[:5]))})" for w, ns in ai.items()]
    return out


def main():
    ap = argparse.ArgumentParser(description="Mechanical checks for a Markdown document.")
    ap.add_argument("file", help="Markdown file to check")
    ap.add_argument("--budget", type=int, default=None, help="Confirmed total word budget")
    ap.add_argument("--page1", type=int, default=400, help="Page-1 word ceiling (default: 400)")
    args = ap.parse_args()

    raw = open(args.file, encoding="utf-8").read()
    text = strip_code(raw)
    lines = text.splitlines()
    total, p1 = words(text), words(page_one(text))
    budget_note = ""
    if args.budget is not None:
        if total > args.budget:
            budget_note = f" | budget: {args.budget}  <- OVER BUDGET by {total - args.budget} words"
        else:
            budget_note = f" | budget: {args.budget} (within budget)"
    print(f"Words: {total} (about {max(1, round(total / WPM))} min){budget_note}")
    print(f"Page 1 words: {p1} (about {max(1, round(p1 / WPM))} min)"
          + (f"  <- over {args.page1}, check page 1" if p1 > args.page1 else ""))
    sc = check_scan(text, lines)
    print(f"\nOpening (status update or email: must state the point or the request; other types: no filler): {sc['first']}")
    for title, items in (("Filler openings", sc["filler"]),
                         ("Em dashes (use colons, commas, parentheses or periods)", sc["em_dashes"]),
                         ("Paragraphs over 70 words (wall of text)", sc["long_paras"]),
                         ("Sentences or bullets over 30 words", sc["long_sents"]),
                         (f"Label headings that state no point ({len(sc['labels'])} of {sc['n_heads']})", sc["labels"]),
                         ("Vague words a summary will drop or blur", sc["vague"]),
                         ("AI-writing patterns (see references/AI-PATTERNS.md)", sc["ai"]),
                         ("Table totals that do not add up", check_tables(lines)),
                         ("Counts that do not match their list", check_counts(lines)),
                         ("Terms with no definition nearby (define or remove if a reader may not know them)", check_terms(text, lines))):
        print(f"\n{title}: {len(items) or 'none'}")
        for it in items[:25]:
            print("  " + it)


if __name__ == "__main__":
    main()
