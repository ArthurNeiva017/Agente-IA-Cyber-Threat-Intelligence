from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, Field


class SourceMetadata(BaseModel):
    name: str

    base_url: str

    version: str = "1.0.0"

    description: str = ""

    requires_authentication: bool = False


class IntegrationResponse(BaseModel):
    source: str

    success: bool

    data: Any = None

    error: str | None = None

    status_code: int | None = None

    endpoint: str | None = None

    cached: bool = False

    attempts: int = 0

    elapsed_time: float = 0.0

    retrieved_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
