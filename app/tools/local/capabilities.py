import json

from langchain_core.tools import BaseTool, tool

from app.tools.registry import ToolRegistry


def create_capabilities_tool(
    registry: ToolRegistry,
) -> BaseTool:

    @tool
    def get_agent_capabilities() -> str:
        """Consulta as ferramentas atualmente disponíveis no agente."""

        available_names = {item.name for item in registry.get_model_tools()}

        capabilities = [
            {
                "name": metadata.name,
                "description": metadata.description,
                "category": metadata.category.value,
                "source": metadata.source,
            }
            for metadata in registry.list_metadata()
            if metadata.name in available_names
        ]

        return json.dumps(
            {
                "available_tools": capabilities,
                "total_tools": len(capabilities),
            },
            ensure_ascii=False,
        )

    return get_agent_capabilities
