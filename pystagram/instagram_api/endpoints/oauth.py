from collections.abc import Sequence
from urllib.parse import urlencode

from pystagram.components.scopes import Scopes
from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.formatters import encode_params, format_values
from pystagram.helpers.protocols import PystagramGraphApiProtocol


class Oauth:
    """ The login flow of the Instagram API with Instagram Login.

    1. Redirect the user to :meth:`authorization_url`.
    2. Exchange the code received on the redirect URI with :meth:`create_token`, for a token valid for 1 hour.
    3. Exchange this token with :meth:`create_long_lived_token`, for a token valid for 60 days.
    4. Extend it for another 60 days with :meth:`refresh_token`, before it expires.

    :param graph_api: An instance of the :class:`PystagramInstagramApi` class.
    :type graph_api: :class:`PystagramInstagramApi`
    """

    AUTHORIZE_URL: str = "https://www.instagram.com/oauth/authorize"
    """ The page on which the user grants permissions."""
    CODE_URL: str = "https://api.instagram.com"
    """ The host exchanging authorization codes."""
    TOKEN_URL: str = "https://graph.instagram.com"
    """ The host managing long-lived tokens, whose endpoints are not versioned."""

    def __init__(self, graph_api: PystagramGraphApiProtocol) -> None:
        """ Initialize the login flow."""
        self.graph_api = graph_api

    def authorization_url(self, redirect_uri: str, scopes: Sequence[str | Scopes] = (Scopes.INSTAGRAM_BUSINESS_BASIC,), state: str | None = None, enable_fb_login: bool | None = None, force_reauth: bool | None = None) -> str:
        """ Build the URL to which the user must be redirected to log in. No request is sent.
        :param redirect_uri: The URI receiving the authorization code, which must be declared in the app.
        :type redirect_uri: str
        :param scopes: The permissions to request, starting with `instagram_business_`, defaults to `instagram_business_basic`
        :type scopes: Sequence[str | Scopes], optional
        :param state: A value sent back to the redirect URI, to protect against CSRF, defaults to None
        :type state: str, optional
        :param enable_fb_login: Whether the user can log in with Facebook, defaults to None
        :type enable_fb_login: bool, optional
        :param force_reauth: Whether the user must log in again, defaults to None
        :type force_reauth: bool, optional
        :return: The URL of the authorization page.
        :rtype: str
        """
        params = {
            "client_id": self.graph_api.app_id,
            "redirect_uri": redirect_uri,
            "response_type": "code",
            "scope": format_values(scopes),
            "state": state,
            "enable_fb_login": enable_fb_login,
            "force_reauth": force_reauth,
        }
        return f"{self.AUTHORIZE_URL}?{urlencode(encode_params(params))}"

    def create_token(self, code: str, redirect_uri: str) -> PystagramApiResponse:
        """ Exchange an authorization code for an access token valid for 1 hour.
        :param code: The authorization code received on the redirect URI.
        :type code: str
        :param redirect_uri: The redirect URI given to :meth:`authorization_url`.
        :type redirect_uri: str
        :return: The response from the `POST /oauth/access_token` endpoint, holding `access_token`, `user_id` and `permissions`.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        params = {
            "client_id": self.graph_api.app_id,
            "client_secret": self.graph_api.app_secret,
            "grant_type": "authorization_code",
            "redirect_uri": redirect_uri,
            # Instagram appends `#_` to the redirect URI, which is not part of the code.
            "code": code.removesuffix("#_"),
        }
        response = self.graph_api.api_request(
            method="POST", endpoint="/oauth/access_token", params=params, base_url=self.CODE_URL
        )
        # The token is documented as wrapped in a `data` list, but is returned unwrapped.
        if response.data.get("data"):
            response.data = response.data["data"][0]
        return response

    def create_long_lived_token(self, access_token: str | None = None) -> PystagramApiResponse:
        """ Exchange a token valid for 1 hour for a token valid for 60 days.
        :param access_token: The short-lived access token, inferred from the `PystagramInstagramApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `GET /access_token` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        params = {
            "grant_type": "ig_exchange_token",
            "client_secret": self.graph_api.app_secret,
            "access_token": access_token or self.graph_api._access_token,
        }
        return self.graph_api.api_request(
            method="GET", endpoint="/access_token", params=params, base_url=self.TOKEN_URL
        )

    def refresh_token(self, access_token: str | None = None) -> PystagramApiResponse:
        """ Extend a long-lived token for 60 days. It must be at least 24 hours old, and not expired.
        :param access_token: The long-lived access token, inferred from the `PystagramInstagramApi` instance if None, defaults to None
        :type access_token: str, optional
        :return: The response from the `GET /refresh_access_token` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        params = {
            "grant_type": "ig_refresh_token",
            "access_token": access_token or self.graph_api._access_token,
        }
        return self.graph_api.api_request(
            method="GET", endpoint="/refresh_access_token", params=params, base_url=self.TOKEN_URL
        )
