import requests
from .config import OLLAMA_BASE_URL, OLLAMA_MODEL, OLLAMA_EMBED_MODEL

def embed(text):
    r = requests.post(
        f"{OLLAMA_BASE_URL}/api/embeddings",
        json={"model": OLLAMA_EMBED_MODEL, "prompt": text},
        timeout=90
    )
    r.raise_for_status()
    embedding = r.json().get("embedding")
    if not embedding:
        raise RuntimeError("No embedding returned by Ollama")
    return embedding

def chat(system_prompt, user_prompt):
    r = requests.post(
        f"{OLLAMA_BASE_URL}/api/chat",
        json={
            "model": OLLAMA_MODEL,
            "stream": False,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "options": {"temperature": 0.1},
        },
        timeout=120
    )
    r.raise_for_status()
    return r.json()["message"]["content"].strip()
