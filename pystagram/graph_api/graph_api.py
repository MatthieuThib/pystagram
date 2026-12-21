from warnings import deprecated

from pystagram.client import PystagramClient
from pystagram.flows import FacebookLoginFlow
from pystagram.graph_api.endpoints.oauth import Oauth


@deprecated("PystagramGraphApi is deprecated, use PystagramClient(flow=FacebookLoginFlow(app_id, app_secret)) instead")
class PystagramGraphApi(PystagramClient[FacebookLoginFlow]):
    """ [Deprecated] Shortcut for a :class:`pystagram.client.PystagramClient` using
    a :class:`pystagram.flows.FacebookLoginFlow`, kept for the users of Pystagram 1.x.

    :param app_id: The app ID of the Meta app.
    :type app_id: int
    :param app_secret: The app secret of the Meta app.
    :type app_secret: str
    :param access_token: The access token of the app user, defaults to None
    :type access_token: str, optional
    :param base_uri: The host of the Instagram Graph API, defaults to BASE_URI
    :type base_uri: str, optional
    :param api_version: The version of the Instagram Graph API, defaults to API_VERSION
    :type api_version: str, optional
    """

    BASE_URI: str = "graph.facebook.com"
    """ The host of the Instagram Graph API."""

    def __init__(
        self,
        app_id: int,
        app_secret: str,
        access_token: str | None = None,
        base_uri: str = BASE_URI,
        api_version: str = PystagramClient.API_VERSION,
    ) -> None:
        """ Initialize the client."""
        super().__init__(FacebookLoginFlow(app_id, app_secret), access_token, api_version=api_version)
        self.base_url = f"https://{base_uri}/{api_version}"
        self.app_id = app_id
        self.app_secret = app_secret

    @property
    def oauth(self) -> Oauth:
        """ The `OAuth` node of the Instagram Graph API, replaced by `authenticate`.
        See the :class:`pystagram.graph_api.endpoints.oauth.oauth.Oauth` class for additional details.
        """
        return Oauth(self)
