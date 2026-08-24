from app.vector_store import InMemoryVectorStore

def test_cosine_similarity():
    assert round(InMemoryVectorStore.cosine_similarity([1,0],[1,0]),2) == 1.0
