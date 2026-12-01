from typing import Literal
from uuid import uuid4

from pydantic import BaseModel, Field, field_validator


class AgentRequest(BaseModel):
    message: str = Field(
        min_length=1,
        max_length=12000,
    )

    session_id: str = Field(
        default_factory=lambda: str(uuid4()),
        min_length=1,
        max_length=128,
    )

    @field_validator("message")
    @classmethod
    def validate_message(cls, value: str) -> str:

        value = value.strip()

        if not value:
            raise ValueError("A mensagem não pode estar vazia.")

        return value


class AgentMetrics(BaseModel):
    elapsed_time: float = 0.0
    iteration_count: int = 0
    tool_call_count: int = 0

    prompt_tokens: int = 0
    completion_tokens: int = 0

    @property
    def total_tokens(self) -> int:

        return self.prompt_tokens + self.completion_tokens


class AgentResponse(BaseModel):
    request_id: str
    session_id: str

    status: Literal[
        "completed",
        "failed",
    ]

    answer: str = ""

    context_hash: str = ""

    error: str | None = None

    metrics: AgentMetrics = Field(default_factory=AgentMetrics)
