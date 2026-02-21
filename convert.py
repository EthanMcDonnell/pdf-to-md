#!/usr/bin/env python3
"""
pdf-to-md: Convert PDF files to Markdown using pymupdf4llm.
"""

import argparse
import sys
from pathlib import Path

import pymupdf4llm


def convert(input_path: Path, output_path: Path | None, pages: list[int] | None) -> None:
    if not input_path.exists():
        print(f"Error: file not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    if input_path.suffix.lower() != ".pdf":
        print(f"Error: input must be a PDF file, got: {input_path.suffix}", file=sys.stderr)
        sys.exit(1)

    kwargs = {}
    if pages:
        kwargs["pages"] = [p - 1 for p in pages]  # pymupdf4llm uses 0-based page indices

    print(f"Converting: {input_path}")
    md_text = pymupdf4llm.to_markdown(str(input_path), **kwargs)

    if output_path is None:
        output_dir = Path("output")
        output_dir.mkdir(exist_ok=True)
        output_path = output_dir / input_path.with_suffix(".md").name

    output_path.write_text(md_text, encoding="utf-8")
    print(f"Saved:      {output_path}")


def parse_pages(value: str) -> list[int]:
    """Parse a page spec like '1,3,5-8' into a list of 1-based page numbers."""
    pages = []
    for part in value.split(","):
        part = part.strip()
        if "-" in part:
            start, end = part.split("-", 1)
            pages.extend(range(int(start), int(end) + 1))
        else:
            pages.append(int(part))
    return pages


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convert a PDF to Markdown.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
examples:
  python convert.py report.pdf
  python convert.py report.pdf -o notes.md
  python convert.py report.pdf --pages 1-5,8
        """,
    )
    parser.add_argument("input", type=Path, help="Path to the input PDF file")
    parser.add_argument(
        "-o", "--output", type=Path, default=None,
        help="Path for the output .md file (default: output/<input name>.md)"
    )
    parser.add_argument(
        "--pages", type=parse_pages, default=None,
        help="Pages to extract, e.g. '1-5' or '1,3,5-8' (default: all pages)"
    )

    args = parser.parse_args()
    convert(args.input, args.output, args.pages)


if __name__ == "__main__":
    main()
