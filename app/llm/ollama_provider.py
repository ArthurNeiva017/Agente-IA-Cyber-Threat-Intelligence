from typing import Any

from langchain_ollama import ChatOllama
from ollama import Client

from app.core.config import settings
from app.core.exceptions import LLMProviderError
from app.core.logging import get_logger
from app.llm.base import BaseLLMProvider

logger = get_logger(__name__)


class OllamaProvider(BaseLLMProvider):
    def __init__(self) -> None:

        self.base_url = settings.ollama_base_url

        self.client = Client(
            host=self.base_url,
            timeout=settings.llm_timeout,
        )

    def get_chat_model(
        self,
        model: str | None = None,
    ) -> ChatOllama:

        selected_model = model or settings.ollama_model

        return ChatOllama(
            model=selected_model,
            base_url=self.base_url,
            temperature=settings.llm_temperature,
            num_ctx=settings.llm_context_window,
            num_predict=settings.llm_max_tokens,
            reasoning=False,
            client_kwargs={
                "timeout": settings.llm_timeout,
            },
        )

    def health_check(self) -> bool:

        try:
            self.client.list()
            return True

        except Exception as exc:
            logger.warning(
                "Ollama indisponível: %s",
                type(exc).__name__,
            )
            return False

    def list_models(self) -> list[str]:

        try:
            response = self.client.list()

            return [model.model for model in response.models]

        except Exception as exc:
            raise LLMProviderError("Não foi possível listar os modelos.") from exc

    def get_provider_info(self) -> dict[str, Any]:

        return {
            "provider": "ollama",
            "base_url": self.base_url,
            "primary_model": settings.ollama_model,
            "fallback_model": (settings.ollama_fallback_model),
            "embedding_model": (settings.ollama_embedding_model),
            "available": self.health_check(),
        }
