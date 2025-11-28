#!/usr/bin/env python3
r"""
Enhanced JSON → Markdown converter:
- Recursive sections
- TLDR support
- Table rendering with line breaks
- Bibliography extraction
- TOC generation with GitHub-style anchors
- Math conversion (\(...\) → $...$, \[...\] → $$...$$)
- Inline citation linking via <Paper ...>
"""

import json
import sys
import re
from pathlib import Path
from datetime import datetime, timezone

# ------------------------------------------------------------
# Utility
# ------------------------------------------------------------

def sanitize_heading(s: str) -> str:
    return re.sub(r'\s+', ' ', s).strip()

def format_authors(authors):
    if not authors:
        return ""
    return ", ".join(a.get("name") if isinstance(a, dict) else str(a) for a in authors if a)

def render_table(table_obj, corpus_to_index=None):
    """
    Convert a table JSON object into Markdown table.
    - First column: reference to bibliography [n]
    - Other columns from cells
    """
    if not isinstance(table_obj, dict):
        return "```\n" + json.dumps(table_obj, indent=2) + "\n```"

    cols = table_obj.get("columns", [])
    rows = table_obj.get("rows", [])
    cells = table_obj.get("cells", {})

    if not cols or not rows:
        return "```\n" + json.dumps(table_obj, indent=2) + "\n```"

    # Headers: Paper reference + other columns
    headers = ["Paper"] + [c.get("name", c.get("id", "")) for c in cols]
    md = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]

    for r in rows:
        row_id = r.get("id", "")
        row_values = []

        # First column: reference number to bibliography
        paper_corpus = r.get("paperCorpusId")
        if corpus_to_index and paper_corpus in corpus_to_index:
            row_values.append(f"[{corpus_to_index[paper_corpus]}]")
        else:
            # Fallback to displayValue if no corpus mapping
            row_values.append(str(r.get("displayValue", "")).replace("\n", "<br>"))

        # Remaining columns from cells
        for col in cols:
            col_id = col.get("id", "")
            key = f"{row_id}_{col_id}"
            val = ""
            if key in cells:
                val = str(cells[key].get("displayValue", "")).replace("\n", "<br>")
            row_values.append(val)

        md.append("| " + " | ".join(row_values) + " |")

    return "\n".join(md)




# ------------------------------------------------------------
# Bibliography
# ------------------------------------------------------------

def extract_bibliography(sections):
    seen = set()
    bibliography = []
    corpus_to_index = {}

    def process_sec(sec):
        for c in sec.get("citations", []) or []:
            corpus = c.get("corpusId")
            if not corpus or corpus in seen:
                continue
            seen.add(corpus)

            paper = c.get("paper") or {}
            title = paper.get("title", "Unknown")
            venue = paper.get("venue")
            year = paper.get("year")
            authors = format_authors(paper.get("authors"))

            parts = []
            if authors: parts.append(f"**{authors}**")
            if title: parts.append(f"_{title}_")
            if venue: parts.append(venue)
            if year: parts.append(str(year))
            if corpus: parts.append(f"(corpusId: {corpus})")

            bibliography.append(" — ".join(parts))
            corpus_to_index[corpus] = len(bibliography)

        for sub in sec.get("subsections", []):
            process_sec(sub)

    for sec in sections:
        process_sec(sec)

    return bibliography, corpus_to_index

# ------------------------------------------------------------
# Markdown rendering
# ------------------------------------------------------------

def render_section(sec, corpus_to_index, title_to_corpus, level=2):
    md = []
    title = sec.get("title", f"Section")
    md.append("#" * level + " " + sanitize_heading(title))
    md.append("")

    # TLDR
    if sec.get("tldr"):
        md.append(">" + '<div style="text-align: justify"> ' + sec["tldr"].strip())
        md.append("</div>")
        md.append("")


    # Text
    if sec.get("text"):
        md.append('<div style="text-align: justify"> ' +sec["text"].strip())
        md.append("</div>")
        md.append("")

    # Table
    if "table" in sec:
        md.append("**Table**")
        md.append("")
        md.append(render_table(sec["table"]))
        md.append("")

    # Section citations
    citations = sec.get("citations", [])
    if citations:
        md.append("**Citations in this section:**")
        md.append("")
        for c in citations:
            corpus = c.get("corpusId")
            paper = c.get("paper") or {}
            ptitle = paper.get("title", "")
            pyear = paper.get("year")
            authors = format_authors(paper.get("authors"))
            line = "- "
            if authors: line += f"{authors}. "
            line += f"**{ptitle}**"
            if pyear: line += f", {pyear}"
            if corpus: line += f" (corpusId: {corpus})"
            md.append(line)
        md.append("")

    # Subsections
    for sub in sec.get("subsections", []):
        md.extend(render_section(sub, corpus_to_index, title_to_corpus, level=level+1))

    return md

# ------------------------------------------------------------
# Paper tag replacement
# ------------------------------------------------------------

def replace_paper_tags(md_text, title_to_corpus, corpus_to_index):
    # handle <Paper ... /> and <Paper ...></Paper>
    def paper_repl(match):
        attrs = match.group(1)
        m_title = re.search(r'paperTitle\s*=\s*[\'"]([^\'"]+)[\'"]', attrs)
        title = m_title.group(1) if m_title else "Unknown Paper"

        corpus = title_to_corpus.get(title)
        if corpus and corpus in corpus_to_index:
            idx = corpus_to_index[corpus]
            return f"[{title}](#bib-{idx})"
        return title

    md_text = re.sub(r"<Paper\s+([^>/]+)\s*/?>", paper_repl, md_text)
    md_text = re.sub(r"<Paper\s+([^>]+)></Paper>", paper_repl, md_text)
    return md_text

# ------------------------------------------------------------
# Math conversion
# ------------------------------------------------------------

def convert_math_blocks(md_text):
    # Inline: \( ... \) -> $...$
    md_text = re.sub(r'\\\((.*?)\\\)', r'$\1$', md_text)
    # Block: \[ ... \] -> $$...$$
    md_text = re.sub(r'\\\[(.*?)\\\]', r'$$\1$$', md_text, flags=re.DOTALL)
    return md_text

# ------------------------------------------------------------
# TOC generation (GitHub style)
# ------------------------------------------------------------

def generate_toc(md_lines):
    toc = ["## Table of Contents", ""]
    for line in md_lines:
        m = re.match(r'^(#+)\s+(.+)', line)
        if m:
            level = len(m.group(1))
            title = m.group(2)
            # GitHub anchor style
            anchor = re.sub(r'[^\w\- ]', '', title).replace(" ", "-").lower()
            toc.append("  " * (level-2) + f"- [{title}](#{anchor})")
    toc.append("")
    return toc

# ------------------------------------------------------------
# Conversion
# ------------------------------------------------------------

def convert_json_to_markdown(data: dict) -> str:
    md = []

    # Title
    report_title = data.get("reportTitle") or data.get("title") or "Report"
    md.append("# " + sanitize_heading(report_title))
    md.append("")

    # Metadata
    meta = []
    if "id" in data: meta.append(f"**id:** `{data['id']}`")
    if "type" in data: meta.append(f"**type:** `{data['type']}`")
    if meta:
        md.append(" | ".join(meta))
        md.append("")

    # Query
    if "query" in data:
        md.append("**Query / Prompt:**")
        md.append("")
        md.append("> " + data["query"].strip().replace("\n", " "))
        md.append("")

    md.append(f"_Generated: {datetime.now(timezone.utc).isoformat()} UTC_")
    md.append("")

    sections = data.get("sections", [])

    # Bibliography
    bibliography, corpus_to_index = extract_bibliography(sections)

    # Build title → corpusId mapping
    title_to_corpus = {}
    def map_titles(sec):
        for c in sec.get("citations", []) or []:
            paper = c.get("paper") or {}
            title = paper.get("title")
            corpus = c.get("corpusId")
            if title and corpus:
                title_to_corpus[title] = corpus
        for sub in sec.get("subsections", []):
            map_titles(sub)
    for sec in sections: map_titles(sec)

    # Render sections
    for sec in sections:
        md.extend(render_section(sec, corpus_to_index, title_to_corpus))

    # Bibliography
    if bibliography:
        md.append("## Bibliography")
        md.append("")
        for i, entry in enumerate(bibliography, start=1):
            md.append(f'- <a name="bib-{i}"></a>{entry}')
        md.append("")

    md_text = "\n".join(md)

    # Replace <Paper> tags
    md_text = replace_paper_tags(md_text, title_to_corpus, corpus_to_index)

    # Math conversion
    md_text = convert_math_blocks(md_text)

    # TOC
    lines = md_text.split("\n")
    toc = generate_toc(lines)
    # Insert TOC after title
    for i, line in enumerate(lines):
        if line.startswith("# "):
            insert_pos = i + 2
            break
    md_text = "\n".join(lines[:insert_pos] + toc + lines[insert_pos:])

    return md_text

# ------------------------------------------------------------
# Main
# ------------------------------------------------------------
def main():
    if len(sys.argv) < 2:
        print("Usage: python convert_report.py input.json [output.md]")
        sys.exit(1)

    input_path = Path(sys.argv[1])

    # Determine output path
    if len(sys.argv) >= 3:
        output_path = Path(sys.argv[2])
    else:
        output_path = input_path.with_suffix(".md")
        print(f"No output file specified. Using: {output_path}")

    # Read input JSON
    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Convert to Markdown
    md = convert_json_to_markdown(data)

    # Write Markdown output
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(md)

    print(f"Markdown written to: {output_path}")



if __name__ == "__main__":
    main()
