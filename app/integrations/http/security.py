import ipaddress
import re
from urllib.parse import urlsplit

from app.integrations.exceptions import (
    EndpointSecurityError,
)


class EndpointValidator:
    def __init__(
        self,
        allowed_hosts: set[str],
    ) -> None:

        self.allowed_hosts = {host.lower().rstrip(".") for host in allowed_hosts}

        if not self.allowed_hosts:
            raise ValueError("Nenhum domínio autorizado.")

    def validate(self, url: str) -> str:

        if "\\" in url or any(
            character.isspace() or ord(character) < 32 for character in url
        ):
            raise EndpointSecurityError("URL inválida.")

        try:
            parsed = urlsplit(url)

            host = (parsed.hostname or "").lower()

            port = parsed.port

        except ValueError:
            raise EndpointSecurityError("URL inválida.") from None

        if parsed.scheme != "https":
            raise EndpointSecurityError("Somente HTTPS é permitido.")

        if parsed.username or parsed.password:
            raise EndpointSecurityError("Credenciais na URL não são permitidas.")

        if parsed.fragment:
            raise EndpointSecurityError("Fragmentos não são permitidos.")

        if not host or host.endswith("."):
            raise EndpointSecurityError("Host inválido.")

        if port not in (None, 443):
            raise EndpointSecurityError("Porta não autorizada.")

        try:
            ipaddress.ip_address(host)

        except ValueError:
            pass

        else:
            raise EndpointSecurityError("Endereços IP diretos são proibidos.")

        if not re.fullmatch(
            r"[a-z0-9.-]+",
            host,
        ):
            raise EndpointSecurityError("Formato de domínio inválido.")

        if (
            host == "localhost"
            or host.endswith((".localhost", ".local", ".internal"))
            or "." not in host
        ):
            raise EndpointSecurityError("Endereço interno proibido.")

        if host not in self.allowed_hosts:
            raise EndpointSecurityError("Domínio não autorizado.")

        return url
