from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass
from html import unescape
from html.parser import HTMLParser
from pathlib import Path

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]


@dataclass
class Source:
    category: str
    url: str
    raw_path: str


SOURCES = [
    Source("official_jhep", "https://jhep.sissa.it/jhep/help/JHEP/JHEP_author.jsp", "resources/raw/official_jhep/JHEP_author.jsp.html"),
    Source("official_jhep", "https://jhep.sissa.it/jhep/help/JHEP_TeXclass.jsp", "resources/raw/official_jhep/JHEP_TeXclass.jsp.html"),
    Source("official_jhep", "https://jhep.sissa.it/jhep/help/helpLoader.jsp?pgType=submissionFAQ", "resources/raw/official_jhep/submissionFAQ.html"),
    Source("official_jhep", "https://jhep.sissa.it/jhep/help/keywordsList.jsp", "resources/raw/official_jhep/keywordsList.jsp.html"),
    Source("official_jhep", "https://jhep.sissa.it/jhep/help/JHEP/TeXclass/DOCS/JHEP-author-manual.pdf", "resources/raw/official_jhep/JHEP-author-manual.pdf"),
    Source("official_jhep", "https://jhep.sissa.it/jhep/help/JHEP/TeXclass/DOCS/jheppub.sty", "resources/raw/official_jhep/jheppub.sty"),
    Source("official_jhep", "https://jhep.sissa.it/jhep/help/JHEP/TeXclass/DOCS/JHEP.bst", "resources/raw/official_jhep/JHEP.bst"),
    Source("official_jhep", "https://jhep.sissa.it/jhep/help/JHEP/TeXclass/DOCS/example.tar.gz", "resources/raw/official_jhep/example.tar.gz"),
    Source("official_jhep", "https://jhep.sissa.it/jhep/help/JHEP/TeXclass/DOCS/JHEP-author-doc.tar.gz", "resources/raw/official_jhep/JHEP-author-doc.tar.gz"),
    Source("public_peer_review", "https://scipost.org/SciPostPhysCommRep/refereeing", "resources/raw/public_peer_review/SciPostPhysCommRep_refereeing.html"),
    Source("public_peer_review", "https://scipost.org/SciPostPhysRev/refereeing", "resources/raw/public_peer_review/SciPostPhysRev_refereeing.html"),
    Source("public_peer_review", "https://scipost.org/SciPostPhysCodeb/refereeing", "resources/raw/public_peer_review/SciPostPhysCodeb_refereeing.html"),
    Source("public_peer_review", "https://f1000research.com/about", "resources/raw/public_peer_review/F1000Research_about.html"),
]


class TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []

    def handle_data(self, data: str) -> None:
        text = data.strip()
        if text:
            self.parts.append(text)

    def get_text(self) -> str:
        return "\n".join(self.parts)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def normalize_text(text: str) -> str:
    text = unescape(text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def extract_html_to_text(path: Path) -> str:
    parser = TextExtractor()
    parser.feed(path.read_text(encoding="utf-8", errors="ignore"))
    return normalize_text(parser.get_text())


def extract_pdf_to_text(path: Path) -> str:
    reader = PdfReader(str(path))
    pages = []
    for i, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        text = text.replace("\x00", " ").strip()
        pages.append(f"[page {i}]\n{text}")
    return normalize_text("\n\n".join(pages))


def write_text(raw_path: str, text: str) -> str:
    raw = Path(raw_path)
    rel = raw.relative_to("resources/raw")
    out = ROOT / "resources" / "extracted" / rel.parent / f"{rel.name}.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    return str(out.relative_to(ROOT)).replace("\\", "/")


def status_for_text(text: str) -> str:
    low = text.lower()
    if "making sure you're not a bot!" in low or "protected by anubis" in low:
        return "blocked_by_challenge"
    return "ok"


def main() -> None:
    manifest = []
    for source in SOURCES:
        path = ROOT / source.raw_path
        if not path.exists():
            continue

        entry = {
            "category": source.category,
            "url": source.url,
            "raw_path": source.raw_path.replace("\\", "/"),
            "sha256": sha256(path),
            "size_bytes": path.stat().st_size,
        }

        suffix = path.suffix.lower()
        if suffix == ".html":
            text = extract_html_to_text(path)
            entry["status"] = status_for_text(text)
            entry["extracted_text_path"] = write_text(source.raw_path, text)
        elif suffix == ".pdf":
            text = extract_pdf_to_text(path)
            entry["status"] = "ok"
            entry["extracted_text_path"] = write_text(source.raw_path, text)
        else:
            entry["status"] = "ok"

        manifest.append(entry)

    out = ROOT / "resources" / "source_manifest.json"
    out.write_text(json.dumps(manifest, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
