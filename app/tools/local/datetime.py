import json
from datetime import datetime, timezone

from langchain_core.tools import tool


@tool
def get_current_datetime() -> str:
    """Retorna a data e o horário atuais em UTC."""

    now = datetime.now(timezone.utc)

    result = {
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S"),
        "timezone": "UTC",
        "iso_datetime": now.isoformat(),
        "source": "system_clock",
    }

    return json.dumps(
        result,
        ensure_ascii=False,
    )
