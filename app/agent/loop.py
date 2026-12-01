import time
from dataclasses import dataclass

from app.agent.state import AgentState
from app.core.config import settings


@dataclass(frozen=True, slots=True)
class AgentLimits:
    max_iterations: int
    max_tool_calls: int
    execution_timeout: float


def get_agent_limits() -> AgentLimits:

    return AgentLimits(
        max_iterations=settings.agent_max_iterations,
        max_tool_calls=settings.agent_max_tool_calls,
        execution_timeout=(settings.agent_execution_timeout),
    )


def execution_expired(state: AgentState) -> bool:

    deadline = state.get(
        "deadline_at",
        float("inf"),
    )

    return time.perf_counter() >= deadline


def validate_llm_execution(
    state: AgentState,
) -> str | None:

    if execution_expired(state):
        return "Tempo limite de execução atingido."

    if state["iteration_count"] >= state["max_iterations"]:
        return "Limite de iterações atingido."

    return None


def validate_tool_execution(
    state: AgentState,
    requested_calls: int,
) -> str | None:

    if execution_expired(state):
        return "Tempo limite de execução atingido."

    total_calls = state["tool_call_count"] + requested_calls

    if total_calls > state["max_tool_calls"]:
        return "Limite de chamadas de ferramentas atingido."

    if state["iteration_count"] >= state["max_iterations"]:
        return "Não há iterações disponíveis para interpretar os resultados."

    return None
