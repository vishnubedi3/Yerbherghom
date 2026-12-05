#!/usr/bin/env python3
"""Smoke-test PyMuPDF and Docling against PDFs in this repository.

If the repository has no PDFs, a small PDF is generated from repository
Markdown so both libraries are still exercised on real repository content.

Install:
    python -m pip install --upgrade pymupdf docling

Run from any directory:
    python tools/test_pdf_libraries.py
    python tools/test_pdf_libraries.py --max-pdfs 5 --output pdf_test_report.json
"""
from __future__ import annotations

import argparse
import json
import sys
import tempfile
import traceback
from pathlib import Path

import pymupdf as fitz  # PyMuPDF

try:
    from docling.document_converter import DocumentConverter
    _DOCLING_AVAILABLE = True
except Exception:  # pragma: no cover - optional dependency
    DocumentConverter = None  # type: ignore[assignment]
    _DOCLING_AVAILABLE = False


EXCLUDED_DIRS = {".git", ".venv", "venv", "__pycache__", "node_modules"}


def find_repository_root() -> Path:
    return Path(__file__).resolve().parents[1]


def find_markdown_sample(root: Path) -> tuple[Path, str]:
    candidates = [root / "README.md"]
    candidates.extend(sorted((root / "Grade 9th").rglob("Question 01.md")))
    for path in candidates:
        if path.is_file():
            text = path.read_text(encoding="utf-8", errors="replace").strip()
            if text:
                return path, text[:5000]
    raise RuntimeError("No non-empty README.md or Question 01.md was found.")


def make_repository_fixture(root: Path, destination: Path) -> dict:
    source_path, text = find_markdown_sample(root)
    pdf = fitz.open()
    page = pdf.new_page(width=595, height=842)
    page.insert_text((48, 48), f"Repository PDF smoke test\nSource: {source_path.relative_to(root)}",
                     fontsize=10)
    y = 82
    for line in text.splitlines():
        line = line[:110]
        if y > 790:
            page = pdf.new_page(width=595, height=842)
            y = 55
        page.insert_text((48, y), line or " ", fontsize=9)
        y += 13
    pdf.save(destination)
    page_count = pdf.page_count
    pdf.close()
    return {
        "fixture": True,
        "source_markdown": str(source_path.relative_to(root)),
        "generated_pdf": str(destination),
        "pages": page_count,
    }


def inspect_with_pymupdf(pdf_path: Path) -> dict:
    with fitz.open(pdf_path) as document:
        page_text = [page.get_text("text") for page in document]
        return {
            "library": "PyMuPDF",
            "file": pdf_path.name,
            "pages": len(document),
            "text_characters": sum(map(len, page_text)),
            "text_preview": "\n".join(page_text)[:500],
            "status": "passed",
        }


def inspect_with_docling(pdf_path: Path, converter: DocumentConverter) -> dict:
    result = converter.convert(str(pdf_path))
    markdown = result.document.export_to_markdown()
    if not markdown.strip():
        raise RuntimeError("Docling returned an empty Markdown document.")
    return {
        "library": "Docling",
        "file": pdf_path.name,
        "markdown_characters": len(markdown),
        "markdown_preview": markdown[:500],
        "status": "passed",
    }


def collect_pdfs(root: Path, max_pdfs: int) -> list[Path]:
    found = []
    for path in root.rglob("*.pdf"):
        if any(part in EXCLUDED_DIRS for part in path.parts):
            continue
        found.append(path)
    return sorted(found)[:max_pdfs]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=find_repository_root())
    parser.add_argument("--max-pdfs", type=int, default=3,
                        help="Maximum existing repository PDFs to test (default: 3).")
    parser.add_argument("--output", type=Path,
                        help="Optional JSON report path (default: print report).")
    args = parser.parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        parser.error(f"Repository root does not exist: {root}")

    report = {
        "repository": str(root),
        "dependencies": {},
        "tested_files": [],
        "fixture": None,
        "errors": [],
    }

    try:
        import docling
        report["dependencies"] = {
            "pymupdf": getattr(fitz, "VersionBind", "unknown"),
            "docling": getattr(docling, "__version__", "installed"),
        }
        converter = DocumentConverter()
        pdfs = collect_pdfs(root, max(0, args.max_pdfs))

        with tempfile.TemporaryDirectory(prefix="repo-pdf-smoke-") as temp_dir:
            if not pdfs:
                fixture_path = Path(temp_dir) / "repository_content_fixture.pdf"
                report["fixture"] = make_repository_fixture(root, fixture_path)
                pdfs = [fixture_path]

            for pdf_path in pdfs:
                entry = {"path": str(pdf_path)}
                try:
                    entry["pymupdf"] = inspect_with_pymupdf(pdf_path)
                    entry["docling"] = inspect_with_docling(pdf_path, converter)
                    entry["status"] = "passed"
                except Exception as exc:
                    entry["status"] = "failed"
                    entry["error"] = f"{type(exc).__name__}: {exc}"
                    report["errors"].append(entry["error"])
                report["tested_files"].append(entry)

    except Exception as exc:
        report["errors"].append(f"{type(exc).__name__}: {exc}")
        report["traceback"] = traceback.format_exc()

    report["status"] = (
        "passed" if report["tested_files"]
        and not report["errors"]
        and all(x["status"] == "passed" for x in report["tested_files"])
        else "failed"
    )
    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
        print(f"Report written to {args.output}")
    print(rendered)
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
