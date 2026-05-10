Regulatory Document Intelligence System (RAG)

A Retrieval-Augmented Generation (RAG) application built using LangChain, Ollama, and FAISS to enable semantic querying across regulatory and policy documents using locally hosted LLMs.

Features
PDF document ingestion
Text chunking and preprocessing
Local embedding generation using Ollama
FAISS vector similarity search
Retrieval-Augmented Generation (RAG)
Natural language querying
Locally hosted LLM inference
Streamlit web interface
Tech Stack
Component	Technology
LLM	Llama 3.2 via Ollama
Framework	LangChain
Embeddings	nomic-embed-text
Vector DB	FAISS
UI	Streamlit
Language	Python
Architecture
PDF Documents
      ↓
Text Extraction
      ↓
Chunking
      ↓
Embeddings
      ↓
FAISS Vector Store
      ↓
Retriever
      ↓
LLM
      ↓
Grounded Answers
Installation
Clone Repository
git clone <your_repo_url>
cd regulatory-document-intelligence-rag
Create Virtual Environment
python -m venv venv
Activate Environment
Windows
venv\Scripts\activate
Install Dependencies
pip install -r requirements.txt
Pull Ollama Models
ollama pull llama3.2:3b
ollama pull nomic-embed-text
Run Ollama
ollama serve
Ingest Documents

Place PDFs inside:

/data

Run:

python ingest.py
Run Chatbot
python chatbot.py
Run Streamlit UI
streamlit run app.py
Example Questions
What are Basel III capital requirements?
What are RBI KYC obligations?
What are AML compliance requirements?
Resume Impact

This project demonstrates:

Retrieval-Augmented Generation (RAG)
LangChain orchestration
Vector databases and semantic search
Local LLM deployment
Enterprise AI architecture
Financial compliance AI workflows
Future Improvements
Conversational memory
Multi-document upload
Source citation display
Hybrid retrieval
Reranking
Cloud deployment