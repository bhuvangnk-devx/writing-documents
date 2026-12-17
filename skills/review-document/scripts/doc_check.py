#!/usr/bin/env python3
"""Mechanical checks for a Markdown document.

Usage: python3 doc_check.py <file.md>

Reports:
  - total words and page-1 words (text before the second "## " heading),
    with reading time at 200 words a minute
  - table "Total" rows whose number does not match the sum of the rows above
  - "N items" style counts that do not match the list that follows
  - acronyms and metric names used without a definition nearby
The script finds candidates. A person or the model decides what to fix.
"""
import re
import sys

WPM = 200
NUM_WORDS = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
             "eight": 8, "nine": 9, "ten": 10}
COMMON = {"AI", "API", "PDF", "URL", "USD", "IDR", "INR", "OK", "FAQ", "CEO", "CTO",
          "CFO", "HR", "IT", "UI", "UX", "TODO", "N/A", "Q1", "Q2", "Q3", "Q4", "US",
          "UK", "EU", "ID", "IDS", "PM", "AM", "README"}


def words(text):
    return len(re.findall(r"[A-Za-z0-9][\w'’.,$%-]*", text))


def strip_code(text):
    return re.sub(r"```.*?```", "", text, flags=re.S)


def page_one(text):
    heads = [m.start() for m in re.finditer(r"^## ", text, flags=re.M)]
    return text[: heads[1]] if len(heads) >= 2 else text


def to_num(cell):
    c = re.sub(r"[^\d.\-]", "", cell.replace(",", ""))
    try:
        return float(c) if c not in ("", "-", ".") else None
    except ValueError:
        return None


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
                        t = to_num(row[col])
                        vals = [to_num(r[col]) for r in above if col < len(r)]
                        vals = [v for v in vals if v is not None]
                        if t is not None and len(vals) >= 2 and abs(sum(vals) - t) > 0.01 * max(1, abs(t)):
                            issues.append(f"line {start + 1}: table total {row[col]} in column {col + 1}, rows above sum to {sum(vals):g}")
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


def check_terms(text):
    found = {}
    for m in re.finditer(r"\b([A-Z][A-Z0-9]{1,}|p\d{2})s?\b", text):
        t = m.group(1)
        if t in COMMON or t.isdigit() or re.fullmatch(r"[A-Z]{1,2}-?\d+", t):
            continue  # skip IDs such as A1, D0, T4, R-12
        found.setdefault(t, m.start())
    issues = []
    for t, pos in sorted(found.items(), key=lambda x: x[1]):
        e = re.escape(t)
        window = text[max(0, pos - 120): pos + len(t) + 160]
        defined = (
            re.search(e + r"s?\s*(\(|:|—|–| - | is | means )", window)
            or re.search(r"\(\s*" + e + r"s?\s*\)", window)
            # defined anywhere in a glossary row or a bold lead-in
            or re.search(r"^\s*\|\s*\**" + e + r"\**\s*(\(|\|)", text, flags=re.M)
            or re.search(r"\*\*" + e + r"\*\*\s*[(:—–-]", text)
        )
        if not defined:
            line = text.count("\n", 0, pos) + 1
            issues.append(f"line {line}: {t}")
    return issues


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    raw = open(sys.argv[1], encoding="utf-8").read()
    text = strip_code(raw)
    lines = text.splitlines()
    total, p1 = words(text), words(page_one(text))
    print(f"Words: {total} (about {max(1, round(total / WPM))} min)")
    print(f"Page 1 words: {p1} (about {max(1, round(p1 / WPM))} min)" + ("  <- over 500, check page 1" if p1 > 500 else ""))
    for title, items in (("Table totals that do not add up", check_tables(lines)),
                         ("Counts that do not match their list", check_counts(lines)),
                         ("Terms with no definition nearby (define or remove if a reader may not know them)", check_terms(text))):
        print(f"\n{title}: {len(items) or 'none'}")
        for it in items[:25]:
            print("  " + it)


if __name__ == "__main__":
    main()
