"""Measure the writing style of sample documents for a personal style profile.

Usage: python3 style_profile.py <sample1> [<sample2> ...]  > style-measures.json
Reads .md, .txt, .docx (python-docx, else macOS textutil) and .pdf (pdftotext).
Prints JSON with one entry per sample and a "median" entry. These numbers go into
the "Measured" section of PROFILE.md. The qualitative rules come from reading.
"""
import json
import os
import re
import statistics
import subprocess
import sys

UK = r"\b(colour|behaviour|favour|centre|licence|cancelled|modelling|\w*(organis|optimis|prioritis|summaris|customis|recognis|realis|minimis|standardis)\w*)"
US = r"\b(color|behavior|favor|center|canceled|modeling|\w*(organiz|optimiz|prioritiz|summariz|analyz|customiz|recogniz|realiz|minimiz|standardiz)\w*)"


def read_doc(path):
    ext = os.path.splitext(path)[1].lower()
    if ext in (".md", ".txt", ".markdown"):
        return open(path, encoding="utf-8", errors="ignore").read()
    if ext == ".docx":
        try:
            import docx  # python-docx
            d = docx.Document(path)
            out = []
            for p in d.paragraphs:
                st = (p.style.name or "").lower()
                if st.startswith("heading"):
                    lvl = re.findall(r"\d", st)
                    out.append("#" * int(lvl[0] if lvl else 1) + " " + p.text)
                elif "list" in st:
                    out.append("- " + p.text)
                else:
                    out.append(p.text)
            for t in d.tables:
                for r in t.rows:
                    out.append("| " + " | ".join(c.text for c in r.cells) + " |")
            return "\n".join(out)
        except ImportError:
            return subprocess.run(["textutil", "-convert", "txt", "-stdout", path],
                                  capture_output=True, text=True).stdout
    if ext == ".pdf":
        r = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True)
        return r.stdout
    return open(path, encoding="utf-8", errors="ignore").read()


def measure(text):
    lines = text.splitlines()
    heads = [l.lstrip("#").strip() for l in lines if re.match(r"^#{1,6} ", l)]
    bullets = [l for l in lines if re.match(r"^\s*([-*•]|\d+[.)])\s+", l)]
    table_rows = [l for l in lines if l.strip().startswith("|")]
    tables = len(re.findall(r"(?:^|\n)(?!\|)[^\n]*\n\|", text))
    prose = "\n".join(l for l in lines if l.strip() and not l.strip().startswith(("|", "#", "```")))
    sents = [s for s in re.split(r"(?<=[.!?])\s+", prose) if len(s.split()) >= 3]
    lens = [len(s.split()) for s in sents]
    words = len(text.split()) or 1
    k = 1000 / words
    low = text.lower()

    def rate(pat):
        return round(len(re.findall(pat, low)) * k, 1)

    return {
        "words": words,
        "avg_sentence_words": round(statistics.mean(lens), 1) if lens else 0,
        "pct_sentences_over_25w": round(100 * sum(x > 25 for x in lens) / len(lens), 1) if lens else 0,
        "headings": len(heads),
        "pct_headings_numbered": round(100 * sum(bool(re.match(r"^\d+(\.\d+)*[.)]?\s", h)) for h in heads) / len(heads)) if heads else 0,
        "avg_heading_words": round(statistics.mean(len(h.split()) for h in heads), 1) if heads else 0,
        "pct_headings_with_number_or_verb": round(100 * sum(bool(re.search(r"\d|\b(is|are|was|were|has|have|will|can|needs?|cuts?|saves?|raises?|drops?)\b", h.lower())) for h in heads) / len(heads)) if heads else 0,
        "pct_headings_question": round(100 * sum(h.endswith("?") for h in heads) / len(heads)) if heads else 0,
        "first_heading_examples": heads[:6],
        "bullet_lines_per_1000w": round(len(bullets) * k, 1),
        "table_rows_per_1000w": round(len(table_rows) * k, 1),
        "tables": tables,
        "bold_per_1000w": round(text.count("**") / 2 * k, 1),
        "we_per_1000w": rate(r"\b(we|our|us)\b"),
        "i_per_1000w": rate(r"\b(i|my|me)\b"),
        "you_per_1000w": rate(r"\b(you|your)\b"),
        "contractions_per_1000w": rate(r"\b\w+'(s|t|re|ll|ve|d|m)\b"),
        "passive_per_1000w": rate(r"\b(is|are|was|were|be|been|being)\s+\w+ed\b"),
        "em_dashes": text.count("—"),
        "uk_spelling_hits": len(re.findall(UK, low)),
        "us_spelling_hits": len(re.findall(US, low)),
        "date_formats": sorted(set(re.findall(r"\b\d{1,2} (?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\w* \d{4}|\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}/\d{1,2}/\d{2,4}\b", low)))[:5],
        "first_150_words": " ".join(prose.split()[:150]),
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    res = {p: measure(read_doc(p)) for p in sys.argv[1:]}
    nums = [k for k, v in next(iter(res.values())).items() if isinstance(v, (int, float))]
    res["median"] = {k: statistics.median(r[k] for r in res.values()) for k in nums}
    print(json.dumps(res, indent=1, ensure_ascii=False))
