import pytest

from app.integrations.exceptions import RateLimitError
from app.integrations.http.rate_limiter import RateLimiter


def test_request_allowed():

    limiter = RateLimiter(max_requests=2)

    limiter.acquire()

    limiter.acquire()


def test_request_limit():

    limiter = RateLimiter(max_requests=1)

    limiter.acquire()

    with pytest.raises(RateLimitError):
        limiter.acquire()


def test_window_expiration(monkeypatch):

    clock = [100.0]

    monkeypatch.setattr(
        "app.integrations.http.rate_limiter.time.monotonic",
        lambda: clock[0],
    )

    limiter = RateLimiter(
        max_requests=1,
        window_seconds=1,
    )

    limiter.acquire()

    clock[0] = 102.0

    limiter.acquire()


def test_invalid_configuration():

    with pytest.raises(ValueError):
        RateLimiter(max_requests=0)
