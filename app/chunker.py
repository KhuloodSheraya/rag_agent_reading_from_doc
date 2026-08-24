from .config import CHUNK_SIZE, CHUNK_OVERLAP

def chunk_text(text, size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    text = text.strip()
    if not text:
        return []
    chunks, start = [], 0
    while start < len(text):
        end = min(start + size, len(text))
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end == len(text):
            break
        start = max(0, end - overlap)
    return chunks

def chunk_documents(documents):
    items = []
    for document in documents:
        for index, chunk in enumerate(chunk_text(document["text"])):
            items.append({
                "id": f"{document['name']}-{index}",
                "document": document["name"],
                "chunk": index,
                "text": chunk,
            })
    return items
