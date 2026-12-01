import httpx
import pytest
from pydantic import SecretStr

from app.integrations.http.authentication import (
    AuthConfig,
    AuthType,
)
from app.integrations.http.client import HTTPClient
from app.integrations.http.retry import RetryPolicy

URL = "https://api.example.com/data"


@pytest.fixture(autouse=True)
def disable_retry_sleep(monkeypatch):

    monkeypatch.setattr(
        "app.integrations.http.client.time.sleep",
        lambda seconds: None,
    )

    monkeypatch.setattr(
        "app.integrations.http.client.settings.http_cache_enabled",
        True,
    )

    monkeypatch.setattr(
        "app.integrations.http.client.settings.http_max_retries",
        2,
    )


def create_client(
    handler,
    **kwargs,
):

    return HTTPClient(
        source="test_source",
        allowed_hosts={"api.example.com"},
        transport=httpx.MockTransport(handler),
        **kwargs,
    )


def test_successful_response():

    def handler(request):

        return httpx.Response(
            200,
            json={"value": 123},
        )

    with create_client(handler) as client:
        result = client.get_json(URL)

    assert result.success is True

    assert result.status_code == 200

    assert result.data["value"] == 123


def test_response_source():

    def handler(request):

        return httpx.Response(
            200,
            json={},
        )

    with create_client(handler) as client:
        result = client.get_json(URL)

    assert result.source == "test_source"


def test_cache_hit():

    calls = []

    def handler(request):

        calls.append(request)

        return httpx.Response(
            200,
            json={"value": 123},
        )

    with create_client(handler) as client:
        first = client.get_json(
            URL,
            use_cache=True,
        )

        second = client.get_json(
            URL,
            use_cache=True,
        )

    assert first.cached is False

    assert second.cached is True

    assert second.attempts == 0

    assert first.retrieved_at == second.retrieved_at

    assert len(calls) == 1


def test_retry_on_server_error():

    calls = []

    def handler(request):

        calls.append(request)

        if len(calls) == 1:
            return httpx.Response(503)

        return httpx.Response(
            200,
            json={"ok": True},
        )

    with create_client(handler) as client:
        result = client.get_json(URL)

    assert result.success is True

    assert result.attempts == 2


def test_no_retry_on_unauthorized():

    def handler(request):

        return httpx.Response(401)

    with create_client(handler) as client:
        result = client.get_json(URL)

    assert result.success is False

    assert result.attempts == 1

    assert result.status_code == 401


def test_no_retry_on_not_found():

    def handler(request):

        return httpx.Response(404)

    with create_client(handler) as client:
        result = client.get_json(URL)

    assert result.success is False

    assert result.attempts == 1


def test_timeout():

    def handler(request):

        raise httpx.ReadTimeout(
            "Simulated timeout",
            request=request,
        )

    with create_client(handler) as client:
        result = client.get_json(URL)

    assert result.success is False

    assert result.attempts == 3


def test_invalid_json():

    def handler(request):

        return httpx.Response(
            200,
            content=b"invalid json",
            headers={"Content-Type": "application/json"},
        )

    with create_client(handler) as client:
        result = client.get_json(URL)

    assert result.success is False

    assert "JSON" in result.error


def test_invalid_content_type():

    def handler(request):

        return httpx.Response(
            200,
            text="<html>Error</html>",
            headers={"Content-Type": "text/html"},
        )

    with create_client(handler) as client:
        result = client.get_json(URL)

    assert result.success is False


def test_blocked_endpoint():

    def handler(request):

        pytest.fail("Endpoint proibido foi acessado.")

    with create_client(handler) as client:
        result = client.get_json("https://127.0.0.1/")

    assert result.success is False

    assert result.attempts == 0


def test_redirect_not_followed():

    calls = []

    def handler(request):

        calls.append(request)

        return httpx.Response(
            302,
            headers={"Location": "https://127.0.0.1/"},
        )

    with create_client(handler) as client:
        result = client.get_json(URL)

    assert result.success is False

    assert result.status_code == 302

    assert len(calls) == 1


def test_retry_after():

    policy = RetryPolicy()

    assert (
        policy.get_delay(
            retry_number=1,
            retry_after="10",
        )
        == 10
    )


def test_response_size_limit(monkeypatch):

    monkeypatch.setattr(
        "app.integrations.http.client.settings.http_max_response_bytes",
        20,
    )

    def handler(request):

        return httpx.Response(
            200,
            json={"data": "A" * 100},
        )

    with create_client(handler) as client:
        result = client.get_json(URL)

    assert result.success is False

    assert "tamanho" in result.error


def test_authenticated_request_not_cached():

    calls = []

    def handler(request):

        assert request.headers["X-API-Key"] == "test-key"

        calls.append(request)

        return httpx.Response(
            200,
            json={"ok": True},
        )

    auth = AuthConfig(
        auth_type=AuthType.API_KEY_HEADER,
        secret=SecretStr("test-key"),
    )

    with create_client(
        handler,
        auth=auth,
    ) as client:
        first = client.get_json(
            URL,
            use_cache=True,
        )

        second = client.get_json(
            URL,
            use_cache=True,
        )

    assert first.success is True

    assert second.cached is False

    assert len(calls) == 2


def test_retry_after_exceeds_budget():

    def handler(request):

        return httpx.Response(
            429,
            headers={"Retry-After": "300"},
        )

    with create_client(handler) as client:
        result = client.get_json(URL)

    assert result.success is False

    assert result.attempts == 1

    assert result.status_code == 429


def test_expired_request_budget():

    def handler(request):

        pytest.fail("Orçamento expirado.")

    with create_client(handler) as client:
        result = client.get_json(
            URL,
            budget_seconds=0,
        )

    assert result.success is False

    assert result.attempts == 0


def test_missing_authentication():

    def handler(request):

        pytest.fail("Credencial ausente.")

    auth = AuthConfig(auth_type=AuthType.BEARER)

    with create_client(
        handler,
        auth=auth,
    ) as client:
        result = client.get_json(URL)

    assert result.success is False

    assert result.attempts == 0
