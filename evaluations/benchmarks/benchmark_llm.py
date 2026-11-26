
import os
import time

from dotenv import load_dotenv
from ollama import Client

load_dotenv()

client = Client(
    host=os.getenv("OLLAMA_BASE_URL"),
    timeout=180
)

MODELS = [
    "qwen3.5:9b",
    "qwen3.5:4b"
]

PROMPT = """
Explique a diferença entre CVE, CVSS e CISA KEV.
Apresente um exemplo conceitual de priorização
de vulnerabilidades em um ambiente corporativo.
Não invente identificadores CVE.
Responda em português brasileiro.
"""


def benchmark(model):
    print("\n" + "=" * 60)
    print(f"BENCHMARK: {model}")
    print("=" * 60)

    # Aquecimento do modelo
    client.chat(
        model=model,
        messages=[
            {"role": "user", "content": "Responda apenas OK."}
        ],
        think=False,
        options={
            "num_ctx": 4096,
            "num_predict": 16
        }
    )

    start = time.perf_counter()

    response = client.chat(
        model=model,
        messages=[
            {"role": "user", "content": PROMPT}
        ],
        think=False,
        options={
            "temperature": 0,
            "num_ctx": 4096,
            "num_predict": 512,
            "seed": 42
        }
    )

    elapsed = time.perf_counter() - start

    tokens = response.eval_count or 0
    duration = (response.eval_duration or 0) / 1e9

    tokens_per_second = (
        tokens / duration if duration > 0 else 0
    )

    print(f"Tempo total: {elapsed:.2f}s")
    print(f"Tokens gerados: {tokens}")
    print(f"Tokens por segundo: {tokens_per_second:.2f}")

    print("\nResposta:")
    print(response.message.content)

    # Descarrega o modelo da memória
    client.generate(
        model=model,
        prompt="",
        keep_alive=0
    )


if __name__ == "__main__":
    for model in MODELS:
        benchmark(model)
