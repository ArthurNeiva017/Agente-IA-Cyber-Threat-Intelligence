from enum import StrEnum
from typing import Any

from pydantic import BaseModel, Field


class ToolCategory(StrEnum):
    LOCAL = "local"
    RANSOMWARE = "ransomware"
    VULNERABILITY = "vulnerability"
    THREAT_ACTOR = "threat_actor"
    MITRE = "mitre"
    DEFENSIVE = "defensive"
    IOC = "ioc"
    NEWS = "news"
    CORRELATION = "correlation"


class ToolRiskLevel(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class ToolMetadata(BaseModel):
    name: str = Field(min_length=1)

    description: str

    category: ToolCategory

    version: str = "1.0.0"

    source: str = "internal"

    enabled: bool = True

    read_only: bool = True

    requires_approval: bool = False

    risk_level: ToolRiskLevel = ToolRiskLevel.LOW

    tags: list[str] = Field(default_factory=list)


class ToolResult(BaseModel):
    tool_name: str

    success: bool

    data: Any = None

    error: str | None = None

    source: str = "internal"

    elapsed_time: float = 0.0

    truncated: bool = False
