
import os
import math

from dotenv import load_dotenv
from ollama import Client

load_dotenv()

client = Client(
    host=os.getenv("OLLAMA_BASE_URL"),
    timeout=180
)

MODEL = os.getenv(
    "OLLAMA_EMBEDDING_MODEL",
    "bge-m3"
)

texts = [
    "Ransomware é um tipo de malware que criptografa arquivos.",
    "Ataques de ransomware podem causar indisponibilidade de dados.",
    "Uma receita de bolo de chocolate."
]


def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))

    return dot / (norm_a * norm_b)


response = client.embed(
    model=MODEL,
    input=texts
)

vectors = response.embeddings

print("Modelo:", MODEL)
print("Total de vetores:", len(vectors))
print("Dimensões:", len(vectors[0]))

print(
    "Similaridade entre textos de ransomware:",
    cosine_similarity(vectors[0], vectors[1])
)

print(
    "Similaridade entre ransomware e receita:",
    cosine_similarity(vectors[0], vectors[2])
)
