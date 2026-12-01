import os
from enum import StrEnum

from pydantic import BaseModel, SecretStr

from app.integrations.exceptions import (
    AuthenticationError,
)


class AuthType(StrEnum):
    NONE = "none"

    API_KEY_HEADER = "api_key_header"

    BEARER = "bearer"


class AuthConfig(BaseModel):
    auth_type: AuthType = AuthType.NONE

    secret: SecretStr | None = None

    header_name: str = "X-API-Key"


class AuthenticationManager:
    @staticmethod
    def from_environment(
        variable_name: str,
        auth_type: AuthType,
        header_name: str = "X-API-Key",
    ) -> AuthConfig:

        value = os.getenv(variable_name)

        return AuthConfig(
            auth_type=auth_type,
            secret=(SecretStr(value) if value else None),
            header_name=header_name,
        )

    @staticmethod
    def build_headers(
        config: AuthConfig | None,
    ) -> dict[str, str]:

        if config is None or config.auth_type == AuthType.NONE:
            return {}

        if config.secret is None:
            raise AuthenticationError("Credencial não configurada.")

        secret = config.secret.get_secret_value()

        if not secret.strip():
            raise AuthenticationError("Credencial vazia.")

        if config.auth_type == AuthType.BEARER:
            return {"Authorization": f"Bearer {secret}"}

        if config.auth_type == AuthType.API_KEY_HEADER:
            if config.header_name.lower() in {
                "host",
                "content-length",
                "transfer-encoding",
                "connection",
                "cookie",
            }:
                raise AuthenticationError("Header de autenticação proibido.")

            return {config.header_name: secret}

        raise AuthenticationError("Tipo de autenticação não suportado.")
