"""
**Instagram Platform**
The `Instagram Platform <https://developers.facebook.com/documentation/instagram-platform/overview>`_ gives access to
Instagram professional accounts (Business and Creator): their media, comments and insights, and publishing.
"""

from pystagram.flows import Flow, OAuthFlow, RefreshableFlow, Token
from pystagram.graph_api.endpoints import (
    Comment,
    Container,
    Hashtag,
    HashtagSearch,
    IgAudio,
    Me,
    Media,
    User,
)
from pystagram.helpers.api_client import PystagramBaseApiClient
from pystagram.helpers.decorators import facebook_login_only
from pystagram.helpers.errors import PystagramApiError, PystagramApiNotSupportedError


class PystagramClient[F: Flow](PystagramBaseApiClient):
    """ Client for making requests to the Instagram Platform, on behalf of one user.

    The flow decides how the client gets its access token, and which endpoints are available:
    :class:`pystagram.flows.FacebookLoginFlow`, :class:`pystagram.flows.InstagramLoginFlow`,
    :class:`pystagram.flows.UnifiedLoginFlow` or :class:`pystagram.flows.AccessTokenFlow`.

    :param flow: The way the client gets access to the Instagram account.
    :type flow: Flow
    :param access_token: An access token previously obtained with the same flow, defaults to the one of the flow, if any
    :type access_token: str, optional
    :param user_id: The ID of the Instagram professional account, looked up on first use if None, defaults to None
    :type user_id: str, optional
    :param api_version: The version of the API, defaults to API_VERSION
    :type api_version: str, optional
    :param timeout: Seconds to wait for the API to answer, None to wait forever, defaults to 30
    :type timeout: float, optional
    """

    API_VERSION: str = "v27.0"
    """ The version of the API."""

    MAX_PAGES: int | None = None
    """ The maximum number of pages to get from paginated endpoints, defaults to None (no limit)."""

    def __init__(
        self,
        flow: F,
        access_token: str | None = None,
        user_id: str | None = None,
        api_version: str = API_VERSION,
        timeout: float | None = PystagramBaseApiClient.TIMEOUT,
    ) -> None:
        """ Initialize the client."""
        super().__init__(base_url=f"https://{flow.host.value}/{api_version}", timeout=timeout)
        self._flow = flow
        self.api_version = api_version
        self._access_token = access_token or flow.access_token
        self._user_id = user_id

    @property
    def flow(self) -> F:
        """ The way the client gets access to the Instagram account."""
        return self._flow

    def authenticate(self: PystagramClient[OAuthFlow], code: str, redirect_uri: str) -> Token:
        """ Finish the login of the user, whose access token is then used by the client.
        Check the `state` received with the code before calling this method.

        :param code: The authorization code received on the redirect URI.
        :type code: str
        :param redirect_uri: The redirect URI given to `flow.authorization_url`.
        :type redirect_uri: str
        :return: The access token, to store in order to create a client later.
        :rtype: Token
        :raises PystagramApiNotSupportedError: The user does not log in with this flow.
        """
        if not isinstance(self.flow, OAuthFlow):
            raise PystagramApiNotSupportedError(f"{type(self.flow).__name__} has no login to finish.")
        token = self.flow.exchange_code(self, code, redirect_uri)
        self._access_token = token.access_token
        # The user who just logged in may not be the previous one.
        self._user_id = None
        return token

    def refresh_token(self: PystagramClient[RefreshableFlow]) -> Token:
        """ Extend the access token, which is then used by the client.

        :return: The new access token, to store instead of the previous one.
        :rtype: Token
        :raises PystagramApiNotSupportedError: The user must log in again with this flow.
        """
        if not isinstance(self.flow, RefreshableFlow):
            raise PystagramApiNotSupportedError(f"{type(self.flow).__name__} cannot extend access tokens.")
        token = self.flow.refresh(self, self._access_token or "")
        self._access_token = token.access_token
        return token

    def get_user_id(self) -> str:
        """ Look up the ID of the Instagram professional account the access token gives access to.

        :return: The ID of the Instagram professional account.
        :rtype: str
        :raises PystagramApiError: The access token gives access to no Instagram account.
        """
        user_id = self.flow.find_user_id(self)
        if user_id is None:
            raise PystagramApiError(
                "No Instagram professional account found for this access token, "
                "check its permissions or pass `user_id` to the client."
            )
        return user_id

    @property
    def user_id(self) -> str:
        """ The ID of the Instagram professional account, looked up once if it was not given to the client."""
        if self._user_id is None:
            self._user_id = self.get_user_id()
        return self._user_id

    @property
    def me(self) -> Me:
        """ The `Me` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.me.me.Me` class for additional details.
        """
        return Me(self)

    @property
    def comment(self) -> Comment:
        """ The `Comment` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.comment.comment.Comment` class for additional details.
        """
        return Comment(self)

    @property
    def container(self) -> Container:
        """ The `Container` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.container.container.Container` class for additional details.
        """
        return Container(self)

    @property
    @facebook_login_only
    def hashtag_search(self) -> HashtagSearch:
        """ The `HashtagSearch` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.hashtag_search.HashtagSearch` class for additional details.
        """
        return HashtagSearch(self)

    @property
    @facebook_login_only
    def hashtag(self) -> Hashtag:
        """ The `Hashtag` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.hashtag.hashtag.Hashtag` class for additional details.
        """
        return Hashtag(self)

    @property
    def media(self) -> Media:
        """ The `Media` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.media.media.Media` class for additional details.
        """
        return Media(self)

    @property
    def user(self) -> User:
        """ The `User` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.user.user.User` class for additional details.
        """
        return User(self)

    @property
    @facebook_login_only
    def ig_audio(self) -> IgAudio:
        """ The `IgAudio` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.ig_audio.ig_audio.IgAudio` class for additional details.
        """
        return IgAudio(self)
