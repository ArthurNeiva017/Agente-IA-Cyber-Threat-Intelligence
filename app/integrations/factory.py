from app.integrations.http.authentication import (
    AuthConfig,
)
from app.integrations.http.client import HTTPClient


def create_http_client(
    source: str,
    allowed_hosts: set[str],
    auth: AuthConfig | None = None,
    requests_per_minute: int | None = None,
) -> HTTPClient:

    return HTTPClient(
        source=source,
        allowed_hosts=allowed_hosts,
        auth=auth,
        requests_per_minute=requests_per_minute,
    )
