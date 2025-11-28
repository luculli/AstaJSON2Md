# ASTA JSON to Markdown Converter

A tool to convert structured JSON reports from the ASTA Report Generator Tool (https://asta.allen.ai) into well-formatted Markdown documents with:

- Section rendering
- TLDR summaries
- Table conversion
- Citation linking
- Bibliography extraction
- Table of contents generation
- Math block conversion

## Usage

```bash
python convert_report.py input.json output.md
```

## Example

Sample input (`report.json`):
```json
{
  "reportTitle": "Sample Report",
  "sections": [
    {
      "title": "Introduction",
      "text": "This is the introduction text.",
      "tldr": "Short summary of the report."
    }
  ]
}
```

Sample output (`output.md`):
```
# Sample Report

**id:** `123`  **type:** `example`

**Query / Prompt:**
> This is the introduction text.

_TLDR: Short summary of the report._

## Introduction

This is the introduction text.
```

## Features

- Converts JSON reports to Markdown format
- Handles complex table structures
- Extracts and formats citations
- Generates automatic table of contents
- Supports mathematical expressions
- Creates linked bibliography entries

## Requirements

- Python 3.x
- Standard library dependencies only

## Contributing

1. Clone the repository
2. Make changes to `convert_asta2md.py`
3. Test with different JSON input formats
4. Submit pull requests for new features

## License

MIT License

## Author
G. LUCULLI (luculli@duck.com)
