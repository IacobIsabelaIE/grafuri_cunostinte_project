from langchain_openai import ChatOpenAI



def triples_to_text(triples):
    return "\n".join([f"{s} --[{p}]--> {o}" for s, p, o in triples])


def answer_question(question, context):
    llm = ChatOpenAI(model="gpt-4o")

    prompt = f"""
You are a question answering assistant using a knowledge graph.

Context:
{context}

Question:
{question}

Answer:
"""
    return llm.invoke(prompt).content.strip()



