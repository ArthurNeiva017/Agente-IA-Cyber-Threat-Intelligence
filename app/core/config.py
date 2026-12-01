from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)

BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    # Application
    app_name: str = "CTI AI Agent"
    app_version: str = "0.1.0"
    app_env: str = "development"
    debug: bool = True

    # Ollama
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "qwen3.5:9b"
    ollama_fallback_model: str = "qwen3.5:4b"
    ollama_embedding_model: str = "bge-m3"

    # Agent Loop

    agent_max_iterations: int = Field(
        default=5,
        ge=1,
        le=20,
    )

    agent_max_tool_calls: int = Field(
        default=10,
        ge=1,
        le=50,
    )

    agent_recursion_limit: int = Field(
        default=40,
        ge=10,
        le=200,
    )

    agent_execution_timeout: float = Field(
        default=180,
        gt=0,
    )

    # LLM
    llm_temperature: float = Field(
        default=0.2,
        ge=0,
        le=2,
    )

    llm_context_window: int = Field(
        default=4096,
        gt=0,
    )

    llm_max_tokens: int = Field(
        default=1024,
        gt=0,
    )

    llm_timeout: float = Field(
        default=180,
        gt=0,
    )

    # Logging
    log_level: str = "INFO"

    # Paths
    data_dir: Path = BASE_DIR / "data"
    logs_dir: Path = BASE_DIR / "logs"
    knowledge_dir: Path = BASE_DIR / "knowledge"

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
