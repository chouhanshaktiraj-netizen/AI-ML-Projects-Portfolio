<div align="center">

# 🤖 RAG Chatbot for Financial Report Question Answering

### A Retrieval-Augmented Generation (RAG) Chatbot that answers questions about financial reports using **FastAPI**, **FAISS**, **Sentence Transformers**, and **Google Gemini AI**.

<p align="center">

![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Web%20API-009688?logo=fastapi)
![FAISS](https://img.shields.io/badge/FAISS-Vector%20Search-blue)
![Gemini](https://img.shields.io/badge/Google-Gemini-orange?logo=google)
![Sentence Transformers](https://img.shields.io/badge/Sentence--Transformers-Embeddings-green)
![License](https://img.shields.io/badge/License-MIT-brightgreen)
![Status](https://img.shields.io/badge/Status-Completed-success)

</p>

</div>

---

# 📖 Project Overview

This project implements a **Retrieval-Augmented Generation (RAG)** chatbot capable of answering questions about financial reports using semantic search and Large Language Models.

Instead of relying only on the LLM's knowledge, the chatbot first retrieves the most relevant document chunks from a vector database using **FAISS** and **Sentence Transformers**, then passes those chunks to **Google Gemini AI** to generate accurate, source-grounded responses.

The default implementation indexes Amazon's quarterly report, but it can easily be adapted for any PDF or HTML document.

---

# 🎯 Objectives

- Build a Retrieval-Augmented Generation pipeline.
- Perform semantic search using embeddings.
- Generate grounded answers using Google Gemini.
- Provide source citations for transparency.
- Build a modern REST API using FastAPI.
- Create an interactive web-based chatbot interface.

---

# 🏗 System Architecture

```
                User Question
                      │
                      ▼
        Sentence Transformer Embedding
                      │
                      ▼
           FAISS Vector Similarity Search
                      │
                      ▼
         Top-K Relevant Document Chunks
                      │
                      ▼
         Google Gemini Large Language Model
                      │
                      ▼
          Grounded Answer + Source Citations
```

---

# 📂 Project Structure

```
RAG-Chatbot/

│
├── app/
│   ├── config.py
│   ├── ingest.py
│   ├── rag.py
│   └── main.py
│
├── static/
│
├── data/
│   ├── source/
│   └── index/
│
├── screenshots/
│
├── requirements.txt
├── README.md
├── LICENSE
├── render.yaml
└── .env.example
```

---

# ⚙️ Features

- Retrieval-Augmented Generation (RAG)
- FastAPI REST API
- Google Gemini Integration
- Sentence Transformer Embeddings
- FAISS Vector Database
- Automatic Document Chunking
- Semantic Search
- Source Citations
- Interactive Chat Interface
- Easy Deployment on Render

---

# 📄 Document Processing Pipeline

1. Download or load a document.
2. Extract textual content.
3. Split text into chunks.
4. Generate embeddings.
5. Store embeddings inside FAISS.
6. Retrieve relevant chunks during user queries.
7. Generate contextual answers using Gemini AI.

---

# 🛠 Technologies Used

- Python
- FastAPI
- Google Gemini API
- Sentence Transformers
- FAISS
- Hugging Face
- Uvicorn
- HTML
- CSS
- JavaScript

---

# 📷 Project Screenshots

Create a **screenshots** folder and include images like:

```
screenshots/

├── chatbot_home.png
├── sample_query.png
├── retrieved_sources.png
├── architecture.png
├── api_response.png
└── render_deployment.png
```

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/chouhanshaktiraj-netizen/RAG-Chatbot.git
```

Move into the project:

```bash
cd RAG-Chatbot
```

Create Virtual Environment

```bash
python -m venv .venv
```

Activate Environment

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Create Environment File

```
cp .env.example .env
```

Add your Gemini API Key

```
GEMINI_API_KEY=YOUR_API_KEY
```

Build Vector Database

```bash
python -m app.ingest
```

Start Server

```bash
uvicorn app.main:app --reload
```

Open

```
http://localhost:8000
```

---

# 📡 API Endpoints

| Endpoint | Method | Description |
|-----------|---------|-------------|
| `/` | GET | Chat Interface |
| `/api/chat` | POST | Ask Questions |
| `/api/health` | GET | Health Check |
| `/api/reindex` | POST | Rebuild Vector Index |

---

# 🌐 Deployment

This project can be deployed using:

- Render
- Railway
- Azure App Service
- Google Cloud Run
- Docker

---

# 🔮 Future Improvements

- Multi-document Retrieval
- Hybrid Search (BM25 + Dense Retrieval)
- User Authentication
- Conversation Memory
- Streaming Responses
- PDF Upload Interface
- Multi-language Support
- Citation Highlighting
- Docker Compose Deployment

---

# 🎓 Learning Outcomes

This project demonstrates practical implementation of:

- Retrieval-Augmented Generation
- Semantic Search
- Vector Databases
- Document Embeddings
- FastAPI Development
- REST APIs
- Prompt Engineering
- Google Gemini Integration
- LLM-based Question Answering

---

# 👨‍💻 Author

**Shaktiraj Singh Chouhan**

Integrated M.Tech (Artificial Intelligence)

VIT Bhopal University

**Registration Number:** 23MIM10143

**Application Number:** IN26010341

**Batch:** 1A

**Email:** shaktiraj.23mim10143@vitbhopal.ac.in

**GitHub**

https://github.com/chouhanshaktiraj-netizen

---

# 📄 License

This project is licensed under the MIT License.

---

<div align="center">

### ⭐ If you found this project useful, please consider giving it a Star!

</div>