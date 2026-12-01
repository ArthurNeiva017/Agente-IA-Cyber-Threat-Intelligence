from abc import ABC, abstractmethod

from app.integrations.http.client import HTTPClient
from app.integrations.schemas import (
    IntegrationResponse,
    SourceMetadata,
)


class BaseIntegration(ABC):
    def __init__(
        self,
        client: HTTPClient,
    ) -> None:

        self.client = client

    @abstractmethod
    def get_metadata(self) -> SourceMetadata:

        raise NotImplementedError

    @abstractmethod
    def health_check(
        self,
    ) -> IntegrationResponse:

        raise NotImplementedError

    def close(self) -> None:

        self.client.close()
