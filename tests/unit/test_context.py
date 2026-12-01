from pathlib import Path

import pytest
from langchain_core.messages import SystemMessage

from app.context.loader import (
    CONTEXT_FILES,
    ContextLoader,
)
from app.context.prompt_builder import (
    SystemPromptBuilder,
)
from app.core.exceptions import ConfigurationError


@pytest.fixture
def context_dir(tmp_path: Path) -> Path:

    for filename in CONTEXT_FILES:
        path = tmp_path / filename

        path.write_text(
            f"# {filename}\nContexto de teste.",
            encoding="utf-8",
        )

    return tmp_path


def test_load_single_document(context_dir):

    loader = ContextLoader(context_dir)

    document = loader.load_document("identity.md")

    assert document.name == "identity.md"
    assert document.content
    assert len(document.checksum) == 64


def test_load_all_documents(context_dir):

    loader = ContextLoader(context_dir)

    documents = loader.load_all()

    assert len(documents) == 4
    assert "policies.md" in documents


def test_missing_document(context_dir):

    (context_dir / "identity.md").unlink()

    loader = ContextLoader(context_dir)

    with pytest.raises(ConfigurationError):
        loader.load_document("identity.md")


def test_empty_document(context_dir):

    (context_dir / "identity.md").write_text(
        "",
        encoding="utf-8",
    )

    loader = ContextLoader(context_dir)

    with pytest.raises(ConfigurationError):
        loader.load_document("identity.md")


def test_unauthorized_document(context_dir):

    loader = ContextLoader(context_dir)

    with pytest.raises(ConfigurationError):
        loader.load_document("../secret.env")


def test_document_size_limit(context_dir):

    loader = ContextLoader(
        context_dir=context_dir,
        max_file_size=5,
    )

    with pytest.raises(ConfigurationError):
        loader.load_document("identity.md")


def test_build_system_prompt(context_dir):

    builder = SystemPromptBuilder(loader=ContextLoader(context_dir))

    snapshot = builder.build()

    assert snapshot.document_count == 4
    assert "<POLICIES>" in snapshot.system_prompt
    assert "<IDENTITY>" in snapshot.system_prompt
    assert "<OBJECTIVES>" in snapshot.system_prompt
    assert "<INSTRUCTIONS>" in snapshot.system_prompt


def test_policies_before_identity(context_dir):

    builder = SystemPromptBuilder(loader=ContextLoader(context_dir))

    prompt = builder.build().system_prompt

    assert prompt.index("<POLICIES>") < prompt.index("<IDENTITY>")


def test_context_hash_is_deterministic(context_dir):

    builder = SystemPromptBuilder(loader=ContextLoader(context_dir))

    first = builder.build()
    second = builder.build()

    assert first.context_hash == second.context_hash


def test_context_hash_changes(context_dir):

    builder = SystemPromptBuilder(loader=ContextLoader(context_dir))

    first = builder.build()

    (context_dir / "identity.md").write_text(
        "Identidade atualizada.",
        encoding="utf-8",
    )

    second = builder.build()

    assert first.context_hash != second.context_hash


def test_system_message(context_dir):

    builder = SystemPromptBuilder(loader=ContextLoader(context_dir))

    message = builder.build_system_message()

    assert isinstance(message, SystemMessage)
    assert message.content


def test_prompt_size_limit(context_dir):

    builder = SystemPromptBuilder(
        loader=ContextLoader(context_dir),
        max_prompt_chars=10,
    )

    with pytest.raises(ConfigurationError):
        builder.build()
