from abc import ABC, abstractmethod
from typing import Any

from langchain_core.language_models.chat_models import (
    BaseChatModel,
)


class BaseLLMProvider(ABC):
    @abstractmethod
    def get_chat_model(
        self,
        model: str | None = None,
    ) -> BaseChatModel:
        """Retorna um modelo de conversação."""
        raise NotImplementedError

    @abstractmethod
    def health_check(self) -> bool:
        """Verifica a disponibilidade do provedor."""
        raise NotImplementedError

    @abstractmethod
    def list_models(self) -> list[str]:
        """Retorna os modelos disponíveis."""
        raise NotImplementedError

    @abstractmethod
    def get_provider_info(self) -> dict[str, Any]:
        """Retorna informações do provedor."""
        raise NotImplementedError
