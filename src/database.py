"""MySQL database connection management using SQLAlchemy and PyMySQL."""

from urllib.parse import quote_plus
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine
from src.config import DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD
from src.utils import get_logger

logger = get_logger(__name__)


def get_engine() -> Engine:
    """Create a SQLAlchemy Engine for MySQL using environment configuration."""
    if not DB_PASSWORD:
        raise ValueError(
            "DB_PASSWORD is not set. Please copy .env.example to .env and set your credentials."
        )

    encoded_password = quote_plus(DB_PASSWORD)
    connection_url = (
        f"mysql+pymysql://{DB_USER}:{encoded_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        "?charset=utf8mb4"
    )
    return create_engine(connection_url, pool_pre_ping=True, future=True)


def test_connection() -> bool:
    """Verify MySQL connectivity and print the server version."""
    try:
        engine = get_engine()
        with engine.connect() as conn:
            version = conn.execute(text("SELECT VERSION()")).scalar()
        logger.info("Connected to MySQL successfully (version: %s)", version)
        return True
    except Exception as exc:
        logger.error("MySQL connection failed: %s", exc)
        return False


if __name__ == "__main__":
    test_connection()
