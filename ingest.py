import os
import time

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings

documents = []

print("Loading PDFs...\n")

# Load PDFs
for file in os.listdir("data"):

    if file.endswith(".pdf"):

        print(f"Loading {file}")

        loader = PyPDFLoader(f"data/{file}")

        docs = loader.load()

        documents.extend(docs)

print(f"\nLoaded {len(documents)} pages")

# Split into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)

print(f"\nCreated {len(chunks)} chunks")

# Embedding model
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)


print("\nCreating FAISS Vector DB...\n")

start = time.time()

texts = [doc.page_content for doc in chunks]

vectorstore = FAISS.from_texts(
    texts,
    embedding=embeddings
)

# Save locally
vectorstore.save_local("faiss_index")

end = time.time()

print("\nFAISS Vector DB created successfully!")

print(f"\nTime Taken: {end-start:.2f} seconds")