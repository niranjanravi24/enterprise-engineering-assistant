
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):

    APP_NAME: str = "AI Engineering Assistant"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    # AI configuration
    GEMINI_API_KEY: str = ""

    # Vector database configuration
    PINECONE_API_KEY: str = ""

    # Database configuration
    DATABASE_URL: str

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
