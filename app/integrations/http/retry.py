from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

RETRYABLE_STATUS_CODES = {
    408,
    429,
    500,
    502,
    503,
    504,
}


class RetryPolicy:
    def __init__(
        self,
        max_retries: int = 2,
        backoff: float = 1.0,
        max_delay: float = 15.0,
    ) -> None:

        self.max_retries = max_retries

        self.backoff = backoff

        self.max_delay = max_delay

    def should_retry(
        self,
        status_code: int,
    ) -> bool:

        return status_code in RETRYABLE_STATUS_CODES

    def get_delay(
        self,
        retry_number: int,
        retry_after: str | None = None,
    ) -> float:

        if retry_after:
            try:
                return max(0.0, float(int(retry_after)))

            except ValueError:
                try:
                    date = parsedate_to_datetime(retry_after)

                    if date.tzinfo is None:
                        date = date.replace(tzinfo=timezone.utc)

                    now = datetime.now(timezone.utc)

                    return max(0.0, (date - now).total_seconds())

                except (
                    ValueError,
                    TypeError,
                    OverflowError,
                ):
                    pass

        delay = self.backoff * (2 ** max(0, retry_number - 1))

        return min(delay, self.max_delay)
