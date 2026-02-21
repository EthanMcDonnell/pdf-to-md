# pdf-to-md

Convert PDF files to clean Markdown using [pymupdf4llm](https://github.com/pymupdf/pymupdf4llm) — the fastest and most actively maintained open-source PDF-to-Markdown library (as of 2026).

## Why pymupdf4llm?

After evaluating the top open-source tools (marker-pdf, docling, MinerU, MarkItDown), pymupdf4llm came out on top for a simple use case:

- **~0.12 seconds/page** — 90x faster than AI-based alternatives
- No GPU, no model downloads, no PyTorch
- Preserves headers, reading order, tables, and embedded links
- Actively maintained — last release February 14, 2026
- Two-line API

> If you need scanned PDF support (OCR) or best-in-class table extraction from complex documents, consider [docling](https://github.com/docling-project/docling) (MIT license) or [marker-pdf](https://github.com/datalab-to/marker) (GPL) instead.

## Setup

```bash
pip3 install -r requirements.txt
```

## Usage

```bash
# Convert a PDF (outputs report.md in the same folder)
python convert.py report.pdf

# Specify a custom output path
python convert.py report.pdf -o ~/notes/report.md

# Extract specific pages only (1-based)
python convert.py report.pdf --pages 1-5
python convert.py report.pdf --pages 1,3,7-10
```

## Limitations

- Text-based PDFs only — scanned/image PDFs require an OCR step first
- Table extraction is basic; complex multi-column tables may not render perfectly
