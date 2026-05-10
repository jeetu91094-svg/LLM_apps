from langchain_community.vectorstores import FAISS
from langchain_ollama import ChatOllama
from langchain_ollama import OllamaEmbeddings

# Load LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

# Load embedding model
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Load FAISS vector DB
vectorstore = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

# Create retriever
retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)

print("\nRegulatory RAG Assistant Ready!")
print("Type 'exit' to quit\n")

while True:

    query = input("Ask Question: ")

    if query.lower() == "exit":
        break

    # Retrieve relevant chunks
    docs = retriever.invoke(query)

    # Combine context
    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    # Prompt
    prompt = f"""
    You are a regulatory compliance assistant.

    Answer ONLY from the context below.

    Context:
    {context}

    Question:
    {query}
    """

    # LLM response
    response = llm.invoke(prompt)

    print("\nAnswer:\n")

    print(response.content)

    print("\n" + "="*50 + "\n")