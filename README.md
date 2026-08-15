# Enterprise RAG Assistant

An enterprise-style Retrieval-Augmented Generation (RAG) application built with Python, FastAPI, FAISS and Google Gemini.

## Architecture

```text
Documents
    ↓
Document Loading
    ↓
Text Chunking
    ↓
Embeddings
    ↓
FAISS Vector Store
    ↓
Top-K Retrieval
    ↓
Relevant Context
    ↓
Google Gemini
    ↓
Grounded Answer + Sources

Features
Document ingestion and text chunking
Semantic embeddings using Google Gemini
FAISS vector search
Top-K document retrieval
Grounded LLM responses
Source attribution
FastAPI REST API
Request validation and error handling
Persistent FAISS vector store
Basic evaluation harness
Application logging
Docker support
Tech Stack
Python
FastAPI
FAISS
NumPy
Google Gemini
Uvicorn
Docker
API
Health Check

GET /health

Ask Question

POST /ask

Example request:

{
  "question": "What is FastAPI?"
}

Example response:

{
  "question": "What is FastAPI?",
  "answer": "Based on the provided documents...",
  "sources": [
    "fastapi.txt"
  ]
}
Evaluation

The project includes a basic evaluation harness that checks whether expected source documents are retrieved for representative questions.

Initial evaluation:

4/4 tests passed.

Running Locally
pip install -r requirements.txt
python -m uvicorn app.api:app --reload

Open:

http://localhost:8000/docs

Docker

A Dockerfile is included for containerized deployment.

docker build -t enterprise-rag-assistant .
docker run --rm -p 8000:8000 --env-file .env enterprise-rag-assistant
Project Structure
enterprise-rag-assistant/
│
├── app/
│   ├── api.py
│   ├── embeddings.py
│   ├── evaluation.py
│   ├── generator.py
│   ├── logging_config.py
│   ├── rag.py
│   ├── reader.py
│   ├── retriever.py
│   ├── splitter.py
│   └── vector_store.py
│
├── documents/
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
└── README.md


```
