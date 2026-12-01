from uuid import uuid4

from langchain_core.messages import (
    AIMessage,
    BaseMessage,
    HumanMessage,
)
from pydantic import ValidationError

from app.agent import CTIAgent
from app.core.config import settings
from app.core.logging import setup_logging

MAX_HISTORY_MESSAGES = 4


def show_banner() -> None:

    print("=" * 65)
    print("              THREAT INTEL HUB")
    print("                 CTI AI AGENT")
    print("=" * 65)

    print(f"Versão: {settings.app_version}")
    print(f"Modelo: {settings.ollama_model}")

    print("\nComandos disponíveis:")
    print("  /help    - Exibir comandos")
    print("  /clear   - Limpar a conversa")
    print("  /status  - Exibir informações")
    print("  /exit    - Encerrar o agente")

    print("=" * 65)


def run_cli() -> None:

    setup_logging()

    agent = CTIAgent()

    session_id = str(uuid4())

    history: list[BaseMessage] = []

    show_banner()

    while True:
        try:
            question = input("\nVocê > ").strip()

        except (KeyboardInterrupt, EOFError):
            print("\nAgente encerrado.")
            break

        if not question:
            continue

        if question.lower() == "/exit":
            print("\nAgente encerrado.")
            break

        if question.lower() == "/help":
            show_banner()
            continue

        if question.lower() == "/clear":
            history.clear()
            session_id = str(uuid4())

            print("\nNova sessão iniciada.")

            continue

        if question.lower() == "/status":
            print("\nInformações da sessão:")
            print(f"Session ID: {session_id}")
            print(f"Modelo: {settings.ollama_model}")
            print(f"Mensagens: {len(history)}")
            print(f"Tools disponíveis: {len(agent.tools)}")
            print("  /tools   - Listar ferramentas disponíveis")

            for tool in agent.tools:
                print(f"  - {tool.name}")

            print(f"Máximo de iterações: {settings.agent_max_iterations}")

            print(f"Máximo de Tool Calls: {settings.agent_max_tool_calls}")
            print("RAG: indisponível nesta etapa")
            print("Memory: temporária")

            continue

        if question.lower() == "/tools":
            print("\nFerramentas cadastradas:")

            metadata_list = agent.tool_registry.list_metadata(enabled_only=False)

            for metadata in metadata_list:
                print("\n" + "-" * 50)

                print(f"Nome: {metadata.name}")
                print(f"Descrição: {metadata.description}")
                print(f"Categoria: {metadata.category.value}")
                print(f"Fonte: {metadata.source}")
                print(f"Versão: {metadata.version}")
                print(f"Habilitada: {metadata.enabled}")
                print(f"Somente leitura: {metadata.read_only}")
                print(f"Risco: {metadata.risk_level.value}")

            print("\n" + "-" * 50)

            print(
                "Total cadastrado:",
                agent.tool_registry.count(enabled_only=False),
            )

            print(
                "Total permitido ao modelo:",
                len(agent.tool_registry.get_model_tools()),
            )

            continue

        print("\nCTI AI Agent está processando...\n")

        try:
            response = agent.ask(
                message=question,
                session_id=session_id,
                history=history,
            )

        except ValidationError:
            print("Mensagem inválida ou muito longa.")
            continue

        except KeyboardInterrupt:
            print("\nExecução interrompida.")
            continue

        if response.status == "failed":
            print(f"Erro: {response.error}")

            continue

        print("CTI AI Agent >")
        print(response.answer)

        print("\n" + "-" * 65)

        print(f"Tempo: {response.metrics.elapsed_time:.2f}s")

        print(f"Iterações: {response.metrics.iteration_count}")

        print(f"Tokens: {response.metrics.total_tokens}")

        print(f"Request ID: {response.request_id}")

        print("-" * 65)

        history.extend(
            [
                HumanMessage(content=question),
                AIMessage(content=response.answer),
            ]
        )

        history = history[-MAX_HISTORY_MESSAGES:]


if __name__ == "__main__":
    run_cli()
