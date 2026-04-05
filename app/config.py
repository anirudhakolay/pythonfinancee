from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    # If DATABASE_URL is not set, use a local SQLite DB for testing
    DATABASE_URL: str = "sqlite:///./finance.db"
    
    # Simple Mock Security for now
    SECRET_KEY: str = "your-secret-key-change-it"
    ALGORITHM: str = "HS256"
    
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
