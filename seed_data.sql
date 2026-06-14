"""Chatbot API route – authenticated + public endpoints."""
import logging

from fastapi import APIRouter, Depends, Header

from app.chatbot.service import ChatRequest, ChatResponse, chat
from app.routes.auth import get_current_session
from app.security import validate_session

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/chatbot", tags=["chatbot"])


@router.post("/message", response_model=ChatResponse)
def chatbot_message(
    payload: ChatRequest,
    session: dict = Depends(get_current_session),
) -> ChatResponse:
    """Send a message to the DRINKOO RAG chatbot (authenticated)."""
    payload = payload.model_copy(update={"user_id": session["user_id"]})
    logger.info("Chatbot request from user %s: %s", session["username"], payload.message[:60])
    return chat(payload)


@router.post("/public", response_model=ChatResponse)
def chatbot_public(
    payload: ChatRequest,
    authorization: str = Header(default=""),
) -> ChatResponse:
    """Send a message to Drinie – no login required.

    If a valid Bearer token is provided, the user_id is attached for logging.
    Anonymous users (no token) are also fully supported.
    """
    user_id = None
    username = "guest"
    token = authorization.removeprefix("Bearer ").strip()
    if token:
        session = validate_session(token)
        if session:
            user_id = session.get("user_id")
            username = session.get("username", "guest")

    payload = payload.model_copy(update={"user_id": user_id})
    logger.info("Drinie public request from %s: %s", username, payload.message[:60])
    return chat(payload)
