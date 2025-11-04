from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from backend.rag.faq_rag import FAQRAG


router = APIRouter()


# Single shared RAG instance for demo; persists vector store and user context in-memory
faq_rag = FAQRAG()


class ChatRequest(BaseModel):
    user_id: str
    message: str
    max_docs: int = 3


class ChatResponse(BaseModel):
    answer: str
    sources: list
    rerun_reason: str | None = None


@router.post("/ask", response_model=ChatResponse)
async def ask(request: ChatRequest):
    try:
        answer, sources = faq_rag.answer_question(request.user_id, request.message, max_docs=request.max_docs)
        return {"answer": answer, "sources": sources}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

