"""Database helpers – parameterized queries only (no raw string interpolation)."""
import logging
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Dict, Generator, List, Optional

from app.config import settings

logger = logging.getLogger(__name__)


@contextmanager
def get_connection() -> Generator[sqlite3.Connection, None, None]:
    conn = sqlite3.connect(settings.database_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def fetch_all(query: str, params: tuple = ()) -> List[Dict[str, Any]]:
    """Execute a SELECT and return all rows as dicts."""
    with get_connection() as conn:
        cur = conn.execute(query, params)
        return [dict(row) for row in cur.fetchall()]


def fetch_one(query: str, params: tuple = ()) -> Optional[Dict[str, Any]]:
    """Execute a SELECT and return the first row or None."""
    with get_connection() as conn:
        cur = conn.execute(query, params)
        row = cur.fetchone()
        return dict(row) if row else None


def execute(query: str, params: tuple = ()) -> int:
    """Execute an INSERT/UPDATE/DELETE. Returns lastrowid."""
    with get_connection() as conn:
        cur = conn.execute(query, params)
        return cur.lastrowid or 0


def init_db() -> None:
    """Create tables and seed data if the database does not yet exist."""
    db_path = Path(settings.database_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    schema_path = Path(settings.schema_path)
    seed_path   = Path(settings.seed_path)

    with sqlite3.connect(str(db_path)) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        if schema_path.exists():
            conn.executescript(schema_path.read_text(encoding="utf-8"))
            logger.info("Schema loaded from %s", schema_path)
        if seed_path.exists():
            # Only seed if tables are empty
            count = conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
            if count == 0:
                conn.executescript(seed_path.read_text(encoding="utf-8"))
                logger.info("Seed data loaded from %s", seed_path)


def check_db_connection() -> bool:
    """Return True if the database is reachable."""
    try:
        with get_connection() as conn:
            conn.execute("SELECT 1")
        return True
    except Exception as exc:
        logger.error("DB health check failed: %s", exc)
        return False
