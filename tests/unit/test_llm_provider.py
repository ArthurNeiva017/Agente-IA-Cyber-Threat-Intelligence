
from types import SimpleNamespace
from unittest.mock import Mock

from app.llm.base import BaseLLMProvider
from app.llm.ollama_provider import OllamaProvider


def test_provider_contract():

    provider = OllamaProvider()

    assert isinstance(
        provider,
        BaseLLMProvider,
    )


def test_provider_health_check():

    provider = OllamaProvider()
    provider.client = Mock()

    provider.client.list.return_value = None

    assert provider.health_check() is True


def test_provider_unavailable():

    provider = OllamaProvider()
    provider.client = Mock()

    provider.client.list.side_effect = (
        ConnectionError("Unavailable")
    )

    assert provider.health_check() is False


def test_provider_list_models():

    provider = OllamaProvider()
    provider.client = Mock()

    provider.client.list.return_value = (
        SimpleNamespace(
            models=[
                SimpleNamespace(
                    model="qwen3.5:9b"
                ),
                SimpleNamespace(
                    model="bge-m3:latest"
                ),
            ]
        )
    )

    assert provider.list_models() == [
        "qwen3.5:9b",
        "bge-m3:latest",
    ]
