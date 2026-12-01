import json
import time
from typing import Any

from app.core.logging import get_logger
from app.tools.registry import ToolRegistry
from app.tools.schemas import ToolResult

logger = get_logger(__name__)


class ToolExecutor:
    def __init__(
        self,
        registry: ToolRegistry,
        max_output_chars: int = 12000,
    ) -> None:

        self.registry = registry
        self.max_output_chars = max_output_chars

    def execute(
        self,
        name: str,
        arguments: dict[str, Any],
    ) -> ToolResult:

        started_at = time.perf_counter()

        registered = self.registry.get(name)

        if registered is None:
            return ToolResult(
                tool_name=name,
                success=False,
                error=("Ferramenta não autorizada ou indisponível."),
            )

        metadata = registered.metadata

        if not metadata.enabled:
            return ToolResult(
                tool_name=name,
                success=False,
                error="Ferramenta desabilitada.",
                source=metadata.source,
            )

        if not metadata.read_only:
            return ToolResult(
                tool_name=name,
                success=False,
                error="Operação de escrita não autorizada.",
                source=metadata.source,
            )

        if metadata.requires_approval:
            return ToolResult(
                tool_name=name,
                success=False,
                error="A ferramenta exige aprovação.",
                source=metadata.source,
            )

        try:
            if not isinstance(arguments, dict):
                raise ValueError("Argumentos inválidos.")

            tool = registered.tool

            unexpected = set(arguments) - set(tool.args)

            if unexpected:
                raise ValueError("Argumentos não autorizados.")

            output = tool.invoke(arguments)

            if isinstance(output, str):
                try:
                    data = json.loads(output)

                except json.JSONDecodeError:
                    data = output

            else:
                data = output

            serialized = json.dumps(
                data,
                ensure_ascii=False,
                default=str,
            )

            truncated = len(serialized) > self.max_output_chars

            if truncated:
                data = {
                    "partial": True,
                    "preview": serialized[: self.max_output_chars],
                }

            elapsed = time.perf_counter() - started_at

            logger.info(
                "Tool executada: %s | Tempo: %.4fs",
                name,
                elapsed,
            )

            return ToolResult(
                tool_name=name,
                success=True,
                data=data,
                source=metadata.source,
                elapsed_time=elapsed,
                truncated=truncated,
            )

        except Exception as exc:
            elapsed = time.perf_counter() - started_at

            logger.warning(
                "Falha na ferramenta %s: %s",
                name,
                type(exc).__name__,
            )

            return ToolResult(
                tool_name=name,
                success=False,
                error=("ERRO: não foi possível executar a ferramenta solicitada."),
                source=metadata.source,
                elapsed_time=elapsed,
            )
