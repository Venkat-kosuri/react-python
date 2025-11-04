from pydantic import BaseModel
from typing import List


class FAQDoc(BaseModel):
    title: str
    content: str


class ChatRequest(BaseModel):
    user_id: str
    message: str
    max_docs: int = 3


class ChatResponse(BaseModel):
    answer: str
    sources: List[dict]

