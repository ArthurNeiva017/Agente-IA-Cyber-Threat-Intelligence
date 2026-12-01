from collections.abc import Sequence
from uuid import uuid4

from langchain_core.language_models.chat_models import (
    BaseChatModel,
)
from langchain_core.messages import (
    AIMessage,
    BaseMessage,
    HumanMessage,
)
from langchain_core.tools import BaseTool

from app.agent.graph import build_agent_graph
from app.agent.nodes import AgentNodes
from app.context import SystemPromptBuilder
from app.core.config import settings
from app.core.logging import get_logger
from app.llm.factory import get_llm_provider
from app.schemas.agent import (
    AgentMetrics,
    AgentRequest,
    AgentResponse,
)
from app.tools.factory import build_tool_registry
from app.tools.registry import ToolRegistry
from app.tools.schemas import (
    ToolCategory,
    ToolMetadata,
)

logger = get_logger(__name__)


class CTIAgent:
    def __init__(
        self,
        llm: BaseChatModel | None = None,
        context_builder: SystemPromptBuilder | None = None,
        tools: Sequence[BaseTool] | None = None,
        tool_registry: ToolRegistry | None = None,
    ) -> None:

        using_default_llm = llm is None

        if llm is None:
            provider = get_llm_provider()
            llm = provider.get_chat_model()

        self.llm = llm

        self.context_builder = context_builder or SystemPromptBuilder()

        if tool_registry is not None and tools is not None:
            raise ValueError("Forneça tools ou tool_registry, não ambos.")

        if tool_registry is not None:
            self.tool_registry = tool_registry

        elif tools is not None:
            self.tool_registry = ToolRegistry()

            for tool in tools:
                self.tool_registry.register(
                    tool=tool,
                    metadata=ToolMetadata(
                        name=tool.name,
                        description=tool.description,
                        category=ToolCategory.LOCAL,
                    ),
                )

        elif using_default_llm:
            self.tool_registry = build_tool_registry()

        else:
            self.tool_registry = ToolRegistry()

        self.tools = self.tool_registry.get_model_tools()

        self.nodes = AgentNodes(
            llm=self.llm,
            context_builder=self.context_builder,
            tools=self.tools,
            tool_registry=self.tool_registry,
        )

        self.graph = build_agent_graph(self.nodes)

        logger.info(
            "Agent Harness inicializado com %d ferramentas.",
            len(self.tools),
        )

    def invoke(
        self,
        request: AgentRequest,
        history: Sequence[BaseMessage] | None = None,
    ) -> AgentResponse:

        request_id = str(uuid4())

        messages = list(history or [])

        for message in messages:
            if not isinstance(
                message,
                (HumanMessage, AIMessage),
            ):
                return AgentResponse(
                    request_id=request_id,
                    session_id=request.session_id,
                    status="failed",
                    error="Histórico inválido.",
                )

            if isinstance(message, AIMessage) and (
                message.tool_calls or message.invalid_tool_calls
            ):
                return AgentResponse(
                    request_id=request_id,
                    session_id=request.session_id,
                    status="failed",
                    error=("Tool Calls ainda não suportadas no histórico."),
                )

        messages.append(HumanMessage(content=request.message))

        initial_state = {
            "request_id": request_id,
            "session_id": request.session_id,
            "messages": messages,
            "status": "pending",
        }

        try:
            result = self.graph.invoke(
                initial_state,
                config={
                    "recursion_limit": (settings.agent_recursion_limit),
                },
            )

            metrics = AgentMetrics(
                elapsed_time=result.get("elapsed_time", 0.0),
                iteration_count=result.get("iteration_count", 0),
                tool_call_count=result.get("tool_call_count", 0),
                prompt_tokens=result.get("prompt_tokens", 0),
                completion_tokens=result.get("completion_tokens", 0),
            )

            return AgentResponse(
                request_id=request_id,
                session_id=request.session_id,
                status=result["status"],
                answer=result.get("response", ""),
                context_hash=result.get("context_hash", ""),
                error=result.get("error"),
                metrics=metrics,
            )

        except Exception:
            if settings.debug:
                logger.exception("Falha no Agent Harness")

            else:
                logger.error("Falha interna no Agent Harness.")

            return AgentResponse(
                request_id=request_id,
                session_id=request.session_id,
                status="failed",
                error=("Falha interna na execução do agente."),
            )

    def ask(
        self,
        message: str,
        session_id: str | None = None,
        history: Sequence[BaseMessage] | None = None,
    ) -> AgentResponse:

        request_data = {
            "message": message,
        }

        if session_id is not None:
            request_data["session_id"] = session_id

        request = AgentRequest(**request_data)

        return self.invoke(
            request=request,
            history=history,
        )
