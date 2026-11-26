from app.core.config import settings
from app.core.exceptions import (
    CTIAgentError,
    ModelNotAvailableError,
)
from app.core.logging import (
    get_logger,
    setup_logging,
)
from app.llm.factory import get_llm_provider


def main() -> int:

    setup_logging()

    logger = get_logger("main")

    logger.info("Inicializando CTI AI Agent")

    print("=" * 60)
    print(settings.app_name)
    print(f"Versão: {settings.app_version}")
    print(f"Ambiente: {settings.app_env}")
    print("=" * 60)

    try:
        provider = get_llm_provider()

        if not provider.health_check():
            logger.error("O serviço Ollama está indisponível.")
            return 1

        models = provider.list_models()

        print("\nProvedor: Ollama")
        print("Status: Online")

        print("\nModelos instalados:")

        for model in models:
            print(f"  - {model}")

        required = [
            settings.ollama_model,
            settings.ollama_embedding_model,
        ]

        for model in required:
            normalized = model if ":" in model else f"{model}:latest"

            if normalized not in models:
                raise ModelNotAvailableError(f"Modelo não instalado: {model}")

        print("\nModelo principal:")
        print(settings.ollama_model)

        print("\nModelo de embeddings:")
        print(settings.ollama_embedding_model)

        print("\nStatus da arquitetura: OK")

        logger.info("Inicialização concluída com sucesso.")

        return 0

    except CTIAgentError as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
