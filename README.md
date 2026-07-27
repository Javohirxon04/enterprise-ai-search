# 🚀 Enterprise AI Search

AI-powered Enterprise Document Search System built with **FastAPI**, **Qdrant**, **Sentence Transformers**, **Groq Llama 3.3**, and **Retrieval-Augmented Generation (RAG)**.

## ✨ Features

- 📄 Upload documents (TXT, PDF, DOCX, XLSX)
- 🔍 Semantic document search
- 🤖 AI-powered chat over uploaded documents
- 🧠 Conversation memory
- 📚 Source citation (file name + chunk + score)
- ⚡ FastAPI REST API
- 🗄️ Qdrant Vector Database
- 🧩 Sentence Transformers embeddings
- 🚀 Groq LLM integration

---

## 🏗️ Tech Stack

- Python
- FastAPI
- Qdrant
- Sentence Transformers
- Groq API
- Pydantic
- Uvicorn

---

## 📂 Project Structure

backend/
├── api/
├── document_processor/
├── embeddings/
├── llm/
├── schemas/
├── services/
├── vector_store/
└── main.py

---

## 🚀 Installation

```bash
git clone https://github.com/Javohirxon04/enterprise-ai-search.git
cd enterprise-ai-search
```

Create virtual environment:

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create `.env`

```env
GROQ_API_KEY=your_api_key
```

Run the server:

```bash
uvicorn backend.app.main:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /upload | Upload document |
| POST | /search | Semantic search |
| POST | /chat | Chat with documents |
| GET | /documents | List uploaded documents |
| DELETE | /documents | Delete documents |
| GET | /chat/history/{conversation_id} | Get conversation history |
| DELETE | /chat/history/{conversation_id} | Clear conversation history |

---

## 🧠 Architecture

User

↓

FastAPI

↓

Sentence Transformers

↓

Qdrant

↓

Groq LLM

↓

Answer + Sources

---

## 📌 Example Response

```json
{
  "answer": "Machine Learning is used to create embeddings.",
  "sources": [
    {
      "file_name": "enterprise_ai_search.txt",
      "chunk_id": 1,
      "score": 0.4988
    }
  ]
}
```

---

## 📈 Future Improvements

- React Frontend
- Authentication
- Streaming responses
- Hybrid Search (BM25 + Vector Search)
- Docker Compose
- Kubernetes Deployment

---

## 👨‍💻 Author

**Javohirxon Bashirov**

GitHub:
https://github.com/Javohirxon04