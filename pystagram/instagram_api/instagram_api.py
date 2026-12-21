"""
**Instagram API with Instagram Login**
The `Instagram API with Instagram Login <https://developers.facebook.com/documentation/instagram-platform/instagram-api-with-instagram-login>`_
gives access to Instagram professional accounts which are not linked to a Facebook Page.
It replaces the Instagram Basic Display API, shut down by Meta on December 4, 2024.
"""

from typing import NoReturn

from pystagram.components.fields import UserFields
from pystagram.graph_api.endpoints import Comment, Container, Me, Media, User
from pystagram.helpers.api_client import PystagramBaseApiClient
from pystagram.helpers.errors import PystagramApiError, PystagramLoginNotSupportedError
from pystagram.instagram_api.endpoints import Oauth


class PystagramInstagramApi(PystagramBaseApiClient):
    """ Client for making requests to the Instagram API with Instagram Login.
    It shares the nodes of :class:`pystagram.graph_api.graph_api.PystagramGraphApi`. Those which are not available
    with Instagram Login raise a :class:`pystagram.helpers.errors.PystagramLoginNotSupportedError`.

    :param app_id: The Instagram app ID, which is different from the Meta app ID.
    :type app_id: int
    :param app_secret: The Instagram app secret.
    :type app_secret: str
    :param access_token: The access token of the Instagram user, defaults to None
    :type access_token: str, optional
    :param base_uri: The host of the API, defaults to BASE_URI
    :type base_uri: str, optional
    :param api_version: The version of the API, defaults to API_VERSION
    :type api_version: str, optional
    :param user_id: The ID of the Instagram professional account, looked up on first use if None, defaults to None
    :type user_id: str, optional
    :param timeout: Seconds to wait for the API to answer, None to wait forever, defaults to 30
    :type timeout: float, optional
    """

    BASE_URI: str = "graph.instagram.com"
    """ The host of the API."""
    API_VERSION: str = "v27.0"
    """ The version of the API."""
    INSTAGRAM_LOGIN: bool = True
    """ Whether the client uses Instagram Login, which does not support every endpoint."""

    MAX_PAGES: int | None = None
    """ The maximum number of pages to get from paginated endpoints, defaults to None (no limit)."""

    def __init__(
        self,
        app_id: int,
        app_secret: str,
        access_token: str | None = None,
        base_uri: str = BASE_URI,
        api_version: str = API_VERSION,
        user_id: str | None = None,
        timeout: float | None = PystagramBaseApiClient.TIMEOUT,
    ) -> None:
        """ Initialize the client."""
        super().__init__(base_url=f"https://{base_uri}/{api_version}", timeout=timeout)
        self.app_id = app_id
        self.app_secret = app_secret
        self.api_version = api_version
        self._access_token = access_token
        self._user_id = user_id

    def get_user_id(self) -> str:
        """ Look up the ID of the Instagram professional account which owns the access token.

        :return: The ID of the Instagram professional account.
        :rtype: str
        """
        data = self.me.get(fields=[UserFields.USER_ID]).data
        # The user is documented as wrapped in a `data` list, accept it unwrapped as well.
        if data.get("data"):
            data = data["data"][0]
        if not data.get("user_id"):
            raise PystagramApiError("No Instagram professional account found for this access token.")
        return str(data["user_id"])

    @property
    def user_id(self) -> str:
        """ The ID of the Instagram professional account, looked up once if it was not given to the client."""
        if self._user_id is None:
            self._user_id = self.get_user_id()
        return self._user_id

    @property
    def oauth(self) -> Oauth:
        """ The login flow. See the :class:`pystagram.instagram_api.endpoints.oauth.Oauth` class for additional details."""
        return Oauth(self)

    @property
    def me(self) -> Me:
        """ The `Me` node. See the :class:`pystagram.graph_api.endpoints.me.me.Me` class for additional details."""
        return Me(self)

    @property
    def comment(self) -> Comment:
        """ The `Comment` node. See the :class:`pystagram.graph_api.endpoints.comment.comment.Comment` class for additional details."""
        return Comment(self)

    @property
    def container(self) -> Container:
        """ The `Container` node. See the :class:`pystagram.graph_api.endpoints.container.container.Container` class for additional details."""
        return Container(self)

    @property
    def media(self) -> Media:
        """ The `Media` node. See the :class:`pystagram.graph_api.endpoints.media.media.Media` class for additional details."""
        return Media(self)

    @property
    def user(self) -> User:
        """ The `User` node. See the :class:`pystagram.graph_api.endpoints.user.user.User` class for additional details."""
        return User(self)

    @property
    def hashtag(self) -> NoReturn:
        """ [Not Supported] Hashtags are not available with Instagram Login."""
        raise PystagramLoginNotSupportedError("hashtag")

    @property
    def hashtag_search(self) -> NoReturn:
        """ [Not Supported] Hashtags are not available with Instagram Login."""
        raise PystagramLoginNotSupportedError("hashtag_search")

    @property
    def ig_audio(self) -> NoReturn:
        """ [Not Supported] Audios are not available with Instagram Login."""
        raise PystagramLoginNotSupportedError("ig_audio")
