"""
config/settings.py
==================
"""

from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from loguru import logger
import os

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    """Base configuration shared across environments."""

    model_config = SettingsConfigDict(
        env_file=str(".env"),
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"
    )

    # ─────────────── ENVIRONMENT ───────────────
    ENVIRONMENT: str = Field("development", env="ENVIRONMENT")  # 'development' | 'production'
    DEBUG: bool = Field(True, env="DEBUG")

    # ─────────────── DATABASE ───────────────
    POSTGRES_EXTERNAL_URL: str = Field("", env="POSTGRES_EXTERNAL_URL")
    POSTGRES_USER: str = Field("postgres", env="POSTGRES_USER")
    POSTGRES_PASSWORD: str = Field("secret", env="POSTGRES_PASSWORD")
    POSTGRES_HOST: str = Field("localhost", env="POSTGRES_HOST")
    POSTGRES_PORT: int = Field(5433, env="POSTGRES_PORT")
    POSTGRES_DB: str = Field("credit_score", env="POSTGRES_DB")

    @property
    def DATABASE_URL(self) -> str:
        """
        Prefer full internal URL (Render) if provided.
        Fall back to manually built URL.
        """
        if self.POSTGRES_EXTERNAL_URL:
            if self.POSTGRES_EXTERNAL_URL.startswith("postgresql://"):
                self.POSTGRES_EXTERNAL_URL = self.POSTGRES_EXTERNAL_URL.replace("postgresql://", "postgresql+asyncpg://", 1)
            return self.POSTGRES_EXTERNAL_URL
        else:
            # fallback (local or non-Render)
            return (
                f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
                f"@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
            )


    # ─────────────── LLM CONFIG ───────────────
    OPENAI_API_KEY: str | None = Field(None, env="OPENAI_API_KEY")
    OPENAI_MODEL_ID: str = Field("gpt-4o-mini", env="OPENAI_MODEL_ID")
    OPENAI_MAX_TOKENS: int = Field(500, env="OPENAI_MAX_TOKENS")
    OPENAI_TEMPERATURE: float = Field(0.2, env="OPENAI_TEMPERATURE")
    OPENAI_TIMEOUT: int = Field(60, env="OPENAI_TIMEOUT")

    APP_NAME: str = Field("credit_score_api", env="APP_NAME")
    APP_VERSION: str = Field("0.1.0", env="APP_VERSION")
    API_HOST: str = Field("0.0.0.0", env="API_HOST")
    API_PORT: int = Field(8000, env="API_PORT")
    CORS_ORIGINS: str = Field("*", env="CORS_ORIGINS")


    # ─────────────── LOGGING ───────────────
    LOG_LEVEL: str = Field("DEBUG", env="LOG_LEVEL")
    SERVICE_NAME: str = Field("credit_scorer", env="SERVICE_NAME")

    LOG_DIR: Path = Field(default_factory=lambda: BASE_DIR / "logs")


# ─────────────── ENVIRONMENT-SPECIFIC OVERRIDES ───────────────

def load_settings() -> Settings:
    """Load environment-specific settings dynamically."""
    base = Settings()

    if base.ENVIRONMENT == "production":
        base.DEBUG = False
        base.LOG_LEVEL = "INFO"

        # Optional: override DB for production
        base.POSTGRES_HOST = os.getenv("PROD_DB_HOST", base.POSTGRES_HOST)
        base.POSTGRES_PASSWORD = os.getenv("PROD_DB_PASS", base.POSTGRES_PASSWORD)

        logger.info("Running in PRODUCTION mode.")
    else:
        logger.info("Running in DEVELOPMENT mode — using local services.")

    return base


# ─────────────── INITIALIZE SETTINGS ───────────────
settings = load_settings()

# ─────────────── LOGGER SETUP ───────────────
os.makedirs(settings.LOG_DIR, exist_ok=True)
LOG_FILE = settings.LOG_DIR / f"{settings.SERVICE_NAME}.log"

logger.remove()
logger.add(
    sink=lambda msg: print(msg, end=""),
    colorize=True,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
           "<level>{level: <8}</level> | "
           "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
           "<level>{message}</level>",
    level=settings.LOG_LEVEL,
)

logger.add(
    LOG_FILE,
    rotation="1 day",
    retention="7 days",
    level="INFO",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    enqueue=True,
)

logger.info(f"Configuration initialized | ENV={settings.ENVIRONMENT} | DB={settings.POSTGRES_DB}")


def is_development() -> bool:
    if settings.ENVIRONMENT == "development":
        return True
    else:
        return False