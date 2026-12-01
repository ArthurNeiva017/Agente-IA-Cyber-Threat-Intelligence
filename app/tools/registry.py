from dataclasses import dataclass

from langchain_core.tools import BaseTool

from app.core.logging import get_logger
from app.tools.schemas import (
    ToolCategory,
    ToolMetadata,
)

logger = get_logger(__name__)


@dataclass(slots=True)
class RegisteredTool:
    tool: BaseTool
    metadata: ToolMetadata


class ToolRegistry:
    def __init__(self) -> None:

        self._tools: dict[str, RegisteredTool] = {}

    def register(
        self,
        tool: BaseTool,
        metadata: ToolMetadata,
    ) -> None:

        if tool.name != metadata.name:
            raise ValueError("Nome da ferramenta e metadados não correspondem.")

        if tool.name in self._tools:
            raise ValueError(f"Ferramenta já registrada: {tool.name}")

        self._tools[tool.name] = RegisteredTool(
            tool=tool,
            metadata=metadata.model_copy(deep=True),
        )

        logger.info(
            "Ferramenta registrada: %s",
            tool.name,
        )

    def get(
        self,
        name: str,
    ) -> RegisteredTool | None:

        return self._tools.get(name)

    def exists(
        self,
        name: str,
    ) -> bool:

        return name in self._tools

    def list_metadata(
        self,
        enabled_only: bool = True,
    ) -> list[ToolMetadata]:

        return [
            registered.metadata.model_copy(deep=True)
            for registered in self._tools.values()
            if (registered.metadata.enabled or not enabled_only)
        ]

    def list_tools(
        self,
        enabled_only: bool = True,
    ) -> list[BaseTool]:

        return [
            registered.tool
            for registered in self._tools.values()
            if (registered.metadata.enabled or not enabled_only)
        ]

    def get_model_tools(self) -> list[BaseTool]:

        return [
            registered.tool
            for registered in self._tools.values()
            if (
                registered.metadata.enabled
                and registered.metadata.read_only
                and not registered.metadata.requires_approval
            )
        ]

    def list_by_category(
        self,
        category: ToolCategory,
        enabled_only: bool = True,
    ) -> list[ToolMetadata]:

        return [
            metadata
            for metadata in self.list_metadata(enabled_only=enabled_only)
            if metadata.category == category
        ]

    def set_enabled(
        self,
        name: str,
        enabled: bool,
    ) -> None:

        registered = self.get(name)

        if registered is None:
            raise KeyError(f"Ferramenta não registrada: {name}")

        registered.metadata = registered.metadata.model_copy(
            update={"enabled": enabled}
        )

    def count(
        self,
        enabled_only: bool = True,
    ) -> int:

        return len(self.list_tools(enabled_only=enabled_only))

    def unregister(
        self,
        name: str,
    ) -> None:

        if name not in self._tools:
            raise KeyError(f"Ferramenta não registrada: {name}")

        del self._tools[name]
