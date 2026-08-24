from pathlib import Path
from pypdf import PdfReader
from .config import DOCUMENTS_DIR

SUPPORTED_EXTENSIONS = {".txt", ".md", ".pdf"}

def read_document(path: Path) -> str:
    if path.suffix.lower() in {".txt", ".md"}:
        return path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".pdf":
        reader = PdfReader(str(path))
        return "\n\n".join((page.extract_text() or "") for page in reader.pages)
    raise ValueError("Unsupported file type")

def load_documents():
    docs = []
    for path in DOCUMENTS_DIR.glob("*"):
        if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue
        text = read_document(path).strip()
        if text:
            docs.append({"name": path.name, "text": text})
    return docs

def list_document_files():
    return [
        {"name": p.name, "type": p.suffix.lower().lstrip("."), "size": p.stat().st_size}
        for p in sorted(DOCUMENTS_DIR.glob("*"))
        if p.suffix.lower() in SUPPORTED_EXTENSIONS
    ]
