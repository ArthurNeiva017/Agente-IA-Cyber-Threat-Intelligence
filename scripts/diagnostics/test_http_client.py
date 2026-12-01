import httpx

from app.core.logging import setup_logging
from app.integrations.http.client import HTTPClient


def main():

    setup_logging()

    request_count = 0

    def handler(
        request: httpx.Request,
    ) -> httpx.Response:

        nonlocal request_count

        request_count += 1

        return httpx.Response(
            status_code=200,
            json={
                "message": "HTTP Client is operational",
                "environment": "simulation",
                "results": [],
            },
        )

    transport = httpx.MockTransport(handler)

    with HTTPClient(
        source="diagnostic",
        allowed_hosts={"api.example.com"},
        transport=transport,
    ) as client:
        url = "https://api.example.com/status"

        print("\nFIRST REQUEST\n")

        first = client.get_json(
            url,
            use_cache=True,
        )

        print(first.model_dump_json(indent=2))

        print("\nSECOND REQUEST\n")

        second = client.get_json(
            url,
            use_cache=True,
        )

        print(second.model_dump_json(indent=2))

        print("\nSECURITY TEST\n")

        blocked = client.get_json("https://127.0.0.1/admin")

        print(blocked.model_dump_json(indent=2))

        print("\nVALIDATION\n")

        assert first.success is True

        assert first.cached is False

        assert second.success is True

        assert second.cached is True

        assert first.retrieved_at == second.retrieved_at

        assert blocked.success is False

        assert request_count == 1

        print(
            "Actual simulated HTTP requests:",
            request_count,
        )

        print("\nHTTP infrastructure validated!")


if __name__ == "__main__":
    main()
