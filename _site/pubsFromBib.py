#!/usr/bin/env python3
"""
Convert publications.bib into Academic Pages markdown files (_publications/*.md).

Usage:
    pip install "bibtexparser==2.1.0"
    python pubsFromBib.py publications.bib _publications

Rules:
  * keywords containing "journal"    -> category: manuscripts  (Journal Articles)
  * keywords containing "conference" -> category: conferences  (Conference Proceedings)
  * any other entry (e.g. proposal)  -> skipped
  * lines starting with % (commented-out entries) are ignored
"""
import os
import re
import sys

import bibtexparser

MONTHS = {m: i + 1 for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"])}

MY_SURNAME = "Asaduzzaman"


# ---------------------------------------------------------------- cleaning
def strip_comments(text):
    """Drop whole-line % comments (commented entries and commented fields)."""
    return "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("%"))


def load_entries(bib_path):
    """Parse a .bib file with bibtexparser 2.x and return plain dicts
    (field name -> value, plus 'ID' and 'ENTRYTYPE')."""
    with open(bib_path, encoding="utf-8") as f:
        text = strip_comments(f.read())
    library = bibtexparser.parse_string(text)
    for block in library.failed_blocks:
        print("warning: could not parse a block:", getattr(block, "error", block))
    entries = []
    for e in library.entries:
        d = {k: f.value for k, f in e.fields_dict.items()}
        d["ID"], d["ENTRYTYPE"] = e.key, e.entry_type
        entries.append(d)
    return entries


def latex_to_html(s):
    """Convert the small amount of LaTeX used in titles to HTML."""
    s = s.replace("\\textbf", "")
    s = re.sub(r"\$\\mathrm\{Nb\}_\{\\mathrm\{1-x\}\}\\mathrm\{Ti\}_\\mathrm\{x\}\\mathrm\{N\}\$",
               "Nb<sub>1&minus;x</sub>Ti<sub>x</sub>N", s)
    s = re.sub(r"\$\\mathrm\{(\w+)\}\$", r"\1", s)            # $\mathrm{Nb}$ -> Nb
    s = re.sub(r"\$\^\{?(\d+)\}?\$", r"<sup>\1</sup>", s)     # $^8$ / $^{8}$ -> <sup>8</sup>
    s = s.replace("$\\beta$", "&beta;")
    s = s.replace("\\beta", "&beta;")
    s = s.replace("--", "&ndash;")
    s = re.sub(r"[{}]", "", s)
    s = s.replace("$", "")
    return re.sub(r"\s+", " ", s).strip()


def plain_title(s):
    """Title for the YAML field: no HTML tags."""
    t = re.sub(r"<[^>]+>", "", latex_to_html(s))
    return t.replace("&beta;", "β").replace("&minus;", "−").replace("&ndash;", "–")


def yaml_quote(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def fmt_author(name):
    """'Last, First M.' or 'F. M. Last' -> 'F. M. Last' (initials, bold for me)."""
    name = re.sub(r"\\textbf\{([^}]*)\}", r"\1", name)
    name = re.sub(r"[{}]", "", name).strip()
    name = re.sub(r"\s+", " ", name)
    if "," in name:
        last, first = [p.strip() for p in name.split(",", 1)]
    else:
        parts = name.split(" ")
        last, first = parts[-1], " ".join(parts[:-1])
    # Special case: 'Asaduzzaman, Md' -> 'M. Asaduzzaman'
    initials = " ".join(p[0] + "." for p in re.split(r"[ .]+", first) if p)
    full = f"{initials} {last}".strip()
    return f"<b>{full}</b>" if MY_SURNAME in last else full


def authors(entry):
    raw = entry.get("author", "")
    raw = re.sub(r"\s+", " ", raw)
    # split on ' and ' that are outside braces
    parts, depth, cur = [], 0, ""
    tokens = re.split(r"(\s+and\s+)", raw)
    for tok in tokens:
        if re.fullmatch(r"\s+and\s+", tok) and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += tok
            depth += tok.count("{") - tok.count("}")
    parts.append(cur)
    return [fmt_author(p) for p in parts if p.strip()]


def slugify(title, n=6):
    words = re.sub(r"[^a-z0-9 ]", "", plain_title(title).lower()).split()
    return "-".join(words[:n])


# ---------------------------------------------------------------- main
def main(bib_path, out_dir):
    entries = load_entries(bib_path)

    os.makedirs(out_dir, exist_ok=True)
    count = 0

    for e in entries:
        kw = e.get("keywords", "").lower()
        if "journal" in kw:
            category = "manuscripts"
        elif "conference" in kw:
            category = "conferences"
        else:
            print(f"skipped (not journal/conference): {e['ID']}")
            continue

        year = e["year"]
        month = e.get("month", "01").strip().lower()
        month = MONTHS[month[:3]] if month[:3] in MONTHS else int(month)
        date = f"{year}-{int(month):02d}-01"

        title_html = latex_to_html(e["title"])
        title_plain = plain_title(e["title"])
        venue = latex_to_html(e.get("journal") or e.get("booktitle", ""))
        venue = venue.replace("'", "’")
        url = e.get("url") or e.get("URL") or ""

        # citation string
        auth = ", ".join(authors(e))
        cite = f'{auth} ({year}). &quot;{title_html}.&quot; <i>{venue}</i>'
        if e.get("volume"):
            cite += f", {e['volume']}"
            if e.get("number") and e["ID"] and category == "manuscripts":
                cite += f"({e['number']})"
        if e.get("pages"):
            pages = e["pages"].replace("--", "&ndash;")
            cite += f", {pages}" if category == "manuscripts" else f", pp. {pages}"
        cite += "."

        name = f"{date}-{slugify(e['title'])}"
        md = "---\n"
        md += f"title: {yaml_quote(title_plain)}\n"
        md += "collection: publications\n"
        md += f"category: {category}\n"
        md += f"permalink: /publication/{name}\n"
        md += f"date: {date}\n"
        md += f"venue: {yaml_quote(venue)}\n"
        if url:
            md += f"paperurl: {yaml_quote(url)}\n"
        md += f"citation: {yaml_quote(cite)}\n"
        md += "---\n"
        if url:
            md += f"\n[Download / view paper]({url})\n"

        with open(os.path.join(out_dir, name + ".md"), "w", encoding="utf-8") as f:
            f.write(md)
        count += 1
        print("wrote", name + ".md")

    print(f"\n{count} publication files written to {out_dir}/")


if __name__ == "__main__":
    bib = sys.argv[1] if len(sys.argv) > 1 else "publications.bib"
    out = sys.argv[2] if len(sys.argv) > 2 else "_publications"
    main(bib, out)
