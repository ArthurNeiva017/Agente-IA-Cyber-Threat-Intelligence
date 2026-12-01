from app.core.exceptions import IntegrationError


class HTTPClientError(IntegrationError):
    pass


class EndpointSecurityError(HTTPClientError):
    pass


class AuthenticationError(HTTPClientError):
    pass


class RateLimitError(HTTPClientError):
    pass


class ResponseValidationError(HTTPClientError):
    pass


class ResponseTooLargeError(HTTPClientError):
    pass


class RequestBudgetError(HTTPClientError):
    pass
