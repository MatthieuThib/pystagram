from typing import TYPE_CHECKING, Protocol, runtime_checkable

from pystagram.flows.api_host import ApiHost
from pystagram.flows.token import Token

if TYPE_CHECKING:
    from pystagram.helpers.protocols import PystagramApiClientProtocol


class Flow(Protocol):
    """ The way a client gets access to an Instagram account.
    Any class with these members can be given to :class:`pystagram.client.PystagramClient`.
    """

    @property
    def host(self) -> ApiHost:
        """ The host to which the client sends its requests."""
        ...

    @property
    def access_token(self) -> str | None:
        """ The access token provided by the flow, None when the user must log in to get one."""
        ...

    def find_user_id(self, client: PystagramApiClientProtocol) -> str | None:
        """ Look up the ID of the Instagram account, None if the access token gives access to no account."""
        ...


@runtime_checkable
class OAuthFlow(Flow, Protocol):
    """ A flow in which the user logs in. It never holds an access token, so it can be shared by every user of an app."""

    def authorization_url(self, redirect_uri: str) -> str:
        """ Build the URL to which the user must be redirected to log in."""
        ...

    def exchange_code(self, client: PystagramApiClientProtocol, code: str, redirect_uri: str) -> Token:
        """ Exchange the code received on the redirect URI for the longest-lived access token available."""
        ...


@runtime_checkable
class RefreshableFlow(Flow, Protocol):
    """ A flow whose access tokens can be extended without the user."""

    def refresh(self, client: PystagramApiClientProtocol, access_token: str) -> Token:
        """ Extend an access token."""
        ...
