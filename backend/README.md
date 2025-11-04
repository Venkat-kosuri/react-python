## Backend — FAQ RAG (FastAPI)

### Overview
This FastAPI service answers clinic FAQs using Retrieval-Augmented Generation (RAG):
- Retrieves relevant FAQ snippets from a local Chroma vector store
- Generates safe, source-grounded answers using OpenAI (with offline fallbacks)
- Maintains light per-user conversation context to enable smooth context switching

### Key Modules
- `backend/main.py`: FastAPI app, CORS, router include
- `backend/api/chat.py`: `POST /api/chat/ask` endpoint
- `backend/rag/faq_rag.py`: Orchestrates retrieval, prompt build, LLM call, context
- `backend/rag/vector_store.py`: Chroma client, collection management, query
- `backend/rag/embeddings.py`: OpenAI embeddings with offline fallback
- `backend/data/clinic_info.json`: Seed FAQ data

### Endpoint
- `POST /api/chat/ask`
  - Request: `{ "user_id": "u1", "message": "...", "max_docs": 3 }`
  - Response: `{ "answer": "...", "sources": [{"title":"...","snippet":"..."}] }`

### How it works
1. Embed user question (OpenAI if available, else offline fallback)
2. Query Chroma for top `max_docs` documents
3. Build a prompt including recent conversation context and retrieved docs
4. Call LLM (OpenAI Chat Completions if available; otherwise a safe snippet fallback)
5. Return answer + source snippets

### Run
```
uvicorn backend.main:app --reload --port 8000
```

Environment variables: see project `.env.example`.

### Notes (Assessment Alignment)
- RAG pipeline implemented with source-grounded responses
- Minimal conversation memory for context switching
- Clear structure to extend into full scheduling agent later

