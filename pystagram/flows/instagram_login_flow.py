from collections.abc import Sequence
from typing import TYPE_CHECKING
from urllib.parse import urlencode

from pystagram.components.scopes import Scopes
from pystagram.flows.accounts import find_instagram_account
from pystagram.flows.api_host import ApiHost
from pystagram.flows.exchange import get_long_lived_token
from pystagram.flows.token import Token
from pystagram.helpers.formatters import encode_params, format_values

if TYPE_CHECKING:
    from pystagram.helpers.protocols import PystagramApiClientProtocol


class InstagramLoginFlow:
    """ Log in with Instagram, without a Facebook Page. Some endpoints are not available with this login.

    :param app_id: The Instagram app ID, which is different from the Meta app ID.
    :type app_id: int | str
    :param app_secret: The Instagram app secret.
    :type app_secret: str
    """

    AUTHORIZE_URL: str = "https://www.instagram.com/oauth/authorize"
    """ The page on which the user grants permissions."""
    CODE_URL: str = "https://api.instagram.com"
    """ The host exchanging authorization codes."""
    TOKEN_URL: str = "https://graph.instagram.com"
    """ The host managing long-lived tokens, whose endpoints are not versioned."""
    DEFAULT_SCOPES: Sequence[str | Scopes] = (Scopes.INSTAGRAM_BUSINESS_BASIC,)
    """ The permissions required to read the account."""

    host = ApiHost.INSTAGRAM
    access_token = None

    def __init__(self, app_id: int | str, app_secret: str) -> None:
        """ Initialize the flow."""
        self.app_id = app_id
        self.app_secret = app_secret

    def authorization_url(self, redirect_uri: str, scopes: Sequence[str | Scopes] = DEFAULT_SCOPES, state: str | None = None, enable_fb_login: bool | None = None, force_reauth: bool | None = None) -> str:
        """ Build the URL to which the user must be redirected to log in. No request is sent.
        :param redirect_uri: The URI receiving the authorization code, which must be declared in the app.
        :type redirect_uri: str
        :param scopes: The permissions to request, starting with `instagram_business_`, defaults to `instagram_business_basic`
        :type scopes: Sequence[str | Scopes], optional
        :param state: A random value sent back to the redirect URI, to check against CSRF, defaults to None
        :type state: str, optional
        :param enable_fb_login: Whether the user can log in with Facebook, defaults to None
        :type enable_fb_login: bool, optional
        :param force_reauth: Whether the user must log in again, defaults to None
        :type force_reauth: bool, optional
        :return: The URL of the authorization page.
        :rtype: str
        """
        params = {
            "client_id": self.app_id,
            "redirect_uri": redirect_uri,
            "response_type": "code",
            "scope": format_values(scopes),
            "state": state,
            "enable_fb_login": enable_fb_login,
            "force_reauth": force_reauth,
        }
        return f"{self.AUTHORIZE_URL}?{urlencode(encode_params(params))}"

    def exchange_code(self, client: PystagramApiClientProtocol, code: str, redirect_uri: str) -> Token:
        """ Exchange an authorization code for an access token valid for 60 days.
        See :meth:`pystagram.client.PystagramClient.authenticate`.
        """
        short_lived = client.api_request(
            method="POST",
            endpoint="/oauth/access_token",
            params={
                "client_id": self.app_id,
                "client_secret": self.app_secret,
                "grant_type": "authorization_code",
                "redirect_uri": redirect_uri,
                # Instagram appends `#_` to the redirect URI, which is not part of the code.
                "code": code.removesuffix("#_"),
            },
            base_url=self.CODE_URL,
        ).data
        # The token is documented as wrapped in a `data` list, but is returned unwrapped.
        if short_lived.get("data"):
            short_lived = short_lived["data"][0]
        return get_long_lived_token(
            client,
            endpoint="/access_token",
            params={
                "grant_type": "ig_exchange_token",
                "client_secret": self.app_secret,
                "access_token": short_lived["access_token"],
            },
            base_url=self.TOKEN_URL,
        )

    def refresh(self, client: PystagramApiClientProtocol, access_token: str) -> Token:
        """ Extend an access token for 60 days. It must be at least 24 hours old, and not expired.
        See :meth:`pystagram.client.PystagramClient.refresh_token`.
        """
        data = client.api_request(
            method="GET",
            endpoint="/refresh_access_token",
            params={"grant_type": "ig_refresh_token", "access_token": access_token},
            base_url=self.TOKEN_URL,
        ).data
        return Token(data["access_token"], data.get("expires_in"))

    def find_user_id(self, client: PystagramApiClientProtocol) -> str | None:
        """ Look up the Instagram account of the user."""
        return find_instagram_account(client)
