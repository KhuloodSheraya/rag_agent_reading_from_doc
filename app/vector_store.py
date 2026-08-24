import math
from .ollama import embed

class InMemoryVectorStore:
    def __init__(self):
        self.items = []

    @staticmethod
    def cosine_similarity(a, b):
        dot = sum(x*y for x, y in zip(a, b))
        na = math.sqrt(sum(x*x for x in a))
        nb = math.sqrt(sum(y*y for y in b))
        return 0.0 if na == 0 or nb == 0 else dot/(na*nb)

    def build(self, chunks):
        self.items = [{**c, "embedding": embed(c["text"])} for c in chunks]
        return len(self.items)

    def search(self, query, top_k=4):
        q = embed(query)
        out = []
        for item in self.items:
            out.append({
                "document": item["document"],
                "chunk": item["chunk"],
                "text": item["text"],
                "score": round(self.cosine_similarity(q, item["embedding"]), 3),
            })
        out.sort(key=lambda x: x["score"], reverse=True)
        return out[:top_k]
