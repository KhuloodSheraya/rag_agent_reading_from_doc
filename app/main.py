from pathlib import Path
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from .config import DOCUMENTS_DIR
from .loader import list_document_files, SUPPORTED_EXTENSIONS
from .rag import ask, build_index

app = FastAPI(title="AI RAG Assistant", version="4.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5501", "http://localhost:5501"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AskRequest(BaseModel):
    question: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/documents")
def documents():
    return {"documents": list_document_files()}

@app.post("/index")
def index_documents():
    return {"status": "ok", "chunks_indexed": build_index()}

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    filename = Path(file.filename or "").name
    suffix = Path(filename).suffix.lower()
    if suffix not in SUPPORTED_EXTENSIONS:
        raise HTTPException(400, "Only PDF, TXT, and Markdown files are supported.")
    DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)
    destination = DOCUMENTS_DIR / filename
    destination.write_bytes(await file.read())
    try:
        count = build_index()
    except Exception as exc:
        destination.unlink(missing_ok=True)
        raise HTTPException(500, f"Indexing failed: {exc}")
    return {
        "status": "ok",
        "filename": filename,
        "chunks_indexed": count,
        "documents": list_document_files(),
    }

@app.post("/ask")
def ask_question(request: AskRequest):
    return ask(request.question)
