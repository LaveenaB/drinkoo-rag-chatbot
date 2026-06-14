"""Authentication helpers – password hashing and JWT-like session tokens."""
import hashlib
import logging
import secrets
from datetime import datetime, timedelta, timezone
from typing import Dict, Optional

from app.config import settings

logger = logging.getLogger(__name__)

# In-memory session store (suitable for local/dev use)
_sessions: Dict[str, dict] = {}


# ---------------------------------------------------------------------------
# Password hashing
# ---------------------------------------------------------------------------

def hash_password(raw: str) -> str:
    """Return a SHA-256 hex digest of the raw password.

    For production, replace with bcrypt via passlib.
    """
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def verify_password(raw: str, hashed: str) -> bool:
    return hash_password(raw) == hashed


# ---------------------------------------------------------------------------
# Session management
# ---------------------------------------------------------------------------

def create_session(username: str, role: str, user_id: int) -> str:
    """Create a new session token and store metadata."""
    token = secrets.token_urlsafe(32)
    expires_at = datetime.now(timezone.utc) + timedelta(hours=settings.token_expire_hours)
    _sessions[token] = {
        "username": username,
        "role": role,
        "user_id": user_id,
        "expires_at": expires_at,
    }
    return token


def validate_session(token: str) -> Optional[dict]:
    """Return session payload if valid and not expired, else None."""
    payload = _sessions.get(token)
    if not payload:
        return None
    if payload["expires_at"] <= datetime.now(timezone.utc):
        _sessions.pop(token, None)
        logger.info("Session expired for %s", payload.get("username"))
        return None
    return payload


def delete_session(token: str) -> None:
    """Invalidate a session."""
    _sessions.pop(token, None)
