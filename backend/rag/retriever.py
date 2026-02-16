from sentence_transformers import SentenceTransformer
from chromadb import PersistentClient
import os

DB_DIR = os.path.join(os.path.dirname(__file__), "chroma_db")
COLLECTION_NAME = "argo_docs"

model = SentenceTransformer("all-MiniLM-L6-v2")


def retrieve_context(query: str, k: int = 3):
    client = PersistentClient(path=DB_DIR)
    collection = client.get_collection(COLLECTION_NAME)

    query_embedding = model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k,
        include=["documents", "distances"]
    )

    documents = results.get("documents", [[]])[0]
    distances = results.get("distances", [[]])[0]

    # 🔥 Pair docs with distance and sort by relevance
    ranked = sorted(
        zip(documents, distances),
        key=lambda x: x[1]  # smaller distance = more relevant
    )

    return [doc for doc, _ in ranked]
