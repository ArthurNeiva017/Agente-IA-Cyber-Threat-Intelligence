from app.tools.local.capabilities import (
    create_capabilities_tool,
)
from app.tools.local.datetime import (
    get_current_datetime,
)
from app.tools.registry import ToolRegistry
from app.tools.schemas import (
    ToolCategory,
    ToolMetadata,
    ToolRiskLevel,
)


def build_tool_registry() -> ToolRegistry:

    registry = ToolRegistry()

    registry.register(
        tool=get_current_datetime,
        metadata=ToolMetadata(
            name="get_current_datetime",
            description=("Consulta a data e horário atuais em UTC."),
            category=ToolCategory.LOCAL,
            source="system_clock",
            risk_level=ToolRiskLevel.LOW,
            tags=[
                "datetime",
                "timestamp",
                "utc",
            ],
        ),
    )

    capabilities_tool = create_capabilities_tool(registry)

    registry.register(
        tool=capabilities_tool,
        metadata=ToolMetadata(
            name="get_agent_capabilities",
            description=("Consulta as ferramentas disponíveis."),
            category=ToolCategory.LOCAL,
            source="tool_registry",
            risk_level=ToolRiskLevel.LOW,
            tags=[
                "capabilities",
                "tools",
                "registry",
            ],
        ),
    )

    return registry
