# Cursor Knowledge Assistant- https://cursor-rag.onrender.com/

A Retrieval-Augmented Generation (RAG) application that allows users to ask questions about Cursor and receive answers grounded in a curated knowledge base.

The application combines **FastAPI, FAISS, Gemini embeddings, and Gemini generation** to retrieve relevant information before generating an answer.

---

## Architecture

```text
                         ┌──────────────────┐
                         │      Web UI      │
                         └────────┬─────────┘
                                  │
                                  │ POST /api/ask
                                  ▼
                         ┌──────────────────┐
                         │     FastAPI      │
                         │    REST API      │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │  Query Embedding │
                         │      Gemini      │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │      FAISS       │
                         │  Semantic Search │
                         │     Top-K = 5    │
                         └────────┬─────────┘
                                  │
                         Retrieved passages
                                  │
                                  ▼
                         ┌──────────────────┐
                         │      Gemini      │
                         │ Answer Generation│
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │   JSON Response  │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │      Web UI      │
                         └──────────────────┘
```

The UI never communicates directly with FAISS or Gemini.

All AI operations are handled by the FastAPI backend.

---

# How RAG Works in This Project

The system follows a retrieval-first approach.

```text
User Question
      │
      ▼
Generate Query Embedding
      │
      ▼
Search FAISS
      │
      ▼
Retrieve Top 5 Passages
      │
      ▼
Build Context
      │
      ▼
Send Context + Question to Gemini
      │
      ▼
Generate Grounded Answer
      │
      ▼
Return Answer + Sources
```

This prevents the application from simply treating Gemini as a general-purpose chatbot.

The model receives relevant information from the application's knowledge base before generating its response.

---

# Knowledge Base

The current knowledge base contains four curated Markdown documents:

```text
data/
├── cursor.md
├── cursoragent.md
├── cursorcontext.md
└── cursortools.md
```

The documents cover areas including:

* Cursor fundamentals
* Cursor Agent
* Context and Rules
* Tools and Model Context Protocol (MCP)

Each document contains source metadata.

Example:

```yaml
---
title: Cursor Agent
document_id: CUR-002
category: Agent
source_url: https://cursor.com/docs/agent/overview
last_updated: 2026-08-30
---
```

This metadata allows retrieved information to remain associated with its original source.

---

# Document Ingestion

The ingestion pipeline converts Markdown documents into searchable vector representations.

```text
Markdown Documents
        │
        ▼
Document Loading
        │
        ▼
Text Chunking
        │
        ▼
Gemini Embeddings
        │
        ▼
FAISS Index
        │
        ▼
Metadata Store
```

Current configuration:

| Component            | Configuration          |
| -------------------- | ---------------------- |
| Source format        | Markdown               |
| Documents            | 4                      |
| Chunks               | 65                     |
| Embedding model      | `gemini-embedding-001` |
| Embedding dimensions | 3072                   |
| Vector database      | FAISS                  |
| Retrieval            | Semantic similarity    |
| Top-K                | 5                      |

---

# Embeddings

The application uses Google's Gemini embedding model:

```text
models/gemini-embedding-001
```

Each text chunk is converted into a 3072-dimensional vector.

Conceptually:

```text
"Cursor Agent can run shell commands"
                 │
                 ▼
        Gemini Embedding Model
                 │
                 ▼
[0.0051, -0.0085, 0.0008, ...]
```

The vectors allow the system to find semantically similar content even when the user's wording doesn't exactly match the source document.

---

# FAISS Vector Store

The generated vector index is stored locally:

```text
vector_store/
├── cursor.index
└── metadata.json
```

These files are generated artifacts and are intentionally excluded from Git.

The index can be regenerated from the source Markdown documents using:

```powershell
python scripts/ingest_faiss.py
```

This keeps the repository lightweight and reproducible.

---

# API

The FastAPI backend exposes four primary endpoints.

## `GET /api/health`

Checks whether the RAG system is running and whether the required models/index are loaded.

Example:

```http
GET /api/health
```

The response includes information such as:

```text
Status
Embedding model
Generation model
Vector count
```

---

## `GET /api/status`

Provides knowledge-base information for the frontend.

Example:

```http
GET /api/status
```

Current knowledge base:

```text
Documents: 4
Vectors:   65
Top-K:     5
```

---

## `POST /api/ask`

The main RAG endpoint.

Example request:

```json
{
  "question": "Can Cursor Agent run terminal commands?",
  "session_id": "demo-session"
}
```

The backend performs:

```text
1. Receive question
2. Generate query embedding
3. Search FAISS
4. Retrieve top 5 passages
5. Construct context
6. Generate answer with Gemini
7. Attach source information
8. Return JSON
```

---

## `POST /api/clear`

Clears the conversation history associated with a session.

Example:

```json
{
  "session_id": "demo-session"
}
```

---

# Conversation History

The application supports session-based conversation history.

Example:

```text
User:
What is Cursor Agent?

Assistant:
Cursor Agent is an AI-powered workflow that can use
tools to perform development tasks.

User:
Can it run terminal commands?

Assistant:
Yes. Cursor Agent can run shell commands...
```

The backend maintains the conversation context using the session ID.

The frontend does not need to implement the RAG logic itself.

---

# Source Attribution

Retrieved passages contain source metadata.

For example:

```text
Document:
Cursor Agent

Document ID:
CUR-002

Category:
Agent

Source:
https://cursor.com/docs/agent/overview
```

The generated response can therefore be associated with the documents used to answer the question.

---

# Project Structure

```text
rag/
│
├── app/
│   ├── static/
│   │   └── ...
│   ├── engine.py
│   ├── main.py
│   ├── schemas.py
│   └── __init__.py
│
├── data/
│   ├── cursor.md
│   ├── cursoragent.md
│   ├── cursorcontext.md
│   └── cursortools.md
│
├── scripts/
│   └── ingest_faiss.py
│
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
├── package.json
├── package-lock.json
└── opencode.json
```

### Generated/local files

The following are intentionally excluded from Git:

```text
.venv/
.env
node_modules/
vector_store/
chroma_db/
chroma_explicit_test/
__pycache__/
```

---

# Technology Stack

| Layer               | Technology                    |
| ------------------- | ----------------------------- |
| Frontend            | Web UI                        |
| Backend             | FastAPI                       |
| Language            | Python                        |
| Embeddings          | Gemini `gemini-embedding-001` |
| Vector Search       | FAISS                         |
| LLM                 | Gemini                        |
| Knowledge Format    | Markdown                      |
| API                 | REST / JSON                   |
| Browser/MCP tooling | Playwright MCP                |

---

# Setup

## 1. Clone the repository

```bash
git clone <repository-url>
cd rag
```

---

## 2. Create a virtual environment

Windows:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

---

## 3. Install Python dependencies

```powershell
pip install -r requirements.txt
```

---

## 4. Configure the API key

Create a `.env` file:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

The `.env` file should never be committed to Git.

A `.env.example` file is provided as a template.

---

# Build the Vector Index

After adding or modifying documents in `data/`, regenerate the FAISS index:

```powershell
python scripts/ingest_faiss.py
```

Expected pipeline:

```text
4 Markdown documents
        ↓
65 chunks
        ↓
Gemini embeddings
        ↓
3072-dimensional vectors
        ↓
FAISS index
        ↓
metadata.json
```

---

# Run the Application

Start the FastAPI server:

```powershell
uvicorn app.main:app --reload
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

The frontend is served through the application's configured static/UI setup.

---

# Example Questions

Try questions such as:

```text
What is Cursor Agent?

Can Cursor Agent run terminal commands?

What tools can Cursor Agent use?

What is MCP?

How does Cursor use rules?

Can Agent interact with a browser?

How does Agent work with the codebase?
```

The quality of the answer depends on whether the required information exists in the indexed knowledge base.

---

# Example RAG Flow

Question:

```text
Can Cursor Agent run terminal commands?
```

The system doesn't immediately ask Gemini for an answer.

Instead:

```text
Question
   │
   ▼
Gemini Embedding
   │
   ▼
FAISS Search
   │
   ├── Cursor Tools
   ├── Cursor Agent
   ├── Cursor Agent
   ├── Cursor Tools
   └── Cursor Agent
   │
   ▼
Top 5 passages
   │
   ▼
Gemini
   │
   ▼
Grounded answer
```

This allows the application to connect the final response to actual retrieved evidence.

---

# Design Principles

## 1. Retrieval before generation

The system follows:

```text
Question
   ↓
Retrieve evidence
   ↓
Generate answer
```

rather than:

```text
Question
   ↓
LLM guesses answer
```

---

## 2. Separation of concerns

The frontend is responsible for the user experience.

FastAPI is responsible for the API layer.

The RAG engine handles:

* Query embeddings
* FAISS retrieval
* Context construction
* Gemini generation
* Source handling

This separation makes the application easier to maintain and extend.

---

## 3. Reproducible knowledge base

The FAISS index is generated from the Markdown source documents.

Therefore:

```text
Source documents
      ↓
Ingestion script
      ↓
Vector index
```

The generated index does not need to be manually maintained.

---

# Current Status

The complete RAG request path has been verified:

```text
┌──────────────┐
│      UI      │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│   FastAPI    │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ FAISS Search │
└──────┬───────┘
       │
       │ 5 passages
       ▼
┌──────────────┐
│    Gemini    │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ JSON Response│
└──────┬───────┘
       │
       ▼
┌──────────────┐
│      UI      │
└──────────────┘
```

Verified components:

* [x] Markdown knowledge base
* [x] Document chunking
* [x] Gemini embeddings
* [x] 3072-dimensional embeddings
* [x] FAISS vector index
* [x] Semantic retrieval
* [x] Top-5 retrieval
* [x] Gemini answer generation
* [x] Source metadata
* [x] FastAPI backend
* [x] `/api/health`
* [x] `/api/status`
* [x] `/api/ask`
* [x] `/api/clear`
* [x] Session conversation history
* [x] Web UI
* [x] End-to-end RAG request flow

---

# Future Improvements

Potential improvements include:

* Stronger grounding and refusal behavior
* Retrieval confidence thresholds
* Improved citation UX
* Hybrid keyword + semantic search
* Reranking
* Streaming responses
* Persistent conversation storage
* Document upload and management
* Authentication
* Automated knowledge-base updates
* RAG observability
* Production deployment
* Automated RAG evaluation

---

# Key Takeaway

This project demonstrates a complete RAG application rather than a simple LLM chatbot.

The core principle is:

> **Retrieve relevant information from a controlled knowledge base first, then use the LLM to generate an answer from that retrieved context.**

The result is a system where the application controls **what information the model receives**, while Gemini handles the natural-language reasoning and generation.
