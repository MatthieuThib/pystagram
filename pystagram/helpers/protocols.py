from collections.abc import Mapping
from typing import IO, TYPE_CHECKING, Any, Protocol

from pystagram.helpers.api_client.api_response import PystagramApiResponse

if TYPE_CHECKING:
    from pystagram.flows import Flow
    from pystagram.graph_api.endpoints import Me


class PystagramApiClientProtocol(Protocol):
    """Structural type for the client used by endpoint nodes and flows."""

    _access_token: str | None
    api_version: str
    MAX_PAGES: int | None

    @property
    def flow(self) -> Flow: ...

    @property
    def user_id(self) -> str: ...

    @property
    def me(self) -> Me: ...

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


class GraphApiNodeProtocol(Protocol):
    """Structural type for nodes exposing a client."""

    graph_api: PystagramApiClientProtocol


class OauthClientProtocol(PystagramApiClientProtocol, Protocol):
    """Structural type for the client used by the deprecated `oauth` node."""

    app_id: int
    app_secret: str


class OauthNodeProtocol(Protocol):
    """Structural type for the deprecated `oauth` node."""

    graph_api: OauthClientProtocol
