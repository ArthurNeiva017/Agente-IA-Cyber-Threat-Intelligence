from unittest.mock import Mock

import pytest
from langchain_core.messages import (
    AIMessage,
    ToolMessage,
)
from langchain_core.tools import tool

from app.agent import CTIAgent
from app.agent.loop import AgentLimits
from app.context import ContextSnapshot


@tool
def sample_tool() -> str:
    """Retorna um resultado de teste."""

    return "TEST_RESULT"


def make_tool_call(
    name: str = "sample_tool",
    call_id: str = "call-001",
    args: dict | None = None,
) -> AIMessage:

    return AIMessage(
        content="",
        tool_calls=[
            {
                "name": name,
                "args": args or {},
                "id": call_id,
            }
        ],
    )


@pytest.fixture
def context_builder():

    builder = Mock()

    builder.build.return_value = ContextSnapshot(
        system_prompt="Você é um agente de CTI.",
        context_hash="test-loop-context",
        document_count=4,
        character_count=26,
    )

    return builder


def create_agent(
    context_builder,
    responses,
):

    llm = Mock()

    bound_model = Mock()

    bound_model.invoke.side_effect = responses

    llm.bind_tools.return_value = bound_model

    agent = CTIAgent(
        llm=llm,
        context_builder=context_builder,
        tools=[sample_tool],
    )

    return agent, bound_model


def test_tools_bound_to_model(context_builder):

    agent, _ = create_agent(
        context_builder,
        [AIMessage(content="Resposta.")],
    )

    agent.llm.bind_tools.assert_called_once()


def test_response_without_tools(context_builder):

    agent, model = create_agent(
        context_builder,
        [AIMessage(content="Resposta direta.")],
    )

    result = agent.ask("O que é CTI?")

    assert result.status == "completed"
    assert result.answer == "Resposta direta."
    assert result.metrics.iteration_count == 1
    assert result.metrics.tool_call_count == 0
    assert model.invoke.call_count == 1


def test_single_tool_execution(context_builder):

    agent, model = create_agent(
        context_builder,
        [
            make_tool_call(),
            AIMessage(content="Consulta concluída."),
        ],
    )

    result = agent.ask("Execute a ferramenta.")

    assert result.status == "completed"
    assert result.metrics.iteration_count == 2
    assert result.metrics.tool_call_count == 1
    assert model.invoke.call_count == 2


def test_tool_result_forwarded(context_builder):

    agent, model = create_agent(
        context_builder,
        [
            make_tool_call(),
            AIMessage(content="Resultado interpretado."),
        ],
    )

    result = agent.ask("Execute a ferramenta.")

    assert result.status == "completed"

    messages = model.invoke.call_args_list[1].args[0]

    assert isinstance(messages[-1], ToolMessage)

    assert messages[-1].content == "TEST_RESULT"

    assert messages[-1].tool_call_id == "call-001"


def test_multiple_iterations(context_builder):

    agent, _ = create_agent(
        context_builder,
        [
            make_tool_call(call_id="call-001"),
            make_tool_call(call_id="call-002"),
            AIMessage(content="Análise final."),
        ],
    )

    result = agent.ask("Realize duas consultas.")

    assert result.status == "completed"
    assert result.metrics.iteration_count == 3
    assert result.metrics.tool_call_count == 2


def test_unknown_tool_is_not_executed(
    context_builder,
):

    agent, model = create_agent(
        context_builder,
        [
            make_tool_call(name="unknown_tool"),
            AIMessage(content="Ferramenta indisponível."),
        ],
    )

    result = agent.ask("Execute a ferramenta.")

    assert result.status == "completed"

    messages = model.invoke.call_args_list[1].args[0]

    assert isinstance(messages[-1], ToolMessage)

    assert "não autorizada" in messages[-1].content


def test_invalid_tool_arguments(context_builder):

    agent, model = create_agent(
        context_builder,
        [
            make_tool_call(args={"unexpected": "value"}),
            AIMessage(content="Argumentos inválidos."),
        ],
    )

    result = agent.ask("Execute a ferramenta.")

    assert result.status == "completed"

    messages = model.invoke.call_args_list[1].args[0]

    assert "ERRO" in messages[-1].content


def test_iteration_limit(
    context_builder,
    monkeypatch,
):

    monkeypatch.setattr(
        "app.agent.nodes.get_agent_limits",
        lambda: AgentLimits(
            max_iterations=2,
            max_tool_calls=10,
            execution_timeout=180,
        ),
    )

    agent, model = create_agent(
        context_builder,
        [
            make_tool_call(call_id="call-001"),
            make_tool_call(call_id="call-002"),
        ],
    )

    result = agent.ask("Continue consultando.")

    assert result.status == "failed"
    assert result.error
    assert result.metrics.iteration_count == 2
    assert result.metrics.tool_call_count == 1
    assert model.invoke.call_count == 2


def test_tool_call_limit(
    context_builder,
    monkeypatch,
):

    monkeypatch.setattr(
        "app.agent.nodes.get_agent_limits",
        lambda: AgentLimits(
            max_iterations=5,
            max_tool_calls=1,
            execution_timeout=180,
        ),
    )

    agent, _ = create_agent(
        context_builder,
        [
            make_tool_call(call_id="call-001"),
            make_tool_call(call_id="call-002"),
        ],
    )

    result = agent.ask("Continue consultando.")

    assert result.status == "failed"
    assert result.metrics.tool_call_count == 1
    assert "Limite de chamadas" in result.error


def test_execution_timeout(
    context_builder,
    monkeypatch,
):

    monkeypatch.setattr(
        "app.agent.nodes.get_agent_limits",
        lambda: AgentLimits(
            max_iterations=5,
            max_tool_calls=10,
            execution_timeout=0,
        ),
    )

    agent, model = create_agent(
        context_builder,
        [AIMessage(content="Resposta.")],
    )

    result = agent.ask("Teste.")

    assert result.status == "failed"
    assert "Tempo limite" in result.error
    assert model.invoke.call_count == 0


def test_model_failure_during_loop(context_builder):

    agent, _ = create_agent(
        context_builder,
        [
            make_tool_call(),
            RuntimeError("Model unavailable"),
        ],
    )

    result = agent.ask("Execute a ferramenta.")

    assert result.status == "failed"
    assert result.metrics.iteration_count == 2
    assert result.metrics.tool_call_count == 1


def test_accumulated_token_metrics(context_builder):

    first = make_tool_call()

    first.usage_metadata = {
        "input_tokens": 100,
        "output_tokens": 20,
        "total_tokens": 120,
    }

    second = AIMessage(
        content="Resposta final.",
        usage_metadata={
            "input_tokens": 150,
            "output_tokens": 50,
            "total_tokens": 200,
        },
    )

    agent, _ = create_agent(
        context_builder,
        [first, second],
    )

    result = agent.ask("Teste.")

    assert result.status == "completed"
    assert result.metrics.prompt_tokens == 250
    assert result.metrics.completion_tokens == 70
    assert result.metrics.total_tokens == 320
