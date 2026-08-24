from .chunker import chunk_documents
from .config import TOP_K
from .loader import load_documents
from .ollama import chat
from .vector_store import InMemoryVectorStore

vector_store = InMemoryVectorStore()

def is_arabic(text):
    return any("\u0600" <= c <= "\u06FF" for c in text)

def build_index():
    return vector_store.build(chunk_documents(load_documents()))

def retrieve(question):
    if not vector_store.items:
        build_index()
    return vector_store.search(question, TOP_K)

def generate_answer(question, matches):
    context = "\n\n".join(
        f"[Source: {m['document']} | chunk {m['chunk']}]\n{m['text']}"
        for m in matches
    )
    language = "Respond in Arabic." if is_arabic(question) else "Respond in English."
    system = f"""You are a Retrieval-Augmented Generation knowledge assistant.
Answer only from the provided context.
{language}
Do not invent facts.
If the answer is unsupported by the context, say so clearly.
Keep the answer concise and useful."""
    return chat(system, f"Context:\n{context}\n\nQuestion:\n{question}")

def ask(question):
    matches = retrieve(question)
    return {
        "answer": generate_answer(question, matches),
        "sources": [
            {"document": m["document"], "chunk": m["chunk"], "score": m["score"]}
            for m in matches
        ]
    }
