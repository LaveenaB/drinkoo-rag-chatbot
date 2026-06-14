"""Configuration loaded from environment variables – no hard-coded secrets."""
import os
from pathlib import Path

# Load .env file if present (dev only)
try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parents[1] / ".env")
except ImportError:
    pass


class Settings:
    def __init__(self) -> None:
        self.environment: str = os.getenv("DRINKOO_ENV", "dev").lower()

        # Database
        _default_db = Path(__file__).resolve().parents[2] / "Database" / "drinkoo.db"
        self.database_path: str = os.getenv("DRINKOO_DB_PATH", str(_default_db))

        # Schema and seed paths
        _base = Path(__file__).resolve().parents[2] / "Database"
        self.schema_path: str = str(_base / "schema.sql")
        self.seed_path: str   = str(_base / "seed_data.sql")

        # OpenRouter  – NEVER commit the key
        self.openrouter_api_key: str = os.getenv("OPENROUTER_API_KEY", "")
        self.openrouter_model: str   = os.getenv(
            "OPENROUTER_MODEL", "meta-llama/llama-3.3-8b-instruct:free"
        )
        self.openrouter_base_url: str = os.getenv(
            "OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1"
        )

        # JWT / session secret
        self.secret_key: str  = os.getenv("DRINKOO_SECRET_KEY", "change-me-in-production")
        self.token_expire_hours: int = int(os.getenv("DRINKOO_TOKEN_HOURS", "8"))

        # Upload settings
        _upload_dir = Path(__file__).resolve().parents[3] / "uploads"
        self.upload_dir: str       = os.getenv("DRINKOO_UPLOAD_DIR", str(_upload_dir))
        self.max_upload_bytes: int = int(os.getenv("DRINKOO_MAX_UPLOAD_MB", "5")) * 1024 * 1024
        self.allowed_image_types: set = {"image/jpeg", "image/png", "image/gif", "image/webp"}

    def is_production(self) -> bool:
        return self.environment in {"prod", "production"}


settings = Settings()
