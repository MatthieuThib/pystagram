from pystagram.helpers.api_client import PystagramApiResponse
from pystagram.helpers.protocols import GraphApiNodeProtocol

class AccessToken:
    """ The `AccessToken` endpoint of the Instagram Graph API.
    :param oauth: An instance of the :class:`Oauth` class.
    :type oauth: :class:`Oauth`
    """
    def __init__(self, oauth: GraphApiNodeProtocol) -> None:
        """ Initializes the `AccessToken` class."""
        self.oauth = oauth

    def get(self, grant_type: str | None = "fb_exchange_token", client_id: int | None = None, client_secret: str | None = None, fb_exchange_token: str | None = None) -> PystagramApiResponse:
        """ Gets a Long-Lived User Access Token.
        Gets a long-lived user access token from a short-lived user access token.
        :param grant_type: The type of grant to request, defaults to "fb_exchange_token"
        :type grant_type: str, optional
        :param client_id: The app ID of the Instagram app, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type client_id: int, optional
        :param client_secret: The app secret of the Instagram app, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type client_secret: str, optional
        :param fb_exchange_token: The short-lived user access token, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type fb_exchange_token: str, optional
        :return: The response from the `GET /oauth/access_token` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        params = {
            "grant_type": grant_type,
            "client_id": client_id or self.oauth.graph_api.app_id,
            "client_secret": client_secret or self.oauth.graph_api.app_secret,
            "fb_exchange_token": fb_exchange_token or self.oauth.graph_api._access_token,
        }
        return self.oauth.graph_api.api_request(method="GET", endpoint="/oauth/access_token", params=params)

    def create(self, code: str, redirect_uri: str | None = None, client_id: int | None = None, client_secret: str | None = None) -> PystagramApiResponse:
        """ Exchange the code received at the end of the login for an access token.
        With Unified Login, the token is a Business Integration System User access token.
        :param code: The authorization code received on the redirect URI.
        :type code: str
        :param redirect_uri: The redirect URI used to log in, not needed with Unified Login, defaults to None
        :type redirect_uri: str, optional
        :param client_id: The app ID of the Meta app, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type client_id: int, optional
        :param client_secret: The app secret of the Meta app, inferred from the `PystagramGraphApi` instance if None, defaults to None
        :type client_secret: str, optional
        :return: The response from the `GET /oauth/access_token` endpoint.
        :rtype: :class:`pystagram.helpers.api_client.api_response.PystagramApiResponse`
        """
        params = {
            "client_id": client_id or self.oauth.graph_api.app_id,
            "client_secret": client_secret or self.oauth.graph_api.app_secret,
            "redirect_uri": redirect_uri,
            "code": code,
        }
        return self.oauth.graph_api.api_request(method="GET", endpoint="/oauth/access_token", params=params)
