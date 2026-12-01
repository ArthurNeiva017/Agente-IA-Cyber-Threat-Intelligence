from typing import Literal

from langgraph.graph import MessagesState

AgentStatus = Literal[
    "pending",
    "running",
    "completed",
    "failed",
]


class AgentState(MessagesState):
    request_id: str
    session_id: str

    status: AgentStatus

    system_prompt: str
    context_hash: str

    response: str
    error: str | None

    started_at: float
    deadline_at: float
    elapsed_time: float

    iteration_count: int
    tool_call_count: int

    max_iterations: int
    max_tool_calls: int

    prompt_tokens: int
    completion_tokens: int
