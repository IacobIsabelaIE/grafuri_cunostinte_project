# app.py
import streamlit as st
from graph_db_connection import query_graphdb
from llm_conversation import triples_to_text, answer_question

st.set_page_config(page_title="Knowledge Graph Q&A", page_icon="🎥")

st.title("🎥 Movie Chatbot")
st.markdown("Ask me anything! `I promise I won't lie` 😆")

question = st.text_input("Enter your question:")

if question:
    keywords = [kw.strip() for kw in question.lower().replace("?", "").split() if len(kw) > 3]
    st.markdown(f"🔍 **Searching GraphDB using keywords:** `{keywords}`")

    with st.spinner("Querying GraphDB..."):
        triples = query_graphdb(keywords)

    if not triples:
        st.error("No relevant information found in the knowledge graph.")
    else:
        with st.expander("📚 Retrieved Triples"):
            for s, p, o in triples:
                st.markdown(f"`{s}` → `{p}` → `{o}`")

        context = triples_to_text(triples)

        with st.expander("⭐ Context passed to LLM"):
            st.text(context)

        with st.spinner("Generating answer with LLM..."):
            answer = answer_question(question, context)

        st.success("Answer")
        st.markdown(f"**{answer}**")
