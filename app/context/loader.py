from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path

from app.core.exceptions import ConfigurationError
from app.core.logging import get_logger

logger = get_logger(__name__)

CONTEXT_DIR = Path(__file__).resolve().parent

CONTEXT_FILES = (
    "identity.md",
    "objectives.md",
    "policies.md",
    "instructions.md",
)


@dataclass(frozen=True, slots=True)
class ContextDocument:
    name: str
    content: str
    checksum: str


class ContextLoader:
    def __init__(
        self,
        context_dir: Path | None = None,
        max_file_size: int = 64 * 1024,
    ) -> None:

        self.context_dir = (context_dir or CONTEXT_DIR).resolve()

        self.max_file_size = max_file_size

    def load_document(
        self,
        filename: str,
    ) -> ContextDocument:

        if filename not in CONTEXT_FILES:
            raise ConfigurationError(f"Documento não autorizado: {filename}")

        path = (self.context_dir / filename).resolve()

        if path.parent != self.context_dir:
            raise ConfigurationError("Caminho de contexto inválido.")

        if not path.is_file():
            raise ConfigurationError(f"Documento não encontrado: {filename}")

        try:
            if path.stat().st_size > self.max_file_size:
                raise ConfigurationError(f"Documento muito grande: {filename}")

            content = path.read_text(encoding="utf-8-sig").strip()

        except (OSError, UnicodeError) as exc:
            raise ConfigurationError(f"Falha ao ler contexto: {filename}") from exc

        if not content:
            raise ConfigurationError(f"Documento vazio: {filename}")

        checksum = sha256(content.encode("utf-8")).hexdigest()

        logger.debug(
            "Contexto carregado: %s",
            filename,
        )

        return ContextDocument(
            name=filename,
            content=content,
            checksum=checksum,
        )

    def load_all(
        self,
    ) -> dict[str, ContextDocument]:

        documents = {
            filename: self.load_document(filename) for filename in CONTEXT_FILES
        }

        logger.info(
            "Contexto carregado: %d documentos.",
            len(documents),
        )

        return documents
