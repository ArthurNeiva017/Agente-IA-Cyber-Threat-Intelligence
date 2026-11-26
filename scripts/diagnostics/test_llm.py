
import os

from dotenv import load_dotenv
from ollama import Client

load_dotenv()

BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)

MODEL = os.getenv(
    "OLLAMA_MODEL",
    "qwen3.5:9b"
)

client = Client(
    host=BASE_URL,
    timeout=float(os.getenv("LLM_TIMEOUT", "180"))
)


def main():
    print("=" * 50)
    print("CTI AI AGENT - LLM TEST")
    print(f"Modelo: {MODEL}")
    print("=" * 50)

    response = client.chat(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "Você é um analista especializado em "
                    "Cyber Threat Intelligence. "
                    "Responda em português brasileiro. "
                    "Não invente informações."
                )
            },
            {
                "role": "user",
                "content": (
                    "Explique o que é Cyber Threat Intelligence "
                    "e quais são seus quatro níveis."
                )
            }
        ],
        think=False,
        options={
            "temperature": 0.2,
            "num_ctx": 4096,
            "num_predict": 1024
        }
    )

    print("\nResposta:\n")
    print(response.message.content)


if __name__ == "__main__":
    main()
