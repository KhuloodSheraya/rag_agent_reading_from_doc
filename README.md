# AI RAG Assistant

Modular local RAG assistant with document upload, automatic indexing, source retrieval, and a KnowledgeDesk browser UI.

## Features
- Upload PDF, TXT, Markdown
- Automatic indexing
- Ollama embeddings
- Pure-Python vector search
- Qwen local LLM
- Arabic/English
- Source attribution

## Install

```powershell
ollama pull qwen3:8b
ollama pull nomic-embed-text

python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 8000
```

Frontend:

```powershell
cd frontend
python -m http.server 5501
```

Open http://127.0.0.1:5501
