# RAG-Based Question Answering System

## 🚀 Overview

This project implements a Retrieval-Augmented Generation (RAG) system that allows users to upload documents and ask questions based on those documents.

The system retrieves relevant information using vector search and generates answers using an LLM.

---

## 🧠 Architecture

Upload → Chunk → Embed → FAISS → Query → Retrieve → LLM → Answer

---

## ⚙️ Tech Stack

* FastAPI
* FAISS (Vector Database)
* SentenceTransformers (Embeddings)
* Groq API (LLM - LLaMA 3.1)
* SlowAPI (Rate Limiting)

---

## 📂 Features

* Upload PDF and TXT documents
* Automatic chunking and embedding
* Vector similarity search
* LLM-based answer generation
* Background document processing
* Rate-limited API

---

## 📦 Setup Instructions

### 1. Clone Repository

```bash
git clone <your-repo-link>
cd rag-system
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Set API Key

Create `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

### 5. Run Server

```bash
uvicorn app.main:app --reload
```

---

## 📡 API Endpoints

### 1. Health Check

GET `/`

---

### 2. Upload Document

POST `/upload`

Body → form-data
Key: `file`

---

### 3. Ask Question

POST `/ask`

```json
{
  "question": "What is AI?"
}
```

---

## 🧪 Example Flow

1. Upload a document
2. Wait for processing
3. Ask a question
4. Receive answer based on document

---

## 📊 Design Decisions

### 🔹 Chunk Size

* Used 500 characters with 50 overlap
* Balances context and retrieval accuracy

---

### 🔹 Retrieval Failure Case

* When information is split across chunks, retrieval may return incomplete context

---

### 🔹 Metric Tracked

* Latency of query response
* Helps measure system performance

---

## ⚠️ Limitations

* Works best with text-based PDFs
* No OCR support
* Context size limited

---

## 🚀 Future Improvements

* Add OCR support
* Improve chunking strategy
* Add UI frontend
* Add caching layer

---

## 👨‍💻 Author

Sanjan Kumar
