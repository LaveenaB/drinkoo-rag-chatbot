"""Auth routes: signup, login, logout, /me (protected)."""
import logging

from fastapi import APIRouter, Depends, Header, HTTPException
from pydantic import BaseModel, EmailStr, field_validator

from app.database import execute, fetch_one
from app.security import create_session, delete_session, hash_password, validate_session, verify_password

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/auth", tags=["auth"])


# ---------------------------------------------------------------------------
# Schemas
# ---------------------------------------------------------------------------

class SignupRequest(BaseModel):
    username: str
    email: EmailStr
    password: str

    @field_validator("password")
    @classmethod
    def strong_password(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters")
        return v

    @field_validator("username")
    @classmethod
    def clean_username(cls, v: str) -> str:
        v = v.strip()
        if not v.isalnum() and "_" not in v:
            raise ValueError("Username must be alphanumeric (underscores allowed)")
        return v


class LoginRequest(BaseModel):
    username: str
    password: str


class AuthResponse(BaseModel):
    access_token: str
    username: str
    role: str


class MeResponse(BaseModel):
    username: str
    role: str
    user_id: int


# ---------------------------------------------------------------------------
# Dependency
# ---------------------------------------------------------------------------

def get_current_session(authorization: str = Header(default="")) -> dict:
    """Extract and validate Bearer token from Authorization header."""
    token = authorization.removeprefix("Bearer ").strip()
    session = validate_session(token)
    if not session:
        raise HTTPException(status_code=401, detail="Invalid or expired session token")
    return session


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@router.post("/signup", response_model=AuthResponse, status_code=201)
def signup(payload: SignupRequest) -> AuthResponse:
    """Register a new user account."""
    existing = fetch_one(
        "SELECT user_id FROM users WHERE username = ? OR email = ?",
        (payload.username, payload.email),
    )
    if existing:
        raise HTTPException(status_code=409, detail="Username or email already registered")

    pw_hash = hash_password(payload.password)
    user_id = execute(
        "INSERT INTO users (username, email, password_hash, role) VALUES (?, ?, ?, ?)",
        (payload.username, payload.email, pw_hash, "customer"),
    )
    token = create_session(payload.username, "customer", user_id)
    logger.info("New user registered: %s", payload.username)
    return AuthResponse(access_token=token, username=payload.username, role="customer")


@router.post("/login", response_model=AuthResponse)
def login(payload: LoginRequest) -> AuthResponse:
    """Authenticate and receive a session token."""
    user = fetch_one(
        "SELECT user_id, username, password_hash, role, is_active FROM users WHERE username = ?",
        (payload.username,),
    )
    if not user or not verify_password(payload.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Invalid username or password")
    if not user["is_active"]:
        raise HTTPException(status_code=403, detail="Account is deactivated")

    token = create_session(user["username"], user["role"], user["user_id"])
    logger.info("User logged in: %s", user["username"])
    return AuthResponse(access_token=token, username=user["username"], role=user["role"])


@router.get("/me", response_model=MeResponse)
def me(session: dict = Depends(get_current_session)) -> MeResponse:
    """Return the currently authenticated user's info."""
    return MeResponse(
        username=session["username"],
        role=session["role"],
        user_id=session["user_id"],
    )


@router.post("/logout")
def logout(authorization: str = Header(default="")) -> dict:
    """Invalidate the current session."""
    token = authorization.removeprefix("Bearer ").strip()
    session = validate_session(token)
    if not session:
        raise HTTPException(status_code=401, detail="Invalid or expired session token")
    delete_session(token)
    return {"message": "Logged out successfully"}
