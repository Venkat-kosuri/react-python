from fastapi import FastAPI
from backend.api.chat import router as chat_router
from backend.api.calendly_integration import router as calendly_router
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(title="FAQ RAG — HealthCare Plus Clinic")


# Permissive CORS for demo; Vite proxy also avoids CORS in dev
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(chat_router, prefix="/api/chat")
app.include_router(calendly_router)


# Health check root
@app.get("/")
async def root():
    return {"status": "ok", "service": "faq-rag"}

