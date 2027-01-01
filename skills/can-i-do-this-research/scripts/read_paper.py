"""Extract local PDF text and link destinations for inspection by the agent."""

import argparse
from pathlib import Path
from urllib.parse import urlsplit

import pymupdf


def extract(source: Path, output: Path) -> list[int]:
    if source.resolve() == output.resolve() or output.suffix.lower() != ".txt":
        raise ValueError("Choose a separate .txt output path")
    sparse = []
    chunks = []
    with pymupdf.open(source) as pdf:
        if not pdf.is_pdf or pdf.needs_pass or not len(pdf):
            raise ValueError("Expected an accessible PDF with at least one page")
        for index, page in enumerate(pdf, start=1):
            text = page.get_text("text").strip()
            if len("".join(text.split())) < 100 or text.count("\ufffd") > 5:
                sparse.append(index)
            chunks.append(f"\n--- Page {index} ---\n{text}\n")
            links = []
            for link in page.get_links():
                uri = link.get("uri", "")
                if not uri or not uri.lower().startswith(("https://", "http://")):
                    continue
                try:
                    parsed = urlsplit(uri)
                    if parsed.hostname and not parsed.username and uri not in links:
                        links.append(uri)
                except ValueError:
                    continue
            if links:
                chunks.append("\nLink targets (unverified)\n" + "\n".join(links) + "\n")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("".join(chunks), encoding="utf-8")
    return sparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("-o", "--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        sparse = extract(args.pdf, args.output)
    except (OSError, ValueError, RuntimeError) as error:
        parser.error(str(error))
    if sparse:
        print("Inspect visually or with OCR:", ", ".join(map(str, sparse)))
    print(args.output)


if __name__ == "__main__":
    main()
