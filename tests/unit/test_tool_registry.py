import pytest
from langchain_core.tools import tool

from app.tools.factory import build_tool_registry
from app.tools.registry import ToolRegistry
from app.tools.schemas import (
    ToolCategory,
    ToolMetadata,
)


@tool
def sample_tool() -> str:
    """Ferramenta de teste."""

    return "OK"


def make_metadata(**kwargs):

    values = {
        "name": "sample_tool",
        "description": "Ferramenta de teste.",
        "category": ToolCategory.LOCAL,
    }

    values.update(kwargs)

    return ToolMetadata(**values)


def test_register_tool():

    registry = ToolRegistry()

    registry.register(
        sample_tool,
        make_metadata(),
    )

    assert registry.exists("sample_tool")
    assert registry.count() == 1


def test_duplicate_tool():

    registry = ToolRegistry()

    registry.register(
        sample_tool,
        make_metadata(),
    )

    with pytest.raises(ValueError):
        registry.register(
            sample_tool,
            make_metadata(),
        )


def test_metadata_name_mismatch():

    registry = ToolRegistry()

    with pytest.raises(ValueError):
        registry.register(
            sample_tool,
            make_metadata(name="invalid_name"),
        )


def test_get_unknown_tool():

    registry = ToolRegistry()

    assert registry.get("unknown") is None


def test_disable_tool():

    registry = ToolRegistry()

    registry.register(
        sample_tool,
        make_metadata(),
    )

    registry.set_enabled(
        "sample_tool",
        False,
    )

    assert registry.count() == 0

    assert registry.count(enabled_only=False) == 1


def test_enable_tool():

    registry = ToolRegistry()

    registry.register(
        sample_tool,
        make_metadata(enabled=False),
    )

    registry.set_enabled(
        "sample_tool",
        True,
    )

    assert registry.count() == 1


def test_list_by_category():

    registry = ToolRegistry()

    registry.register(
        sample_tool,
        make_metadata(),
    )

    assert len(registry.list_by_category(ToolCategory.LOCAL)) == 1

    assert registry.list_by_category(ToolCategory.RANSOMWARE) == []


def test_unregister_tool():

    registry = ToolRegistry()

    registry.register(
        sample_tool,
        make_metadata(),
    )

    registry.unregister("sample_tool")

    assert not registry.exists("sample_tool")


def test_approval_tool_not_exposed():

    registry = ToolRegistry()

    registry.register(
        sample_tool,
        make_metadata(requires_approval=True),
    )

    assert registry.get_model_tools() == []


def test_write_tool_not_exposed():

    registry = ToolRegistry()

    registry.register(
        sample_tool,
        make_metadata(read_only=False),
    )

    assert registry.get_model_tools() == []


def test_default_registry():

    registry = build_tool_registry()

    assert registry.count() == 2

    assert registry.exists("get_current_datetime")

    assert registry.exists("get_agent_capabilities")
