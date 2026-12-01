from typing import Literal

from langchain_core.messages import AIMessage

from app.agent.state import AgentState


def route_after_context(
    state: AgentState,
) -> Literal["llm", "finalize"]:

    if state.get("status") == "failed":
        return "finalize"

    return "llm"


def route_after_llm(
    state: AgentState,
) -> Literal["tools", "finalize"]:

    if state.get("status") == "failed":
        return "finalize"

    messages = state.get("messages", [])

    if not messages:
        return "finalize"

    last_message = messages[-1]

    if isinstance(last_message, AIMessage) and last_message.tool_calls:
        return "tools"

    return "finalize"


def route_after_tools(
    state: AgentState,
) -> Literal["llm", "finalize"]:

    if state.get("status") == "failed":
        return "finalize"

    return "llm"
