import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.chat import router as chat_router
from app.routes.document import router as document_router
from app.routes.ask import router as ask_router

app = FastAPI(
    title="DocuMind AI",
    description="An AI-powered document assistant using RAG",
    version="1.0.0"
)

allowed_origins = [
    "http://localhost:5173"
]

frontend_url = os.getenv("FRONTEND_URL")

if frontend_url:
    allowed_origins.append(frontend_url.rstrip("/"))

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to DocuMind AI!",
        "status": "Backend is running successfully"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


app.include_router(chat_router)
app.include_router(document_router)
app.include_router(ask_router)
