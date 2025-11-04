import os
import json
import uuid
from typing import List, Tuple
from backend.rag.embeddings import embed_texts
from backend.rag.vector_store import VectorStore


OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
LLM_MODEL = os.getenv('LLM_MODEL', 'gpt-4o-mini')


# Prefer new SDK, fall back to legacy if available
HAVE_OPENAI_NEW = False
HAVE_OPENAI_LEGACY = False
_client = None

try:
    from openai import OpenAI  # type: ignore
    _client = OpenAI()
    HAVE_OPENAI_NEW = bool(OPENAI_API_KEY)
except Exception:
    try:
        import openai  # type: ignore
        openai.api_key = OPENAI_API_KEY
        HAVE_OPENAI_LEGACY = bool(OPENAI_API_KEY)
    except Exception:
        pass


DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'clinic_info.json')


class FAQRAG:
    def __init__(self):
        self.store = VectorStore()
        self._load_data_if_empty()
        # Simple in-memory conversation context per user
        self.user_context = {}

    def _load_data_if_empty(self):
        # If collection empty, populate from clinic_info.json
        coll = self.store.collection
        if coll.count() == 0:
            with open(DATA_PATH, 'r', encoding='utf-8') as f:
                docs = json.load(f)
            ids, metadatas, documents = [], [], []
            for i, item in enumerate(docs):
                doc_id = str(uuid.uuid4())
                ids.append(doc_id)
                metadatas.append({"title": item.get('title', f'doc-{i}')})
                documents.append((item.get('title','') + '\n\n' + item.get('content','')))
            # compute embeddings
            embeddings = embed_texts(documents)
            self.store.upsert(ids, metadatas, documents, embeddings=embeddings)

    def answer_question(self, user_id: str, question: str, max_docs: int = 3) -> Tuple[str, List[dict]]:
        # embed question
        qemb = embed_texts([question])[0]
        res = self.store.query([qemb], n_results=max_docs)
        docs = []
        for i in range(len(res['documents'][0])):
            docs.append({
                'id': res['ids'][0][i],
                'document': res['documents'][0][i],
                'metadata': res['metadatas'][0][i],
                'distance': res['distances'][0][i]
            })
        # Build prompt for LLM with conversation history and retrieved docs
        prompt = self._build_prompt(question, docs, user_id)
        # Call LLM
        answer = self._call_llm(prompt)
        # Store context (keep last 5 for brevity in prompt)
        self._append_user_context(user_id, question, answer)
        sources = [{'title': d['metadata'].get('title',''), 'snippet': d['document'][:300]} for d in docs]
        return answer, sources

    def _build_prompt(self, question: str, docs: List[dict], user_id: str) -> str:
        system = (
            f"You are a helpful clinic assistant for {os.getenv('CLINIC_NAME','Our Clinic')}. "
            "Answer user questions using only the provided source documents. If the answer is not contained in the sources, say you don't know and suggest the user call the clinic. Be concise and empathetic."
        )
        retrieved_text = "\n\n---\n\n".join([f"Source {i+1}: {d['document']}" for i,d in enumerate(docs)])
        user_history = self.user_context.get(user_id, [])
        history_text = "\n".join([f"User: {h['q']}\nAssistant: {h['a']}" for h in user_history[-5:]])
        prompt = (
            system + "\n\n" +
            "Conversation history:\n" + (history_text or "(none)") + "\n\n" +
            "Retrieved documents:\n" + retrieved_text + "\n\n" +
            f"User question: {question}\n\nAnswer (include short source references like [Source 1]):"
        )
        return prompt

    def _call_llm(self, prompt: str) -> str:
        # Try new SDK chat completions
        if HAVE_OPENAI_NEW:
            try:
                resp = _client.chat.completions.create(
                    model=LLM_MODEL,
                    messages=[{"role":"system","content":prompt}],
                    max_tokens=450,
                    temperature=0.0,
                )
                return resp.choices[0].message.content.strip()
            except Exception:
                pass
        # Try legacy SDK
        if HAVE_OPENAI_LEGACY:
            try:
                resp = openai.ChatCompletion.create(  # type: ignore
                    model=LLM_MODEL,
                    messages=[{"role":"system","content":prompt}],
                    max_tokens=450,
                    temperature=0.0,
                )
                return resp['choices'][0]['message']['content'].strip()
            except Exception:
                pass
        # Fallback: show snippets if LLM isn't available
        try:
            coll_docs = self.store.collection.get()['documents'][:3]
        except Exception:
            coll_docs = []
        return (
            "I'm sorry — I couldn't access the LLM backend. Based on the retrieved information, "
            "here are the most relevant snippets. Please run with an OpenAI API key for a full generated response.\n\n"
            + "\n\n".join([d[:500] for d in coll_docs])
        )

    def _append_user_context(self, user_id: str, q: str, a: str):
        self.user_context.setdefault(user_id, []).append({'q': q, 'a': a})
        # keep only last 20 turns
        if len(self.user_context[user_id]) > 20:
            self.user_context[user_id] = self.user_context[user_id][-20:]

