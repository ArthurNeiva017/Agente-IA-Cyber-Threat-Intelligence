from unittest.mock import Mock

import pytest
from langchain_core.language_models.fake_chat_models import (
    FakeListChatModel,
)
from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage,
)

from app.agent import CTIAgent
from app.context import ContextSnapshot
from app.schemas.agent import AgentRequest


@pytest.fixture
def context_builder():

    builder = Mock()

    builder.build.return_value = ContextSnapshot(
        system_prompt="Você é um agente de CTI.",
        context_hash="test-context-hash",
        document_count=4,
        character_count=26,
    )

    return builder


@pytest.fixture
def agent(context_builder):

    llm = FakeListChatModel(responses=["Resposta de teste do CTI AI Agent."])

    return CTIAgent(
        llm=llm,
        context_builder=context_builder,
    )


def test_agent_initialization(agent):

    assert agent.graph is not None
    assert agent.nodes is not None


def test_agent_request_validation():

    request = AgentRequest(message="Teste de CTI.")

    assert request.message == "Teste de CTI."
    assert request.session_id


def test_empty_request():

    with pytest.raises(ValueError):
        AgentRequest(message="   ")


def test_successful_execution(agent):

    response = agent.ask("O que é CTI?")

    assert response.status == "completed"
    assert response.answer
    assert response.error is None


def test_request_id(agent):

    first = agent.ask("Primeira pergunta.")
    second = agent.ask("Segunda pergunta.")

    assert first.request_id != second.request_id


def test_session_id(agent):

    response = agent.ask(
        message="Teste de sessão.",
        session_id="session-test",
    )

    assert response.session_id == "session-test"


def test_context_hash(agent):

    response = agent.ask("Teste.")

    assert response.context_hash == "test-context-hash"


def test_execution_metrics(agent):

    response = agent.ask("Teste.")

    assert response.metrics.iteration_count == 1
    assert response.metrics.tool_call_count == 0
    assert response.metrics.elapsed_time >= 0


def test_history(agent):

    history = [
        HumanMessage(content="O que é ransomware?"),
        AIMessage(content="Um tipo de ameaça."),
    ]

    response = agent.ask(
        message="Explique melhor.",
        history=history,
    )

    assert response.status == "completed"

    # O histórico original não deve ser alterado.
    assert len(history) == 2


def test_invalid_history(agent):

    history = [SystemMessage(content="Instrução não autorizada.")]

    response = agent.ask(
        message="Teste.",
        history=history,
    )

    assert response.status == "failed"
    assert response.error == "Histórico inválido."


def test_context_failure(
    agent,
    context_builder,
):

    context_builder.build.side_effect = RuntimeError("Context unavailable")

    response = agent.ask("Teste.")

    assert response.status == "failed"
    assert response.error
    assert response.metrics.iteration_count == 0


def test_llm_failure(context_builder):

    llm = Mock()

    llm.invoke.side_effect = RuntimeError("Model unavailable")

    agent = CTIAgent(
        llm=llm,
        context_builder=context_builder,
    )

    response = agent.ask("Teste.")

    assert response.status == "failed"
    assert response.error
    assert response.metrics.iteration_count == 1


def test_context_and_history_forwarded(
    context_builder,
):

    llm = Mock()

    llm.invoke.return_value = AIMessage(content="Resposta de teste.")

    agent = CTIAgent(
        llm=llm,
        context_builder=context_builder,
    )

    response = agent.ask(
        message="Nova pergunta.",
        history=[
            HumanMessage(content="Pergunta anterior."),
            AIMessage(content="Resposta anterior."),
        ],
    )

    assert response.status == "completed"

    messages = llm.invoke.call_args.args[0]

    assert isinstance(
        messages[0],
        SystemMessage,
    )

    assert len(messages) == 4

    assert messages[-1].content == "Nova pergunta."


def test_empty_llm_response(context_builder):

    llm = Mock()

    llm.invoke.return_value = AIMessage(content="")

    agent = CTIAgent(
        llm=llm,
        context_builder=context_builder,
    )

    response = agent.ask("Teste.")

    assert response.status == "failed"
