from backend.rag.retriever import retrieve_context


def answer_with_rag(query: str) -> dict:
    docs = retrieve_context(query, k=3)

    if not docs:
        return {
            "type": "text",
            "message": "I couldn't find relevant documentation."
        }

    # ✅ Return ONLY the most relevant chunk
    return {
        "type": "text",
        "message": docs[0]
    }
