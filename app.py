import streamlit as st

from langchain_community.vectorstores import FAISS
from langchain_ollama import ChatOllama
from langchain_ollama import OllamaEmbeddings

# Page title
st.title("Regulatory Document Intelligence System")

# LLM
llm = ChatOllama(
    model="llama3.2:3b"
)

# Embeddings
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Load vector DB
vectorstore = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

# Retriever
retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)

# User input
query = st.text_input(
    "Ask a regulatory question"
)

if query:

    # Retrieve docs
    docs = retriever.invoke(query)

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
    Answer ONLY from the context below.

    Context:
    {context}

    Question:
    {query}
    """

    response = llm.invoke(prompt)

    st.subheader("Answer")

    st.write(response.content)