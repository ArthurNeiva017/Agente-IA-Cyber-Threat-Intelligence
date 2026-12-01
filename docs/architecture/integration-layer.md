
# CTI AI Agent — Integration Layer

## Version

1.0.0

## Objective

Provide a centralized and controlled HTTP
infrastructure for external CTI sources.

## Components

- HTTPClient
- BaseIntegration
- IntegrationResponse
- SourceMetadata
- EndpointValidator
- AuthenticationManager
- RateLimiter
- RetryPolicy
- HTTPCache
- IntegrationFactory

## Security Controls

- HTTPS-only requests.
- TLS certificate verification.
- Explicit domain allowlist.
- Direct IP address rejection.
- Automatic redirect rejection.
- Environment proxy usage disabled.
- Authentication secrets managed by backend.
- Response content type validation.
- Response size limits.
- Cooperative request budget.
- Read-only GET operations.
- No unrestricted HTTP tool for the LLM.

## Reliability Controls

- Configurable connection and read timeouts.
- Connection pooling.
- Controlled retries.
- Exponential backoff.
- Retry-After handling.
- Sliding-window rate limiting.
- TTL and LRU cache.
- Cache memory limits.
- Structured error responses.

## Default Configuration

- Connect timeout: 5 seconds.
- Read timeout: 15 seconds.
- Maximum retries: 2.
- Request budget: 60 seconds.
- Default rate limit: 30 requests/minute.
- Cache TTL: 300 seconds.
- Maximum response: 5 MiB.

## Data Provenance

Every successful response contains:

- Source.
- Endpoint.
- Retrieval timestamp.
- HTTP status.
- Attempt count.
- Cache status.
- Execution time.

## Current Limitations

- Synchronous HTTP infrastructure.
- In-memory cache and rate limiting.
- No distributed rate limiter.
- No authenticated response caching.
- No external CTI integration implemented.
- No hard cancellation of blocking operations.
- No complete DNS rebinding protection.
- No production network egress policy.
- Source-specific schema validation pending.
- Commercial data licensing pending.

## Next Integrations

- Ransomware.live.
- RansomFeed.
