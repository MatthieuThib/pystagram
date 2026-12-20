from typing import Any, Protocol

from pystagram.helpers.api_client.api_response import PystagramApiResponse


class PystagramApiClientProtocol(Protocol):
    """Structural type for API clients used by endpoint nodes."""

    _access_token: str | None

    def api_request(
        self, method: str, endpoint: str, params: dict[str, Any]
    ) -> PystagramApiResponse: ...


class PystagramGraphApiProtocol(PystagramApiClientProtocol, Protocol):
    """Structural type for the Instagram Graph API client."""

    app_id: int
    app_secret: str
    MAX_PAGES: int | None

    @property
    def user_id(self) -> str: ...


class PystagramBasicDisplayApiProtocol(PystagramApiClientProtocol, Protocol):
    """Structural type for the Instagram Basic Display API client."""

    app_id: int
    app_secret: str
    MAX_PAGES: int | None


class GraphApiNodeProtocol(Protocol):
    """Structural type for nodes exposing a Graph API client."""

    graph_api: PystagramGraphApiProtocol


class BasicDisplayApiNodeProtocol(Protocol):
    """Structural type for nodes exposing a Basic Display API client."""

    basic_display_api: PystagramBasicDisplayApiProtocol
