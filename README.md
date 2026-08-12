# 🚀 Enterprise AI Search

> AI-powered Enterprise Document Search System built with **FastAPI**, **Qdrant Vector Database**, **Sentence Transformers**, and **Groq LLM**.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-REST_API-green)
![Qdrant](https://img.shields.io/badge/Qdrant-Vector_Database-red)
![Groq](https://img.shields.io/badge/Groq-LLM-orange)
![License](https://img.shields.io/badge/License-MIT-blue)

---

# 📖 Overview

Enterprise AI Search is an intelligent document search system that allows users to upload documents, index them into a vector database, and ask natural language questions.

The system performs semantic search using Sentence Transformers, retrieves relevant document chunks from Qdrant, and generates accurate answers using Groq LLM.

---

# ✨ Features

- 📄 Upload TXT documents
- 📑 Upload PDF documents
- 📝 Upload DOCX documents
- 📊 Upload XLSX documents
- ✂️ Automatic document chunking
- 🧠 Sentence Transformer embeddings
- ⚡ Qdrant Vector Search
- 🤖 Groq LLM integration
- 💬 Multi-turn Conversation Memory
- 📚 Source Citation
- 📈 Similarity Score
- ⚙️ REST API
- 📑 Interactive Swagger Documentation

---

# 🏗 Architecture

```text
                 User
                  │
                  ▼
          FastAPI REST API
                  │
        ┌─────────┴─────────┐
        │                   │
        ▼                   ▼
 Document Upload      AI Chat Request
        │                   │
        ▼                   ▼
 Document Processor    Conversation Memory
        │
        ▼
 Chunking
        │
        ▼
 Sentence Transformers
        │
        ▼
 Qdrant Vector Database
        │
        ▼
 Relevant Context
        │
        ▼
 Groq LLM
        │
        ▼
 Final AI Answer
```

---

# 🛠 Tech Stack

| Technology            | Purpose              |
| --------------------- | -------------------- |
| Python                | Programming Language |
| FastAPI               | REST API             |
| Qdrant                | Vector Database      |
| Sentence Transformers | Embeddings           |
| Groq                  | Large Language Model |
| Docker                | Containerization     |
| Uvicorn               | ASGI Server          |
| Pydantic              | Data Validation      |

---

# 📂 Project Structure

```text
enterprise-ai-search/

backend/
│
├── app/
│   ├── api/
│   ├── document_processor/
│   ├── embeddings/
│   ├── llm/
│   ├── schemas/
│   ├── services/
│   ├── vector_store/
│   └── main.py
│
tests/
│
uploads/
│
README.md
requirements.txt
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/Javohirxon04/enterprise-ai-search.git

cd enterprise-ai-search
```

## Create Virtual Environment

```bash
python -m venv venv
```

Windows

```bash
venv\Scripts\activate
```

Linux

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Qdrant

```bash
docker run -p 6333:6333 qdrant/qdrant
```

---

## Configure Environment

Create a `.env` file.

```env
GROQ_API_KEY=YOUR_API_KEY
```

---

## Run Application

```bash
uvicorn backend.app.main:app --reload
```

Swagger UI

```
http://127.0.0.1:8000/docs
```

---

# 📡 API Endpoints

| Method | Endpoint           | Description          |
| ------ | ------------------ | -------------------- |
| POST   | /upload            | Upload document      |
| POST   | /search            | Semantic Search      |
| POST   | /chat              | AI Chat              |
| GET    | /chat/history/{id} | Conversation History |
| DELETE | /chat/history/{id} | Clear History        |
| GET    | /documents         | List Documents       |
| DELETE | /documents         | Delete Documents     |

---

# 🔍 Example Chat Request

```json
{
  "conversation_id": "javohir",
  "question": "What is Machine Learning?"
}
```

Response

```json
{
  "answer": "Machine Learning is used to create embeddings.",
  "sources": [
    {
      "file_name": "enterprise_ai_search.txt",
      "chunk_id": 1,
      "score": 0.49
    }
  ]
}
```

---

# 📸 Screenshots

Coming Soon

- Swagger UI
- Upload API
- Search API
- Chat API

---

# ✅ Done

- Hybrid Search (BM25 + Vector Search)
- Persistent Chat Memory (SQLite)
- React Frontend
- Docker Compose
- CI/CD (GitHub Actions, with a Qdrant service container)
- Department-based access filtering *(soft — client-declared, not real authentication; see below)*

# 🚀 Future Improvements

- Real Authentication (login + JWT) — the current department filter trusts the
  client to declare its own department and does not verify identity. It is
  useful for organizing search by team, but it is **not** a security boundary.
- PostgreSQL/Redis for conversation memory (currently SQLite — fine for
  single-instance deployments, not for horizontally-scaled ones)
- Reranking (cross-encoder) for even sharper top results
- Production deployment (cloud hosting, HTTPS, secrets management)
- Multi-user support (accounts, per-user conversation history)

---

# 👨‍💻 Author

**Javohirxon Bashirov**

GitHub

https://github.com/Javohirxon04

---

# ⭐ Support

If you like this project, please consider giving it a ⭐ on GitHub.
