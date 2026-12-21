from typing import TYPE_CHECKING
from urllib.parse import urlencode

from pystagram.flows.accounts import find_assigned_account
from pystagram.flows.api_host import ApiHost
from pystagram.flows.token import Token
from pystagram.helpers.formatters import encode_params

if TYPE_CHECKING:
    from pystagram.helpers.protocols import PystagramApiClientProtocol


class UnifiedLoginFlow:
    """ Log in with either Instagram or Facebook, without a Facebook Page. Recommended by Meta for new integrations.

    :param app_id: The app ID of the Meta app.
    :type app_id: int | str
    :param app_secret: The app secret of the Meta app.
    :type app_secret: str
    :param config_id: The ID of the login configuration, which holds the permissions to request.
    :type config_id: int | str
    """

    AUTHORIZE_URL: str = "https://www.facebook.com/dialog/oauth"
    """ The page on which the user grants permissions."""

    host = ApiHost.UNIFIED
    access_token = None

    def __init__(self, app_id: int | str, app_secret: str, config_id: int | str) -> None:
        """ Initialize the flow."""
        self.app_id = app_id
        self.app_secret = app_secret
        self.config_id = config_id

    def authorization_url(self, redirect_uri: str, state: str | None = None, display: str | None = None, prompt: str | None = None) -> str:
        """ Build the URL to which the user must be redirected to log in. No request is sent.
        :param redirect_uri: The URI receiving the authorization code, which must match the one of the configuration.
        :type redirect_uri: str
        :param state: A random value sent back to the redirect URI, to check against CSRF, defaults to None
        :type state: str, optional
        :param display: Set to `popup` to open the page in a popup, defaults to None
        :type display: str, optional
        :param prompt: Set to `login` to always offer both Instagram and Facebook, defaults to None
        :type prompt: str, optional
        :return: The URL of the authorization page.
        :rtype: str
        """
        params = {
            "client_id": self.app_id,
            "config_id": self.config_id,
            "redirect_uri": redirect_uri,
            "response_type": "code",
            "state": state,
            "display": display,
            "prompt": prompt,
        }
        return f"{self.AUTHORIZE_URL}?{urlencode(encode_params(params))}"

    def exchange_code(self, client: PystagramApiClientProtocol, code: str, redirect_uri: str) -> Token:
        """ Exchange an authorization code for a system user access token, whose lifetime is set in the configuration.
        See :meth:`pystagram.client.PystagramClient.authenticate`.
        """
        data = client.api_request(
            method="GET",
            endpoint="/oauth/access_token",
            params={
                "client_id": self.app_id,
                "client_secret": self.app_secret,
                # Missing from the documentation of this login, but the API rejects the code without it.
                "redirect_uri": redirect_uri,
                "code": code,
            },
        ).data
        return Token(data["access_token"], data.get("expires_in"))

    def find_user_id(self, client: PystagramApiClientProtocol) -> str | None:
        """ Look up the first Instagram account shared by the user."""
        return find_assigned_account(client)
