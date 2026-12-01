import pytest

from app.integrations.exceptions import (
    EndpointSecurityError,
)
from app.integrations.http.security import (
    EndpointValidator,
)


@pytest.fixture
def validator():

    return EndpointValidator(allowed_hosts={"api.example.com"})


def test_valid_https_endpoint(validator):

    url = "https://api.example.com/data"

    assert validator.validate(url) == url


@pytest.mark.parametrize(
    "url",
    [
        "http://api.example.com/data",
        "https://localhost/",
        "https://127.0.0.1/",
        "https://169.254.169.254/",
        "https://192.168.1.1/",
        "https://[::1]/",
        "https://api.example.com.evil.com/",
        "https://unauthorized.example.com/",
        "https://api.example.com:8080/",
        "https://user:password@api.example.com/",
        "https://api.example.com/#fragment",
        "https://api.example.com\\evil.com/",
    ],
)
def test_blocked_endpoints(
    validator,
    url,
):

    with pytest.raises(EndpointSecurityError):
        validator.validate(url)


def test_empty_allowlist():

    with pytest.raises(ValueError):
        EndpointValidator(allowed_hosts=set())
