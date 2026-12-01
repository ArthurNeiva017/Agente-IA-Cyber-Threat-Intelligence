import json
import time
from datetime import datetime, timezone
from typing import Any
from urllib.parse import urlsplit, urlunsplit

import httpx

from app.core.config import settings
from app.core.logging import get_logger
from app.integrations.exceptions import (
    HTTPClientError,
    RequestBudgetError,
    ResponseTooLargeError,
    ResponseValidationError,
)
from app.integrations.http.authentication import (
    AuthConfig,
    AuthenticationManager,
)
from app.integrations.http.cache import HTTPCache
from app.integrations.http.rate_limiter import RateLimiter
from app.integrations.http.retry import RetryPolicy
from app.integrations.http.security import EndpointValidator
from app.integrations.schemas import IntegrationResponse

logger = get_logger(__name__)


class HTTPClient:
    def __init__(
        self,
        source: str,
        allowed_hosts: set[str],
        auth: AuthConfig | None = None,
        requests_per_minute: int | None = None,
        transport: httpx.BaseTransport | None = None,
    ) -> None:

        self.source = source

        self.auth = auth

        self.validator = EndpointValidator(allowed_hosts=allowed_hosts)

        self.retry_policy = RetryPolicy(
            max_retries=settings.http_max_retries,
            backoff=settings.http_retry_backoff,
            max_delay=settings.http_max_retry_delay,
        )

        self.rate_limiter = RateLimiter(
            max_requests=(
                requests_per_minute
                if requests_per_minute is not None
                else settings.http_requests_per_minute
            )
        )

        self.cache = HTTPCache(
            ttl_seconds=settings.http_cache_ttl,
            max_entries=settings.http_cache_max_entries,
            max_bytes=settings.http_cache_max_bytes,
        )

        self.client = httpx.Client(
            timeout=httpx.Timeout(
                connect=settings.http_connect_timeout,
                read=settings.http_read_timeout,
                write=settings.http_write_timeout,
                pool=settings.http_pool_timeout,
            ),
            limits=httpx.Limits(
                max_connections=(settings.http_max_connections),
                max_keepalive_connections=min(
                    settings.http_max_keepalive_connections,
                    settings.http_max_connections,
                ),
            ),
            headers={
                "User-Agent": "ThreatIntelHub-CTIAgent/1.0",
                "Accept": "application/json",
            },
            follow_redirects=False,
            trust_env=False,
            verify=True,
            transport=transport,
        )

    @staticmethod
    def sanitize_url(
        url: str,
    ) -> str:

        parsed = urlsplit(url)

        return urlunsplit(
            (
                parsed.scheme,
                parsed.netloc,
                parsed.path,
                "",
                "",
            )
        )

    @staticmethod
    def check_budget(
        deadline: float,
    ) -> None:

        if time.monotonic() >= deadline:
            raise RequestBudgetError("Prazo da consulta atingido.")

    @staticmethod
    def reject_nonstandard_json(value: str):

        raise ValueError("Constante JSON inválida.")

    def read_json(
        self,
        response: httpx.Response,
        deadline: float,
    ) -> Any:

        content_type = response.headers.get(
            "Content-Type",
            "",
        )

        media_type = content_type.split(";")[0].strip().lower()

        if not (media_type == "application/json" or media_type.endswith("+json")):
            raise ResponseValidationError("Content-Type não suportado.")

        body = bytearray()

        for chunk in response.iter_bytes(chunk_size=65536):
            self.check_budget(deadline)

            if len(body) + len(chunk) > settings.http_max_response_bytes:
                raise ResponseTooLargeError("Resposta excede o tamanho permitido.")

            body.extend(chunk)

        try:
            return json.loads(
                body,
                parse_constant=(self.reject_nonstandard_json),
            )

        except (
            ValueError,
            UnicodeDecodeError,
            RecursionError,
        ):
            raise ResponseValidationError("Resposta JSON inválida.") from None

    def get_json(
        self,
        url: str,
        params: dict[str, Any] | None = None,
        use_cache: bool = False,
        budget_seconds: float | None = None,
    ) -> IntegrationResponse:

        started_at = time.monotonic()

        budget = (
            settings.http_request_budget
            if budget_seconds is None
            else min(
                budget_seconds,
                settings.http_request_budget,
            )
        )

        deadline = started_at + budget

        safe_endpoint = None

        attempts = 0

        last_status = None

        last_error = "Consulta não concluída."

        try:
            self.validator.validate(url)

            safe_endpoint = self.sanitize_url(url)

            self.check_budget(deadline)

            auth_headers = AuthenticationManager.build_headers(self.auth)

            cache_enabled = (
                settings.http_cache_enabled and use_cache and not auth_headers
            )

            cache_key = self.cache.build_key(
                source=self.source,
                url=url,
                params=params,
            )

            if cache_enabled:
                cached = self.cache.get(cache_key)

                if cached is not None:
                    result = IntegrationResponse.model_validate(cached)

                    return result.model_copy(
                        update={
                            "cached": True,
                            "attempts": 0,
                            "elapsed_time": (time.monotonic() - started_at),
                        }
                    )

            max_attempts = self.retry_policy.max_retries + 1

            for attempt in range(1, max_attempts + 1):
                self.check_budget(deadline)

                self.rate_limiter.acquire()

                remaining = deadline - time.monotonic()

                self.check_budget(deadline)

                timeout = httpx.Timeout(
                    connect=min(
                        settings.http_connect_timeout,
                        remaining,
                    ),
                    read=min(
                        settings.http_read_timeout,
                        remaining,
                    ),
                    write=min(
                        settings.http_write_timeout,
                        remaining,
                    ),
                    pool=min(
                        settings.http_pool_timeout,
                        remaining,
                    ),
                )

                attempts = attempt

                retry_delay = None

                last_status = None

                try:
                    with self.client.stream(
                        "GET",
                        url,
                        params=params,
                        headers=auth_headers,
                        timeout=timeout,
                    ) as response:
                        last_status = response.status_code

                        self.check_budget(deadline)

                        if response.is_success:
                            data = self.read_json(
                                response,
                                deadline,
                            )

                            self.check_budget(deadline)

                            result = IntegrationResponse(
                                source=self.source,
                                success=True,
                                data=data,
                                status_code=last_status,
                                endpoint=safe_endpoint,
                                attempts=attempts,
                                elapsed_time=(time.monotonic() - started_at),
                                retrieved_at=datetime.now(timezone.utc),
                            )

                            if cache_enabled:
                                self.cache.set(
                                    cache_key,
                                    result.model_dump(mode="json"),
                                )

                            logger.info(
                                "Integration success: %s | Status: %d | Attempts: %d",
                                self.source,
                                last_status,
                                attempts,
                            )

                            return result

                        last_error = f"HTTP {last_status}"

                        if (
                            self.retry_policy.should_retry(last_status)
                            and attempt < max_attempts
                        ):
                            retry_delay = self.retry_policy.get_delay(
                                retry_number=attempt,
                                retry_after=(response.headers.get("Retry-After")),
                            )

                        else:
                            break

                except (
                    httpx.TimeoutException,
                    httpx.NetworkError,
                    httpx.RemoteProtocolError,
                ) as exc:
                    last_error = f"Falha de rede: {type(exc).__name__}"

                    if attempt >= max_attempts:
                        break

                    retry_delay = self.retry_policy.get_delay(retry_number=attempt)

                if retry_delay is not None:
                    if (
                        retry_delay > self.retry_policy.max_delay
                        or time.monotonic() + retry_delay >= deadline
                    ):
                        last_error += (
                            " | Espera de retry excede o orçamento disponível."
                        )

                        break

                    time.sleep(retry_delay)

            raise HTTPClientError(last_error)

        except HTTPClientError as exc:
            last_error = str(exc)

        except httpx.HTTPError as exc:
            last_error = f"Falha HTTP: {type(exc).__name__}"

        logger.warning(
            "Integration failure: %s | Attempts: %d",
            self.source,
            attempts,
        )

        return IntegrationResponse(
            source=self.source,
            success=False,
            error=last_error,
            status_code=last_status,
            endpoint=safe_endpoint,
            attempts=attempts,
            elapsed_time=(time.monotonic() - started_at),
        )

    def close(self) -> None:

        self.client.close()

    def __enter__(self):

        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):

        self.close()
