from app.chunker import chunk_text

def test_chunk_text():
    assert len(chunk_text("A"*1600,700,100)) >= 2
