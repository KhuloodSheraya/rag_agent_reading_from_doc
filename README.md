# AI RAG Assistant

A local Retrieval-Augmented Generation (RAG) assistant that allows users to upload documents and ask questions about their content using a locally running LLM.

The system retrieves relevant document chunks using semantic similarity and provides grounded answers with source references.

## ✨ Features

- Upload PDF, TXT, and Markdown documents
- Automatic text extraction and chunking
- Local embeddings using Ollama
- Semantic vector similarity search
- Retrieval-Augmented Generation (RAG)
- Source references with similarity scores
- Arabic and English question support
- Local LLM inference using Qwen
- FastAPI backend
- Interactive web interface
- Fully local processing

## 🧠 How It Works

```text
Document Upload
      ↓
Text Extraction
      ↓
Chunking
      ↓
Ollama Embeddings
      ↓
Vector Store
      ↓
User Question
      ↓
Semantic Retrieval
      ↓
Relevant Chunks
      ↓
Qwen LLM
      ↓
Grounded Answer + Sources
```

## 🛠 Tech Stack

**Backend**
- Python
- FastAPI
- Pydantic

**AI / RAG**
- Ollama
- Qwen
- nomic-embed-text
- Cosine Similarity
- In-Memory Vector Store

**Frontend**
- HTML
- CSS
- JavaScript

## 📁 Project Structure

```text
app/
├── __init__.py
├── chunker.py
├── cli.py
├── config.py
├── loader.py
├── main.py
├── ollama.py
├── rag.py
└── vector_store.py

data/
└── documents/

frontend/
├── index.html
├── style.css
└── app.js

tests/
├── test_chunker.py
└── test_vector_store.py
```

## 📸 Screenshot

![AI RAG Assistant](screenshots/rag-assistant.png)

The interface allows users to upload documents, query the local knowledge base, and inspect the sources retrieved for each answer.

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd rag_agent_reading_from_doc
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Download the Ollama models

```powershell
ollama pull qwen3:8b
ollama pull nomic-embed-text
```

Make sure Ollama is running before starting the backend.

### 5. Start the backend

```powershell
python -m uvicorn app.main:app --reload --port 8000
```

API:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Start the frontend

Open another terminal:

```powershell
cd frontend
python -m http.server 5501
```

Then open:

```text
http://127.0.0.1:5501
```

##  Using the Knowledge Base

Click **+ Upload** and select a supported document:

```text
PDF
TXT
Markdown
```

After uploading, the application automatically:

```text
Extracts text
→ Splits it into chunks
→ Generates embeddings
→ Builds the vector index
→ Makes the document searchable
```

You can then ask questions such as:

```text
What is the refund policy?

How long does support take to respond?

ما هي سياسة الاسترجاع؟
```

The assistant retrieves the most relevant chunks before sending the context to the local LLM.

## Source Retrieval

Each answer includes the document chunks used during retrieval along with their similarity scores.

This makes it possible to see which parts of the knowledge base were used to generate the response.

## Local AI

The RAG pipeline and LLM run locally through Ollama.

Documents do not need to be sent to an external LLM API, making the architecture suitable for experimenting with private internal knowledge bases.

## Demo

A short demo recording showing:

**Document Upload → Automatic Indexing → Question → Retrieval → Answer → Sources**

https://drive.google.com/file/d/1n1U7vqnX8FGmH-ryG_RpkTEntb200vGg/view?usp=sharing

##  Future Improvements

- Persistent vector storage
- Multiple knowledge bases
- Conversation history
- Document deletion and re-indexing
- Authentication
- Streaming responses
- Docker deployment
- Cloud deployment option

##  Author

**Khulood Sheraya**

Full Stack & Flutter Developer  
AI Agents · RAG · Local LLMs