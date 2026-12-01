import time
from collections import deque
from threading import Lock

from app.integrations.exceptions import (
    RateLimitError,
)


class RateLimiter:
    def __init__(
        self,
        max_requests: int = 30,
        window_seconds: float = 60.0,
    ) -> None:

        if max_requests < 1:
            raise ValueError("max_requests deve ser positivo.")

        if window_seconds <= 0:
            raise ValueError("window_seconds deve ser positivo.")

        self.max_requests = max_requests

        self.window_seconds = window_seconds

        self._requests: deque[float] = deque()

        self._lock = Lock()

    def acquire(
        self,
        max_wait: float = 0.0,
    ) -> None:

        deadline = time.monotonic() + max_wait

        while True:
            with self._lock:
                now = time.monotonic()

                while self._requests and (
                    now - self._requests[0] >= self.window_seconds
                ):
                    self._requests.popleft()

                if len(self._requests) < self.max_requests:
                    self._requests.append(now)

                    return

                wait_time = self.window_seconds - (now - self._requests[0])

            if max_wait <= 0 or time.monotonic() + wait_time > deadline:
                raise RateLimitError("Limite local de requisições atingido.")

            time.sleep(max(0.001, wait_time))
