#!/usr/bin/env python3
"""
Full JSON → Markdown converter with:
 - Section rendering
 - TLDR support
 - Table rendering
 - Bibliography extraction
 - TOC generation
 - Math block conversion
 - Citation linking
 - Paper tag replacement <Paper ...></Paper>

Usage:
    python convert_report.py input.json output.md
"""

import json
import sys
import re
from pathlib import Path
from datetime import datetime


# ------------------------------------------------------------
# Utility helpers
# ------------------------------------------------------------

def sanitize_heading(s: str) -> str:
    return re.sub(r'\s+', ' ', s).strip()


def format_authors(authors):
    if not authors:
        return ""
    names = []
    for a in authors:
        if isinstance(a, dict):
            names.append(a.get("name") or "")
        else:
            names.append(str(a))
    return ", ".join([n for n in names if n])


def render_table(table_obj):
    """
    Converts table object into a markdown table.
    Handles table.columns, table.rows, table.cells.
    """
    import json
    if not isinstance(table_obj, dict):
        return "```\n" + json.dumps(table_obj, indent=2) + "\n```"

    cols = table_obj.get("columns", [])
    rows = table_obj.get("rows", [])
    cells = table_obj.get("cells", {})

    if not cols or not rows:
        return "```\n" + json.dumps(table_obj, indent=2) + "\n```"

    # header
    headers = [c.get("name", c.get("id", "")) for c in cols]
    md = []
    md.append("| " + " | ".join(headers) + " |")
    md.append("| " + " | ".join(["---"] * len(headers)) + " |")

    for r in rows:
        row_id = r.get("id", "")
        row_values = []
        for col in cols:
            col_id = col.get("id", "")
            key = f"{row_id}_{col_id}"

            if key in cells:
                val = cells[key].get("displayValue", "")
            else:
                if col is cols[0] and "displayValue" in r:
                    val = r.get("displayValue", "")
                else:
                    val = ""
            row_values.append(str(val).replace("\n", " "))
        md.append("| " + " | ".join(row_values) + " |")

    return "\n".join(md)


# ------------------------------------------------------------
# Bibliography extraction
# ------------------------------------------------------------

def extract_bibliography(sections):
    """
    Deduplicate citations across all sections.
    Produce bibliography entries and a corpusId → index mapping.
    """
    seen = set()
    bibliography = []
    corpus_to_index = {}

    for sec in sections:
        for c in sec.get("citations", []) or []:
            corpus = c.get("corpusId")
            if corpus in seen:
                continue
            seen.add(corpus)

            paper = c.get("paper") or {}
            title = paper.get("title", "Unknown")
            venue = paper.get("venue")
            year = paper.get("year")
            authors = format_authors(paper.get("authors"))

            authors_fmt = f"**{authors}**" if authors else ""
            title_fmt = f"_{title}_" if title else ""

            line_parts = []
            if authors_fmt:
                line_parts.append(authors_fmt)
            if title_fmt:
                line_parts.append(title_fmt)
            if venue:
                line_parts.append(venue)
            if year:
                line_parts.append(str(year))
            if corpus:
                line_parts.append(f"(corpusId: {corpus})")


            entry = " — ".join(line_parts)
            bibliography.append(entry)
            corpus_to_index[corpus] = len(bibliography)

    return bibliography, corpus_to_index


# ------------------------------------------------------------
# Main conversion
# ------------------------------------------------------------

def convert_json_to_markdown(data: dict) -> str:
    md = []

    # -----------------------------
    # Title
    # -----------------------------
    report_title = data.get("reportTitle") or data.get("title") or "Report"
    md.append("# " + sanitize_heading(report_title))
    md.append("")

    # -----------------------------
    # Metadata
    # -----------------------------
    meta = []
    if "id" in data:
        meta.append(f"**id:** `{data['id']}`")
    if "type" in data:
        meta.append(f"**type:** `{data['type']}`")
    if meta:
        md.append(" | ".join(meta))
        md.append("")

    # Query
    if "query" in data:
        md.append("**Query / Prompt:**")
        md.append("")
        md.append("> " + data["query"].strip().replace("\n", " "))
        md.append("")

    md.append(f"_Generated: {datetime.utcnow().isoformat()} UTC_")
    md.append("")

    sections = data.get("sections", [])

    # ----------------------------------------------------------
    # Extract bibliography first (so that paper linking can work)
    # ----------------------------------------------------------
    bibliography, corpus_to_index = extract_bibliography(sections)

    # Build title → corpusId mapping
    title_to_corpus = {}
    for sec in sections:
        for c in sec.get("citations", []) or []:
            paper = c.get("paper") or {}
            title = paper.get("title")
            corpus = c.get("corpusId")
            if title and corpus:
                title_to_corpus[title] = corpus

    # ----------------------------------------------------------
    # Render sections
    # ----------------------------------------------------------
    for idx, sec in enumerate(sections):
        title = sec.get("title") or f"Section {idx+1}"
        md.append("## " + sanitize_heading(title))
        md.append("")

        # TLDR
        if sec.get("tldr"):
            md.append(">" + '<div style="text-align: justify"> ' + sec["tldr"].strip())
            md.append("</div>")

        # Text body
        text = sec.get("text")
        if text:
            md.append('<div style="text-align: justify"> ' + text.strip())
            md.append("</div>")

        # Table support
        if "table" in sec and isinstance(sec["table"], dict):
            md.append("**Table**")
            md.append("")
            md.append(render_table(sec["table"]))
            md.append("")

        # Section citations (short listing)
        citations = sec.get("citations", [])
        if citations:
            md.append("**Citations referenced in this section:**")
            md.append("")
            for c in citations:
                corpus = c.get("corpusId")
                paper = c.get("paper") or {}
                ptitle = paper.get("title", "")
                pyear = paper.get("year")
                authors = format_authors(paper.get("authors"))

                line = "- "
                if authors:
                    line += f"{authors}. "
                line += f"**{ptitle}**"
                if pyear:
                    line += f", {pyear}"
                if corpus:
                    line += f" (corpusId: {corpus})"

                md.append(line)
            md.append("")

    # -----------------------------
    # Bibliography
    # -----------------------------
    if bibliography:
        md.append("## Bibliography")
        md.append("")
        for i, entry in enumerate(bibliography, start=1):
            md.append(f'- <a name="bib-{i}"></a>{entry}')
        md.append("")

    # ----------------------------------------------------------
    # Fix: Replace <Paper ...></Paper>
    # ----------------------------------------------------------

    def paper_repl(match):
        attrs = match.group(1)
        m_title = re.search(r'paperTitle="([^"]+)"', attrs)
        title = m_title.group(1) if m_title else "Unknown Paper"

        corpus = title_to_corpus.get(title)
        if corpus and corpus in corpus_to_index:
            idx = corpus_to_index[corpus]
            return f"[{title}](#bib-{idx})"
        return title

    md_text = "\n".join(md)

    # Handles:
    #   <Paper ...></Paper>
    #   <Paper .../>
    #   <Paper ... >
    md_text = re.sub(
        r"<Paper\s+([^>]+)></Paper>",
        paper_repl,
        md_text
    )
    md_text = re.sub(
        r"<Paper\s+([^>/]+)/?>",
        paper_repl,
        md_text
    )

    # ----------------------------------------------------------
    # Math block conversion \( ... \) → $$ ... $$
    # ----------------------------------------------------------
    md_text = re.sub(r'\\\((.*?)\\\)', r'$$\1$$', md_text)

    # ----------------------------------------------------------
    # Generate TOC
    # ----------------------------------------------------------
    lines = md_text.split("\n")
    toc = ["## Table of Contents"]

    for line in lines:
        m = re.match(r'^(##+)\s+(.+)', line)
        if m:
            level = len(m.group(1)) - 1
            title = m.group(2)
            anchor = re.sub(r'[^a-zA-Z0-9]+', '-', title).strip('-').lower()
            toc.append("  " * (level - 1) + f"- [{title}](#{anchor})")

    # Insert TOC after main title
    for i, line in enumerate(lines):
        if line.startswith("# "):
            insert_pos = i + 2
            break

    md_text = (
        "\n".join(lines[:insert_pos])
        + "\n"
        + "\n".join(toc)
        + "\n\n"
        + "\n".join(lines[insert_pos:])
    )

    return md_text


# ------------------------------------------------------------
# Entry point
# ------------------------------------------------------------

def main():
    if len(sys.argv) < 3:
        print("Usage: python convert_report.py input.json output.md")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])

    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    md = convert_json_to_markdown(data)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(md)

    print(f"Markdown written to: {output_path}")


if __name__ == "__main__":
    main()
