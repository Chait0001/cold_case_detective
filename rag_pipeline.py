from vector_store import search

def answer_question(question):
    retrieved_docs = search(question)

    answer_parts = []

    for doc in retrieved_docs:
        source = doc["source"]
        content = doc["content"].strip()

        answer_parts.append(f"According to {source}, {content}")

    final_answer = "\n\n".join(answer_parts)

    return final_answer


if __name__ == "__main__":
    question = "What vehicle was outside and what did forensics find?"
    answer = answer_question(question)
    print("\n--- Final Detective Answer ---\n")
    print(answer)

