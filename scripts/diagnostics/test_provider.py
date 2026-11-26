
from app.core.logging import setup_logging
from app.llm.factory import get_llm_provider


def main():

    setup_logging()

    provider = get_llm_provider()

    if not provider.health_check():
        raise RuntimeError(
            "Ollama indisponível."
        )

    llm = provider.get_chat_model()

    response = llm.invoke(
        [
            (
                "system",
                "Você é um analista de CTI. "
                "Responda em português brasileiro."
            ),
            (
                "human",
                "Explique a importância da correlação "
                "de inteligência em Cyber Threat Intelligence."
            ),
        ]
    )

    print("\nResposta do modelo:\n")
    print(response.content)


if __name__ == "__main__":
    main()
