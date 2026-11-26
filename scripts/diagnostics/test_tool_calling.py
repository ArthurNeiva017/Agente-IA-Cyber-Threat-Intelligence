
import os
import json

from dotenv import load_dotenv
from ollama import Client

load_dotenv()

client = Client(
    host=os.getenv("OLLAMA_BASE_URL"),
    timeout=180
)

MODEL = os.getenv("OLLAMA_MODEL")


def search_cve(cve_id: str) -> str:
    """
    Consulta informações sobre uma vulnerabilidade.

    Args:
        cve_id: Identificador da vulnerabilidade CVE.
    """
    return json.dumps({
        "cve": cve_id,
        "status": "simulation",
        "message": "Ferramenta de teste, sem consulta real."
    })


messages = [
    {
        "role": "system",
        "content": (
            "Você é um analista de CTI. "
            "Utilize a ferramenta search_cve quando "
            "o usuário solicitar informações sobre uma CVE."
        )
    },
    {
        "role": "user",
        "content": "Consulte a CVE-2024-3400."
    }
]

response = client.chat(
    model=MODEL,
    messages=messages,
    tools=[search_cve],
    think=False,
    options={
        "temperature": 0,
        "num_ctx": 4096
    }
)

calls = response.message.tool_calls or []

if not calls:
    raise RuntimeError(
        "O modelo não solicitou nenhuma ferramenta."
    )

for call in calls:
    name = call.function.name
    args = call.function.arguments

    print("Ferramenta:", name)
    print("Argumentos:", args)

    if name == "search_cve":
        result = search_cve(**args)
        print("Resultado:", result)
