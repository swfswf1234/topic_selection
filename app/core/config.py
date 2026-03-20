from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    APP_NAME: str = "科研选题助手"
    DEBUG: bool = True
    ALLOWED_ORIGINS: List[str] = ["*"]
    
    DATABASE_URL: str = "postgresql://user:pass@localhost:5432/topic_selection"
    REDIS_URL: str = "redis://localhost:6379/0"
    NEO4J_URI: str = "bolt://localhost:7687"
    NEO4J_USER: str = "neo4j"
    NEO4J_PASSWORD: str = "password"
    
    OPENAI_API_KEY: str = ""
    LLM_MODEL: str = "gpt-4"
    EMBEDDING_MODEL: str = "text-embedding-3-small"
    
    VECTOR_DB_TYPE: str = "milvus"
    MILVUS_HOST: str = "localhost"
    MILVUS_PORT: int = 19530

    class Config:
        env_file = ".env"


settings = Settings()
