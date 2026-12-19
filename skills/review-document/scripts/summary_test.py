#!/usr/bin/env python3
"""Summary-survival test: do the must-keep facts survive when a reader
pastes the document into an AI and asks "what was this doc about?"

Usage:
  python3 summary_test.py extract <doc.md>
      List candidate must-keep facts: sentences with a number, amount, date,
      percentage, owner or request. Choose at most 10 and save them one per
      line in a facts file.

  python3 summary_test.py prompt <doc.md>
      Print the exact prompt to give a fresh model (a subagent, `claude -p`,
      or any chat window) that has seen nothing else.

  python3 summary_test.py compare <facts.txt> <summary.txt>
      For each fact, check that its numbers, dates and names appear in the
      summary. KEPT = all present. BLURRED = some present. DROPPED = none.

The compare step is mechanical: it checks tokens, not meaning. Read each
BLURRED and DROPPED line yourself before you change the document.
"""
import re
import sys

PROMPT = ("A colleague sent me this document. I did not read it. "
          "What was this doc about? Answer in a short paragraph or a few bullets.")

MONTHS = r"(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*"
NUM = r"\d[\d,]*(?:\.\d+)?\s?(?:%|k|m|bn)?"
DATE = r"\b\d{1,2}\s+" + MONTHS + r"\b|\b" + MONTHS + r"\s+\d{1,2}\b"
ASK = re.compile(r"\b(need|needs|approve|approval|sign|decide|confirm|please|by \w+day|deadline|owner|blocked|blocks|waiting on|at risk|ask)\b", re.I)
STOP = {"The", "This", "That", "We", "Our", "It", "If", "On", "In", "A", "An", "And",
        "For", "To", "Of", "With", "By", "At", "As", "Phase", "Option", "Only", "Open",
        "Ask", "Limit", "Fallback", "Decision", "Start", "Estimated", "No", "Price"}


def sentences(text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        line = line.strip().lstrip("#>-*| ").strip()
        if not line:
            continue
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", line):
            out.append((n, s.strip()))
    return out


def extract(path):
    text = open(path, encoding="utf-8").read()
    seen = set()
    for n, s in sentences(text):
        has_fact = re.search(NUM, s) or re.search(DATE, s, re.I)
        if (has_fact or ASK.search(s)) and s not in seen and len(s.split()) > 3:
            seen.add(s)
            tag = "ASK " if ASK.search(s) else "FACT"
            print(f"line {n:>4} {tag}  {s[:220]}")
    print("\nChoose at most 10 must-keep facts: the decision or request (who, what, by when),"
          "\nthe key numbers, owners, dates and the limit that can change the decision."
          "\nWrite each as one short line in a facts file.")


def tokens(fact):
    toks = set()
    for m in re.finditer(DATE, fact, re.I):
        toks.add(m.group(0).lower())
    for m in re.finditer(r"\d[\d,]*(?:\.\d+)?", fact):
        v = m.group(0).replace(",", "").rstrip(".")
        if v:
            toks.add(v)
    for m in re.finditer(r"\b[A-Z][a-zA-Z]+(?:'s)?\b", fact):
        w = m.group(0).replace("'s", "")
        if w not in STOP and not re.fullmatch(MONTHS, w, re.I):
            toks.add(w.lower())
    return toks


def norm(text):
    t = text.replace(",", "").lower()
    # 148k -> 148000, 1.2k -> 1200
    t = re.sub(r"(\d+(?:\.\d+)?)\s?k\b", lambda m: str(int(float(m.group(1)) * 1000)), t)
    return t


def present(tok, summary):
    if re.fullmatch(r"\d+(?:\.\d+)?", tok):
        return re.search(r"(?<![\d.])" + re.escape(tok) + r"(?![\d])", summary) is not None
    return tok in summary


def compare(facts_path, summary_path):
    facts = [l.strip() for l in open(facts_path, encoding="utf-8") if l.strip()]
    summary = norm(open(summary_path, encoding="utf-8").read())
    score = {"KEPT": 0, "BLURRED": 0, "DROPPED": 0}
    for i, f in enumerate(facts, 1):
        toks = tokens(f)
        if not toks:
            print(f"{i:>2}. CHECK    (no numbers or names to match; judge by reading) {f}")
            continue
        hit = {t for t in toks if present(t, summary)}
        state = "KEPT" if hit == toks else ("BLURRED" if hit else "DROPPED")
        score[state] += 1
        missing = ", ".join(sorted(toks - hit))
        print(f"{i:>2}. {state:<8} {f}" + (f"   [missing: {missing}]" if missing else ""))
    print(f"\nSCORE kept={score['KEPT']} blurred={score['BLURRED']} dropped={score['DROPPED']} of {len(facts)}")


def main():
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "extract":
        extract(a[1])
    elif len(a) == 2 and a[0] == "prompt":
        print(PROMPT + "\n\n---\n" + open(a[1], encoding="utf-8").read())
    elif len(a) == 3 and a[0] == "compare":
        compare(a[1], a[2])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
