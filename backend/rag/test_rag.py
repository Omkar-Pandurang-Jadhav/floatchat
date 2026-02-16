from backend.rag.rag_pipeline import answer_with_rag

if __name__ == "__main__":
    q1 = "What is an ARGO float?"
    q2 = "What variables does ARGO measure?"

    print("\nQ:", q1)
    print(answer_with_rag(q1)["message"])

    print("\nQ:", q2)
    print(answer_with_rag(q2)["message"])
