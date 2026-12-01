#!/usr/bin/env python3
"""
Build ONE markdown file (publications.md) from publications.bib.

Usage:
    pip install "bibtexparser==2.1.0"
    python bibToMd.py publications.bib _includes/publications.md

Needs pubsFromBib.py in the same folder (it reuses its cleaning helpers).
"""
import sys
from pubsFromBib import load_entries, latex_to_html, authors, MONTHS

SECTIONS = [("journal", "Journal Articles"), ("conference", "Conference Proceedings")]


def citation(e, kind):
    title = latex_to_html(e["title"])
    venue = latex_to_html(e.get("journal") or e.get("booktitle", "")).replace("'", "’")
    s = f'{", ".join(authors(e))}, &ldquo;{title},&rdquo; <i>{venue}</i>'
    if e.get("volume"):
        s += f", {e['volume']}"
        if e.get("number") and kind == "journal":
            s += f"({e['number']})"
    if e.get("pages"):
        pages = e["pages"].replace("--", "&ndash;")
        s += f", {pages}" if kind == "journal" else f", pp. {pages}"
    s += f" ({e['year']})."
    url = e.get("url") or e.get("URL")
    if url:
        s += f" [Link]({url})"
    return s


def sort_key(e):
    m = e.get("month", "1").strip().lower()
    m = MONTHS[m[:3]] if m[:3] in MONTHS else int(m)
    return (int(e["year"]), m)


def main(bib, out):
    entries = load_entries(bib)

    md = "\n"
    for kind, heading in SECTIONS:
        items = [e for e in entries if kind in e.get("keywords", "").lower()]
        items.sort(key=sort_key, reverse=True)
        if not items:
            continue
        md += f"### {heading}\n\n"
        for i, e in enumerate(items, 1):
            md += f"{i}. {citation(e, kind)}\n"
        md += "\n"

    with open(out, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"wrote {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "publications.bib",
         sys.argv[2] if len(sys.argv) > 2 else "publications.md")
