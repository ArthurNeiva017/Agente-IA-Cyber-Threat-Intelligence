import time
from collections.abc import Sequence
from typing import Any

from langchain_core.language_models.chat_models import (
    BaseChatModel,
)
from langchain_core.messages import (
    AIMessage,
    SystemMessage,
    ToolMessage,
)
from langchain_core.tools import BaseTool

from app.agent.loop import (
    execution_expired,
    get_agent_limits,
    validate_llm_execution,
    validate_tool_execution,
)
from app.agent.state import AgentState
from app.context import SystemPromptBuilder
from app.core.logging import get_logger
from app.tools.executor import ToolExecutor
from app.tools.registry import ToolRegistry
from app.tools.schemas import (
    ToolCategory,
    ToolMetadata,
)

logger = get_logger(__name__)


class AgentNodes:
    def __init__(
        self,
        llm: BaseChatModel,
        context_builder: SystemPromptBuilder,
        tools: Sequence[BaseTool] | None = None,
        tool_registry: ToolRegistry | None = None,
    ) -> None:

        self.llm = llm

        self.context_builder = context_builder

        self.tool_registry = (
            tool_registry if tool_registry is not None else ToolRegistry()
        )

        if tool_registry is None:
            for tool in tools or []:
                self.tool_registry.register(
                    tool=tool,
                    metadata=ToolMetadata(
                        name=tool.name,
                        description=tool.description,
                        category=ToolCategory.LOCAL,
                    ),
                )

        self.tools = {tool.name: tool for tool in self.tool_registry.get_model_tools()}

        self.executor = ToolExecutor(registry=self.tool_registry)

        available_tools = list(self.tools.values())

        self.llm_with_tools = (
            llm.bind_tools(available_tools) if available_tools else llm
        )

    def initialize(
        self,
        state: AgentState,
    ) -> dict[str, Any]:

        limits = get_agent_limits()

        started_at = time.perf_counter()

        logger.info(
            "Execução iniciada: %s",
            state["request_id"],
        )

        return {
            "status": "running",
            "started_at": started_at,
            "deadline_at": (started_at + limits.execution_timeout),
            "elapsed_time": 0.0,
            "system_prompt": "",
            "context_hash": "",
            "response": "",
            "error": None,
            "iteration_count": 0,
            "tool_call_count": 0,
            "max_iterations": limits.max_iterations,
            "max_tool_calls": limits.max_tool_calls,
            "prompt_tokens": 0,
            "completion_tokens": 0,
        }

    def load_context(
        self,
        state: AgentState,
    ) -> dict[str, Any]:

        try:
            snapshot = self.context_builder.build()

            return {
                "system_prompt": snapshot.system_prompt,
                "context_hash": snapshot.context_hash,
            }

        except Exception as exc:
            logger.error(
                "Falha no contexto: %s",
                type(exc).__name__,
            )

            return {
                "status": "failed",
                "error": ("Não foi possível carregar o contexto."),
            }

    def invoke_llm(
        self,
        state: AgentState,
    ) -> dict[str, Any]:

        error = validate_llm_execution(state)

        if error:
            return {
                "status": "failed",
                "error": error,
            }

        iteration = state["iteration_count"] + 1

        try:
            messages = [
                SystemMessage(content=state["system_prompt"]),
                *state["messages"],
            ]

            response = self.llm_with_tools.invoke(messages)

            if not isinstance(response, AIMessage):
                raise ValueError("Mensagem do modelo inválida.")

            usage = response.usage_metadata or {}

            metadata = response.response_metadata

            prompt_tokens = (
                usage.get("input_tokens") or metadata.get("prompt_eval_count") or 0
            )

            completion_tokens = (
                usage.get("output_tokens") or metadata.get("eval_count") or 0
            )

            updates = {
                "iteration_count": iteration,
                "prompt_tokens": (state["prompt_tokens"] + prompt_tokens),
                "completion_tokens": (state["completion_tokens"] + completion_tokens),
            }

            if execution_expired(state):
                return {
                    **updates,
                    "status": "failed",
                    "error": "Tempo limite de execução atingido.",
                }

            if response.invalid_tool_calls:
                return {
                    **updates,
                    "status": "failed",
                    "error": (
                        "O modelo solicitou uma ferramenta com argumentos inválidos."
                    ),
                }

            if response.tool_calls:
                logger.info(
                    "Iteração %d: %d ferramentas solicitadas.",
                    iteration,
                    len(response.tool_calls),
                )

                return {
                    **updates,
                    "messages": [response],
                    "response": "",
                }

            if not isinstance(response.content, str):
                raise ValueError("Formato de resposta não suportado.")

            if not response.content.strip():
                raise ValueError("O modelo retornou uma resposta vazia.")

            return {
                **updates,
                "messages": [response],
                "response": response.content,
            }

        except Exception as exc:
            logger.error(
                "Falha no modelo: %s",
                type(exc).__name__,
            )

            return {
                "status": "failed",
                "iteration_count": iteration,
                "error": ("Não foi possível gerar a resposta."),
            }

    def execute_tools(
        self,
        state: AgentState,
    ) -> dict[str, Any]:

        last_message = state["messages"][-1]

        if not isinstance(last_message, AIMessage):
            return {
                "status": "failed",
                "error": "Solicitação de ferramenta inválida.",
            }

        calls = last_message.tool_calls

        if not calls:
            return {
                "status": "failed",
                "error": "Nenhuma ferramenta solicitada.",
            }

        error = validate_tool_execution(
            state,
            len(calls),
        )

        if error:
            return {
                "status": "failed",
                "error": error,
            }

        call_ids = [call.get("id") for call in calls]

        if not all(call_ids) or len(set(call_ids)) != len(call_ids):
            return {
                "status": "failed",
                "error": ("Identificadores de ferramentas inválidos."),
            }

        results: list[ToolMessage] = []

        call_count = state["tool_call_count"]

        for call in calls:
            if execution_expired(state):
                return {
                    "messages": results,
                    "tool_call_count": call_count,
                    "status": "failed",
                    "error": "Tempo limite de execução atingido.",
                }

            name = call["name"]
            arguments = call["args"]
            call_id = call["id"]

            call_count += 1

            result = self.executor.execute(
                name=name,
                arguments=arguments,
            )

            if result.success:
                # Preserva o formato textual utilizado
                # pelos testes da etapa 07.
                if isinstance(result.data, str):
                    content = result.data

                else:
                    content = result.model_dump_json()

            else:
                content = f"ERRO: {result.error}"

            results.append(
                ToolMessage(
                    content=content,
                    name=name,
                    tool_call_id=call_id,
                    status=("success" if result.success else "error"),
                )
            )

        if execution_expired(state):
            return {
                "messages": results,
                "tool_call_count": call_count,
                "status": "failed",
                "error": "Tempo limite de execução atingido.",
            }

        return {
            "messages": results,
            "tool_call_count": call_count,
        }

    def finalize(
        self,
        state: AgentState,
    ) -> dict[str, Any]:

        elapsed_time = time.perf_counter() - state["started_at"]

        status = "failed" if state.get("error") else "completed"

        logger.info(
            "Execução finalizada: %s | "
            "Status: %s | Tempo: %.2fs | "
            "Iterações: %d | Tools: %d",
            state["request_id"],
            status,
            elapsed_time,
            state["iteration_count"],
            state["tool_call_count"],
        )

        return {
            "status": status,
            "elapsed_time": elapsed_time,
        }
