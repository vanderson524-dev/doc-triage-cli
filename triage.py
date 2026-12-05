import argparse
import json
import re
from pathlib import Path
from pypdf import PdfReader


def extract_pdf_data(file_path: Path) -> dict:
    reader = PdfReader(str(file_path))
    pages_content = []
    full_text = []

    for idx, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        pages_content.append({"page": idx, "char_count": len(text)})
        full_text.append(text)

    combined_text = "\n".join(full_text)

    # Extract common structured entities (dates and currency values)
    dates = sorted(set(re.findall(r"\b\d{2}/\d{2}/\d{4}\b", combined_text)))
    amounts = sorted(set(re.findall(r"(?:R\$|\$|EUR)\s?\d+(?:[.,]\d{3})*(?:[.,]\d{2})?", combined_text)))

    return {
        "file_name": file_path.name,
        "total_pages": len(reader.pages),
        "total_characters": len(combined_text),
        "detected_dates": dates,
        "detected_amounts": amounts,
        "pages_summary": pages_content,
        "preview": combined_text[:500].strip(),
    }


def to_markdown(data: dict) -> str:
    lines = [
        f"# Document Triage Report: {data['file_name']}",
        f"- **Total Pages:** {data['total_pages']}",
        f"- **Total Characters:** {data['total_characters']}",
        f"- **Detected Dates:** {', '.join(data['detected_dates']) or 'None'}",
        f"- **Detected Monetary Values:** {', '.join(data['detected_amounts']) or 'None'}",
        "\n## Content Preview",
        f"```text\n{data['preview']}\n```",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Automated PDF triage and structured data extraction.")
    parser.add_argument("pdf_path", type=Path, help="Path to the input PDF file")
    parser.add_argument("--format", choices=["json", "md"], default="json", help="Output format")
    parser.add_argument("--output", type=Path, help="Optional output file path")
    args = parser.parse_args()

    if not args.pdf_path.exists():
        raise FileNotFoundError(f"File not found: {args.pdf_path}")

    result = extract_pdf_data(args.pdf_path)
    formatted = json.dumps(result, indent=2, ensure_ascii=False) if args.format == "json" else to_markdown(result)

    if args.output:
        args.output.write_text(formatted, encoding="utf-8")
        print(f"Report saved to {args.output}")
    else:
        print(formatted)


if __name__ == "__main__":
    main()
