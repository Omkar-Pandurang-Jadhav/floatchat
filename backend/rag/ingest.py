from sentence_transformers import SentenceTransformer
from chromadb import PersistentClient
import os
import uuid
import re

BASE_DIR = os.path.join(os.path.dirname(__file__), "documents")
DB_DIR = os.path.join(os.path.dirname(__file__), "chroma_db")
COLLECTION_NAME = "argo_docs"


def smart_chunk(text: str):
    """
    Create semantic chunks:
    - Split by sentences
    - Remove very short noise lines
    """
    sentences = re.split(r"(?<=[.!?])\s+", text)
    return [s.strip() for s in sentences if len(s.strip()) > 25]


def ingest_documents():
    print("📥 Starting ARGO document ingestion...")

    model = SentenceTransformer("all-MiniLM-L6-v2")

    client = PersistentClient(path=DB_DIR)
    collection = client.get_or_create_collection(COLLECTION_NAME)

    docs = []

    for file in os.listdir(BASE_DIR):
        if file.endswith(".txt"):
            with open(os.path.join(BASE_DIR, file), encoding="utf-8") as f:
                text = f.read()
                chunks = smart_chunk(text)
                docs.extend(chunks)

    if not docs:
        print("⚠️ No documents found.")
        return

    print(f"📄 Found {len(docs)} semantic chunks")

    embeddings = model.encode(docs, show_progress_bar=True)

    collection.add(
        documents=docs,
        embeddings=embeddings.tolist(),
        ids=[str(uuid.uuid4()) for _ in docs]
    )

    print(f"✅ Ingested {len(docs)} documents into ChromaDB")
    print(f"📂 Stored at: {DB_DIR}")


if __name__ == "__main__":
    ingest_documents()
