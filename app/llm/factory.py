from functools import lru_cache

from app.llm.base import BaseLLMProvider
from app.llm.ollama_provider import OllamaProvider


@lru_cache
def get_llm_provider() -> BaseLLMProvider:
    return OllamaProvider()
