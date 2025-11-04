## FAQ RAG Implementation — HealthCare Plus Clinic

This repository contains a focused implementation of Topic #3 — FAQ Knowledge Base using RAG. It implements a retrieval-augmented generation pipeline to answer clinic FAQs and supports smooth context switching inside conversations.

### Project Structure

```
appointment-scheduling-agent/
├── README.md                      # (this file)
├── .env.example
├── requirements.txt
├── architecture_diagram.txt       # ASCII architecture diagram
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── chat.py
│   ├── rag/
│   │   ├── __init__.py
│   │   ├── faq_rag.py
│   │   ├── embeddings.py
│   │   └── vector_store.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py
│   └── data/
│       └── clinic_info.json
├── frontend/
│   ├── package.json
│   ├── index.html
│   ├── vite.config.js
│   ├── tailwind.config.cjs
│   ├── postcss.config.cjs
│   └── src/
│       ├── index.css
│       ├── main.jsx
│       ├── App.jsx
│       └── components/
│           └── ChatInterface.jsx
└── tests/
    └── test_agent.py
```

### High-level Overview

- **Goal**: Provide accurate, non-hallucinated answers to clinic FAQs by retrieving relevant documents from a vector store and using an LLM to generate responses conditioned on the retrieved snippets.
- **Stack choices**:
  - Backend: FastAPI (Python 3.10+)
  - Vector DB: Chroma (local) — simple to run and good for demo
  - Embeddings: OpenAI embeddings (fallback to in-memory sim if API key missing)
  - LLM: OpenAI `gpt-4o-mini` or `gpt-4-turbo` (configurable via env)

### .env.example

See `.env.example` in repo. Copy to `.env` and fill values.

### requirements.txt

See `requirements.txt` in repo. Install with `pip install -r requirements.txt`.

### Key Endpoints

- `POST /api/chat/ask` — Ask a FAQ question. Body:

```json
{
  "user_id": "u1",
  "message": "Do you accept Aetna?",
  "max_docs": 3
}
```

Response:

```json
{
  "answer": "...",
  "sources": [ {"title": "...", "snippet": "..."} ]
}
```

- Mock Calendly API (for demo):
  - `GET /api/calendly/availability?date=YYYY-MM-DD&appointment_type=consultation|followup|physical|special`
  - `POST /api/calendly/book` with body:
    ```json
    {
      "appointment_type": "consultation",
      "date": "2025-11-05",
      "start_time": "10:00",
      "patient": {"name":"John","email":"john@example.com","phone":"+1-555"},
      "reason": "Checkup"
    }
    ```

### Architecture Diagram

See `architecture_diagram.txt` for ASCII diagram.

### How to run (development)

1. Create a virtual environment and install requirements:

```bash
python -m venv .venv
. .venv/Scripts/activate  # on Windows PowerShell: . .venv/Scripts/Activate.ps1
pip install -r requirements.txt
```

2. Populate `.env` using `.env.example` and set `OPENAI_API_KEY` if you want full LLM behavior.

3. Start the app:

```bash
uvicorn backend.main:app --reload --port 8000
```

4. Try the endpoint:

```bash
curl -X POST "http://localhost:8000/api/chat/ask" -H "Content-Type: application/json" -d '{"user_id":"u1","message":"Do you accept Aetna?"}'
```

5. Frontend (Vite + React + Tailwind):

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000`. The Vite dev server proxies `/api` to `http://localhost:8000`.

### Demo Script & Screenshots

See `DEMO.md` for a short interview demo flow, Windows run steps, and suggested screenshots.

### Design notes & decisions

- **Vector DB choice (Chroma)**: Easy to run locally and persistent. If desired, swap the store in `backend/rag/vector_store.py`.
- **Embeddings**: Prefer OpenAI embeddings. A crude fallback embedding function is included for offline testing.
- **Prompting**: The prompt instructs the LLM to rely only on retrieved documents and include short source references to avoid hallucinations.
- **Context switching**: Minimal per-user conversation history is included so the LLM can answer FAQs mid-conversation and then resume.
- **Testing**: Basic tests verify root and chat endpoints respond.

### Next steps (optional)

- Add unit tests with mocked OpenAI responses
- Add Postman collection and example conversation flows
- Add a small React chat UI to demo the RAG answers

