from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)

BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    # ==========================================
    # APPLICATION
    # ==========================================

    app_name: str = "CTI AI Agent"

    app_version: str = "0.1.0"

    app_env: str = "development"

    debug: bool = True

    # ==========================================
    # OLLAMA
    # ==========================================

    ollama_base_url: str = "http://localhost:11434"

    ollama_model: str = "qwen3.5:9b"

    ollama_fallback_model: str = "qwen3.5:4b"

    ollama_embedding_model: str = "bge-m3"

    # ==========================================
    # LLM CONFIGURATION
    # ==========================================

    llm_temperature: float = Field(
        default=0.2,
        ge=0.0,
        le=2.0,
    )

    llm_context_window: int = Field(
        default=8192,
        ge=512,
    )

    llm_max_tokens: int = Field(
        default=1024,
        ge=1,
    )

    llm_timeout: float = Field(
        default=180.0,
        gt=0,
    )

    # ==========================================
    # AGENT LOOP
    # ==========================================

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
        default=180.0,
        gt=0,
    )

    # ==========================================
    # HTTP INFRASTRUCTURE
    # ==========================================

    http_connect_timeout: float = Field(
        default=5.0,
        gt=0,
    )

    http_read_timeout: float = Field(
        default=15.0,
        gt=0,
    )

    http_write_timeout: float = Field(
        default=10.0,
        gt=0,
    )

    http_pool_timeout: float = Field(
        default=5.0,
        gt=0,
    )

    # ==========================================
    # HTTP RETRY POLICY
    # ==========================================

    http_max_retries: int = Field(
        default=2,
        ge=0,
        le=5,
    )

    http_retry_backoff: float = Field(
        default=1.0,
        gt=0,
    )

    http_max_retry_delay: float = Field(
        default=15.0,
        gt=0,
    )

    # ==========================================
    # HTTP CONNECTION POOL
    # ==========================================

    http_max_connections: int = Field(
        default=20,
        ge=1,
    )

    http_max_keepalive_connections: int = Field(
        default=10,
        ge=0,
    )

    # ==========================================
    # HTTP CACHE
    # ==========================================

    http_cache_enabled: bool = True

    http_cache_ttl: int = Field(
        default=300,
        ge=1,
    )

    http_cache_max_entries: int = Field(
        default=128,
        ge=1,
    )

    http_cache_max_bytes: int = Field(
        default=33554432,
        ge=1,
    )

    # ==========================================
    # HTTP SECURITY AND LIMITS
    # ==========================================

    http_max_response_bytes: int = Field(
        default=5242880,
        ge=1,
    )

    http_requests_per_minute: int = Field(
        default=30,
        ge=1,
    )

    http_request_budget: float = Field(
        default=60.0,
        gt=0,
    )

    # ==========================================
    # LOGGING
    # ==========================================

    log_level: str = "INFO"

    # ==========================================
    # DIRECTORIES
    # ==========================================

    data_dir: Path = BASE_DIR / "data"

    logs_dir: Path = BASE_DIR / "logs"

    knowledge_dir: Path = BASE_DIR / "knowledge"

    # ==========================================
    # PYDANTIC SETTINGS
    # ==========================================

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
