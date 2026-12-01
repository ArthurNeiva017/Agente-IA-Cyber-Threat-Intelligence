from langchain_core.tools import tool

from app.tools.executor import ToolExecutor
from app.tools.registry import ToolRegistry
from app.tools.schemas import (
    ToolCategory,
    ToolMetadata,
)


@tool
def sample_tool() -> str:
    """Retorna um resultado textual."""

    return "TEST_RESULT"


@tool
def json_tool() -> str:
    """Retorna dados JSON."""

    return '{"value": 123}'


@tool
def failing_tool() -> str:
    """Simula uma falha."""

    raise RuntimeError("Simulated failure")


@tool
def large_tool() -> str:
    """Simula uma saída extensa."""

    return "A" * 20000


def create_executor(
    selected_tool,
    **kwargs,
):

    registry = ToolRegistry()

    metadata = ToolMetadata(
        name=selected_tool.name,
        description=selected_tool.description,
        category=ToolCategory.LOCAL,
        **kwargs,
    )

    registry.register(
        selected_tool,
        metadata,
    )

    return ToolExecutor(registry)


def test_successful_execution():

    executor = create_executor(sample_tool)

    result = executor.execute(
        "sample_tool",
        {},
    )

    assert result.success is True

    assert result.data == "TEST_RESULT"

    assert result.elapsed_time >= 0


def test_json_result():

    executor = create_executor(json_tool)

    result = executor.execute(
        "json_tool",
        {},
    )

    assert result.success is True

    assert result.data == {"value": 123}


def test_unknown_tool():

    executor = ToolExecutor(ToolRegistry())

    result = executor.execute(
        "unknown_tool",
        {},
    )

    assert result.success is False

    assert result.error


def test_disabled_tool():

    executor = create_executor(
        sample_tool,
        enabled=False,
    )

    result = executor.execute(
        "sample_tool",
        {},
    )

    assert result.success is False

    assert "desabilitada" in result.error


def test_write_tool_blocked():

    executor = create_executor(
        sample_tool,
        read_only=False,
    )

    result = executor.execute(
        "sample_tool",
        {},
    )

    assert result.success is False


def test_approval_required():

    executor = create_executor(
        sample_tool,
        requires_approval=True,
    )

    result = executor.execute(
        "sample_tool",
        {},
    )

    assert result.success is False

    assert "aprovação" in result.error


def test_unexpected_arguments():

    executor = create_executor(sample_tool)

    result = executor.execute(
        "sample_tool",
        {"unexpected": "value"},
    )

    assert result.success is False


def test_tool_failure():

    executor = create_executor(failing_tool)

    result = executor.execute(
        "failing_tool",
        {},
    )

    assert result.success is False

    assert result.error

    assert result.data is None


def test_output_truncation():

    executor = create_executor(large_tool)

    result = executor.execute(
        "large_tool",
        {},
    )

    assert result.success is True

    assert result.truncated is True

    assert result.data["partial"] is True


def test_source_metadata():

    executor = create_executor(
        sample_tool,
        source="test_source",
    )

    result = executor.execute(
        "sample_tool",
        {},
    )

    assert result.source == "test_source"


def test_capabilities_tool():

    from app.tools.factory import (
        build_tool_registry,
    )

    executor = ToolExecutor(build_tool_registry())

    result = executor.execute(
        "get_agent_capabilities",
        {},
    )

    assert result.success is True

    assert result.data["total_tools"] == 2
