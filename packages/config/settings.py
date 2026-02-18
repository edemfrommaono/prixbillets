from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str
    
    # Redis
    REDIS_URL: str
    
    # Meilisearch
    SEARCH_URL: str
    MEILI_MASTER_KEY: str

    # API
    API_URL: str = "http://localhost:8000"
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Worker
    CELERY_BROKER_URL: str
    CELERY_RESULT_BACKEND: str

    # External APIs
    SOCIAL_API_KEY: Optional[str] = None
    AVIATION_STACK_KEY: Optional[str] = None

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
