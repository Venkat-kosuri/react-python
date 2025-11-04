## Frontend — React + Tailwind (Vite)

### Overview
Single-page chat UI that talks to the FastAPI backend:
- Clean chat bubbles, loading states, and source cards
- Dev proxy routes `/api` to the backend on `http://localhost:8000`
- Persists a `user_id` to maintain conversation context across messages

### Structure
- `src/App.jsx`: Page shell and layout
- `src/components/ChatInterface.jsx`: Chat container (state, list, composer)
- `src/components/MessageBubble.jsx`: Renders individual messages
- `src/components/Sources.jsx`: Shows supporting source snippets
- `src/components/Composer.jsx`: Input textarea + send button
- `src/hooks/useUserId.js`: Creates/persists stable `user_id`
- `src/api/client.js`: Minimal wrapper for `POST /api/chat/ask`

### Run
```
npm install
npm run dev
```
Open `http://localhost:3000`.

### Demo Tips
- Try: "What insurance do you accept?"
- Try: "What are your hours on Saturday?"
- Try: "Where are you located?"

### Notes (Assessment Alignment)
- Source-grounded answers rendered with transparent supporting snippets
- Smooth UX for an interviewer-friendly demo

