
from app.core.config import (
    Settings,
    get_settings,
)


def test_settings_instance():

    settings = Settings(_env_file=None)

    assert settings.app_name
    assert settings.ollama_model
    assert settings.ollama_embedding_model


def test_temperature_configuration():

    settings = Settings(_env_file=None)

    assert 0 <= settings.llm_temperature <= 2


def test_context_window():

    settings = Settings(_env_file=None)

    assert settings.llm_context_window > 0


def test_settings_cache():

    first = get_settings()
    second = get_settings()

    assert first is second

