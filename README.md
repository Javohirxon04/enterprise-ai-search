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

# 🚀 Future Improvements

- Authentication
- PostgreSQL Memory
- Hybrid Search (BM25 + Vector Search)
- Reranking
- React Frontend
- Docker Compose
- CI/CD
- Deployment
- Multi-user Support

---

# 👨‍💻 Author

**Javohirxon Bashirov**

GitHub

https://github.com/Javohirxon04

---

# ⭐ Support

If you like this project, please consider giving it a ⭐ on GitHub.
