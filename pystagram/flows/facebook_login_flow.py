from collections.abc import Sequence
from typing import TYPE_CHECKING
from urllib.parse import urlencode

from pystagram.components.scopes import Scopes
from pystagram.flows.accounts import find_page_account
from pystagram.flows.api_host import ApiHost
from pystagram.flows.exchange import get_long_lived_token
from pystagram.flows.token import Token
from pystagram.helpers.formatters import encode_params, format_values

if TYPE_CHECKING:
    from pystagram.helpers.protocols import PystagramApiClientProtocol


class FacebookLoginFlow:
    """ Log in with Facebook, to access the Instagram accounts linked to the Facebook Pages of the user.

    :param app_id: The app ID of the Meta app.
    :type app_id: int | str
    :param app_secret: The app secret of the Meta app.
    :type app_secret: str
    """

    AUTHORIZE_URL: str = "https://www.facebook.com/dialog/oauth"
    """ The page on which the user grants permissions."""
    DEFAULT_SCOPES: Sequence[str | Scopes] = (
        Scopes.INSTAGRAM_BASIC, Scopes.PAGES_SHOW_LIST, Scopes.PAGES_READ_ENGAGEMENT,
    )
    """ The permissions required to read the account."""

    host = ApiHost.FACEBOOK
    access_token = None

    def __init__(self, app_id: int | str, app_secret: str) -> None:
        """ Initialize the flow."""
        self.app_id = app_id
        self.app_secret = app_secret

    def authorization_url(self, redirect_uri: str, scopes: Sequence[str | Scopes] = DEFAULT_SCOPES, state: str | None = None) -> str:
        """ Build the URL to which the user must be redirected to log in. No request is sent.
        :param redirect_uri: The URI receiving the authorization code, which must be declared in the app.
        :type redirect_uri: str
        :param scopes: The permissions to request, defaults to those required to read the account
        :type scopes: Sequence[str | Scopes], optional
        :param state: A random value sent back to the redirect URI, to check against CSRF, defaults to None
        :type state: str, optional
        :return: The URL of the authorization page.
        :rtype: str
        """
        params = {
            "client_id": self.app_id,
            "redirect_uri": redirect_uri,
            "response_type": "code",
            "scope": format_values(scopes),
            "state": state,
        }
        return f"{self.AUTHORIZE_URL}?{urlencode(encode_params(params))}"

    def exchange_code(self, client: PystagramApiClientProtocol, code: str, redirect_uri: str) -> Token:
        """ Exchange an authorization code for a long-lived access token.
        See :meth:`pystagram.client.PystagramClient.authenticate`.
        """
        credentials = {"client_id": self.app_id, "client_secret": self.app_secret}
        short_lived = client.api_request(
            method="GET",
            endpoint="/oauth/access_token",
            params={**credentials, "redirect_uri": redirect_uri, "code": code},
        ).data
        return get_long_lived_token(
            client,
            endpoint="/oauth/access_token",
            params={
                **credentials,
                "grant_type": "fb_exchange_token",
                "fb_exchange_token": short_lived["access_token"],
            },
        )

    def find_user_id(self, client: PystagramApiClientProtocol) -> str | None:
        """ Look up the first Instagram account linked to a Facebook Page of the user."""
        return find_page_account(client)
