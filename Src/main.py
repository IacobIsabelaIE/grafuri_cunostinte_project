from graph_db_connection import query_graphdb
from llm_conversation import triples_to_text
from llm_conversation import answer_question


def main():
    question = input("Enter your question: ").strip()
    keywords = [kw.strip() for kw in question.lower().replace("?", "").split() if len(kw) > 3]

    print(f"\n Searching in GraphDB using keywords: {keywords}")
    triples = query_graphdb(keywords)

    if not triples:
        print("The source doesn't contain any relevant information.")
        return

    context = triples_to_text(triples)
    print("\n Retrieved Context:\n")
    print(context)
    answer = answer_question(question, context)
    print("\n Answer:\n", answer)


if __name__ == "__main__":
    main()