"""DRINKOO RAG Chatbot - FastAPI Backend Entry Point."""
import logging
import os
from pathlib import Path

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.config import settings
from app.database import init_db
from app.routes.auth import router as auth_router
from app.routes.chatbot import router as chatbot_router
from app.routes.upload import router as upload_router
from app.routes.status import router as status_router
from app.routes.products import router as products_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s  %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="DRINKOO RAG Chatbot API",
    description="Python-centric FastAPI backend for DRINKOO with RAG chatbot",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve the Frontend folder as static files
_frontend = Path(__file__).parent.parent / "Frontend"
if _frontend.exists():
    app.mount("/static", StaticFiles(directory=str(_frontend / "static")), name="static")


@app.on_event("startup")
def startup_event() -> None:
    logger.info("DRINKOO API starting up – env=%s", settings.environment)
    init_db()
    logger.info("Database ready at %s", settings.database_path)


@app.get("/", include_in_schema=False)
def serve_index():
    """Serve the login / home page."""
    index = _frontend / "index.html"
    if index.exists():
        return FileResponse(str(index))
    return {"message": "DRINKOO API is running", "docs": "/docs"}


@app.get("/home", include_in_schema=False)
def serve_home():
    page = _frontend / "home.html"
    if page.exists():
        return FileResponse(str(page))
    return {"error": "page not found"}


@app.get("/chat-page", include_in_schema=False)
def serve_chat():
    page = _frontend / "chat.html"
    if page.exists():
        return FileResponse(str(page))
    return {"error": "page not found"}


@app.get("/upload-page", include_in_schema=False)
def serve_upload():
    page = _frontend / "upload.html"
    if page.exists():
        return FileResponse(str(page))
    return {"error": "page not found"}


@app.get("/status-page", include_in_schema=False)
def serve_status_page():
    page = _frontend / "status.html"
    if page.exists():
        return FileResponse(str(page))
    return {"error": "page not found"}


app.include_router(auth_router)
app.include_router(chatbot_router)
app.include_router(upload_router)
app.include_router(status_router)
app.include_router(products_router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
