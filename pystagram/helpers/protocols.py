from collections.abc import Mapping
from typing import IO, Any, Protocol

from pystagram.helpers.api_client.api_response import PystagramApiResponse


class PystagramApiClientProtocol(Protocol):
    """Structural type for API clients used by endpoint nodes."""

    _access_token: str | None

    def api_request(
        self,
        method: str,
        endpoint: str,
        params: Mapping[str, Any],
        *,
        base_url: str | None = None,
        headers: Mapping[str, str] | None = None,
        body: bytes | IO[bytes] | None = None,
        timeout: float | None = None,
    ) -> PystagramApiResponse: ...


class PystagramGraphApiProtocol(PystagramApiClientProtocol, Protocol):
    """Structural type for the clients of the Instagram Graph API, whatever the login."""

    INSTAGRAM_LOGIN: bool
    app_id: int
    app_secret: str
    api_version: str
    MAX_PAGES: int | None

    @property
    def user_id(self) -> str: ...


class GraphApiNodeProtocol(Protocol):
    """Structural type for nodes exposing a Graph API client."""

    graph_api: PystagramGraphApiProtocol
