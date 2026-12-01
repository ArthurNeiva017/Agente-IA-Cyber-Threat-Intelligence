import hashlib
import json
import time
from collections import OrderedDict
from dataclasses import dataclass
from threading import Lock
from typing import Any


@dataclass(slots=True)
class CacheEntry:
    payload: bytes

    expires_at: float


class HTTPCache:
    def __init__(
        self,
        ttl_seconds: int = 300,
        max_entries: int = 128,
        max_bytes: int = 33554432,
    ) -> None:

        if (
            min(
                ttl_seconds,
                max_entries,
                max_bytes,
            )
            < 1
        ):
            raise ValueError("Configuração de cache inválida.")

        self.ttl_seconds = ttl_seconds

        self.max_entries = max_entries

        self.max_bytes = max_bytes

        self._entries: OrderedDict[str, CacheEntry] = OrderedDict()

        self._size = 0

        self._lock = Lock()

    @staticmethod
    def build_key(
        source: str,
        url: str,
        params: dict[str, Any] | None,
    ) -> str:

        raw = json.dumps(
            {
                "source": source,
                "url": url,
                "params": params or {},
            },
            sort_keys=True,
            ensure_ascii=False,
            default=str,
        )

        return hashlib.sha256(raw.encode("utf-8")).hexdigest()

    def _remove(
        self,
        key: str,
    ) -> None:

        entry = self._entries.pop(
            key,
            None,
        )

        if entry is not None:
            self._size -= len(entry.payload)

    def get(
        self,
        key: str,
    ) -> Any:

        with self._lock:
            entry = self._entries.get(key)

            if entry is None:
                return None

            if time.monotonic() >= entry.expires_at:
                self._remove(key)

                return None

            self._entries.move_to_end(key)

            return json.loads(entry.payload)

    def set(
        self,
        key: str,
        value: Any,
    ) -> None:

        payload = json.dumps(
            value,
            ensure_ascii=False,
        ).encode("utf-8")

        if len(payload) > self.max_bytes:
            return

        with self._lock:
            self._remove(key)

            while self._entries and (
                len(self._entries) >= self.max_entries
                or self._size + len(payload) > self.max_bytes
            ):
                oldest_key = next(iter(self._entries))

                self._remove(oldest_key)

            self._entries[key] = CacheEntry(
                payload=payload,
                expires_at=(time.monotonic() + self.ttl_seconds),
            )

            self._size += len(payload)

    def clear(self) -> None:

        with self._lock:
            self._entries.clear()

            self._size = 0
