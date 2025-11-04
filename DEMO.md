## Interview Demo Script and Run Guide

### How to run end-to-end (Windows PowerShell)

1) Backend

```powershell
cd C:\Users\DELL\Downloads\interview-assessment
python -m venv .venv
. .venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn backend.main:app --reload --port 8000
```

Optional: copy `.env.example` to `.env` and set `OPENAI_API_KEY` for full LLM answers.

2) Frontend

Open a new PowerShell window:

```powershell
cd C:\Users\DELL\Downloads\interview-assessment\frontend
npm install
npm run dev
```

Open http://localhost:3000

The dev proxy routes `/api` to `http://localhost:8000`.

---

### Fast Demo Script (3–5 minutes)

1) Intro (10s)
- “This is a source-grounded FAQ assistant for HealthCare Plus built with RAG. Frontend is React+Tailwind; backend is FastAPI with Chroma and OpenAI.”

2) Basic Q&A (60s)
- Type: "What insurance do you accept?"
  - Expect concise answer mentioning Blue Cross Blue Shield, Aetna, Cigna, UnitedHealthcare, Medicare.
  - Point to the Sources panel to show transparency.
- Type: "Where are you located?"
  - Expect address and parking note.
- Type: "What are your hours on Saturday?"
  - Expect “9:00 AM – 1:00 PM.”

3) Context continuity (30s)
- Ask: "Do you accept self-pay?" (builds from billing context)
- Then: "What should I bring for my first visit?"

4) Hallucination guard (20s)
- Ask: "Do you offer MRI scans on Sundays?"
  - Expect a safe response that it cannot find that in sources and suggests calling the clinic.

5) Close (10s)
- "The system retrieves from a vetted FAQ corpus and asks the LLM to answer only from those sources, reducing hallucinations.”

---

### Scheduling Demo (Mock)

1) Open the Scheduling panel on the right.
2) Pick a date and appointment type, click “Check Availability”.
3) Show green (available) vs grey (unavailable) slots.
4) Click an available slot to book; a confirmation code appears.
5) Mention this is a mock of Calendly endpoints; can be swapped for real API.

---

### Suggested Screenshots (save to share if needed)

1) Home screen with header and empty chat
2) Insurance answer with Sources panel visible
3) Location or Hours answer
4) Hallucination guard example (question not in sources)
5) Scheduling panel with available slots

How to capture (Windows): Press `Win + Shift + S` and select the area. Paste into a doc or save as PNG.

---

### Troubleshooting (Quick)

- Frontend cannot reach backend
  - Ensure backend is running on `http://localhost:8000`
  - Confirm Vite proxy is active (running `npm run dev` on port `3000`)
  - Calls should go to `/api/chat/ask` (no hard-coded origin)

- OpenAI key not set
  - Answers will still show retrieved snippets via safe fallback. For full responses, set `OPENAI_API_KEY` in `.env` and restart backend.

- Vector DB issues
  - Delete `./backend/data/vectordb` directory while backend is stopped to rebuild Chroma store from `clinic_info.json`.


