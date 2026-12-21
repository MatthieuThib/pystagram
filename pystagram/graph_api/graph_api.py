"""
**Instagram Graph API**
The `Instagram Graph API <https://developers.facebook.com/documentation/instagram-platform/overview>`_ allows users of your app
to access data in their Instagram professional accounts (Business and Creator).
The API can be used to get and publish their media, manage and reply to comments on their media,
identify media where they have been @mentioned by other Instagram users, find hashtagged media,
and get basic metadata and metrics about other Instagram professional accounts.
"""

from pystagram.components.fields import AccountFields, UserFields
from pystagram.graph_api.endpoints import (
    Comment,
    Container,
    Hashtag,
    HashtagSearch,
    IgAudio,
    Me,
    Media,
    Oauth,
    User,
)
from pystagram.helpers.api_client import PystagramBaseApiClient
from pystagram.helpers.errors import PystagramApiError, PystagramPermissionError


class PystagramGraphApi(PystagramBaseApiClient):
    """ Client for making requests to the Instagram Graph API, with Facebook Login or Unified Login.
    It extends the :class:`pystagram.helpers.api_client.base_api_client.PystagramBaseApiClient` class.
    For Instagram Login, see :class:`pystagram.instagram_api.instagram_api.PystagramInstagramApi`.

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
    :param user_id: The ID of the Instagram professional account, looked up on first use if None, defaults to None
    :type user_id: str, optional
    :param timeout: Seconds to wait for the API to answer, None to wait forever, defaults to 30
    :type timeout: float, optional
    """

    BASE_URI: str = "graph.facebook.com"
    """ The host of the Instagram Graph API."""
    API_VERSION: str = "v27.0"
    """ The version of the Instagram Graph API."""
    INSTAGRAM_LOGIN: bool = False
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
        """ Initialize the Instagram Graph API client."""
        super().__init__(base_url=f"https://{base_uri}/{api_version}", timeout=timeout)
        self.app_id = app_id
        self.app_secret = app_secret
        self.api_version = api_version
        self._access_token = access_token
        self._user_id = user_id

    def get_user_id(self) -> str:
        """ Look up the ID of the Instagram professional account the access token gives access to.
        Uses the first Facebook Page linked to an Instagram account (Facebook Login),
        then the first Instagram account assigned to the system user (Unified Login).

        :return: The ID of the Instagram professional account.
        :rtype: str
        :raises PystagramApiError: The access token gives access to no Instagram account.
        """
        try:
            pages = self.me.accounts.get(fields=[AccountFields.INSTAGRAM_BUSINESS_ACCOUNT]).data.get("data", [])
        except PystagramPermissionError:
            # Unified Login does not grant the permissions on Facebook Pages.
            pages = []
        for page in pages:
            account_id = page.get(AccountFields.INSTAGRAM_BUSINESS_ACCOUNT.value, {}).get("id")
            if account_id:
                return str(account_id)

        accounts = self.me.assigned_instagram_accounts.get(fields=[UserFields.ID]).data.get("data", [])
        if accounts:
            return str(accounts[0]["id"])
        raise PystagramApiError(
            "No Instagram professional account found for this access token, "
            "check its permissions or pass `user_id` to the client."
        )

    @property
    def user_id(self) -> str:
        """ The ID of the Instagram professional account, looked up once if it was not given to the client."""
        if self._user_id is None:
            self._user_id = self.get_user_id()
        return self._user_id

    @property
    def oauth(self) -> Oauth:
        """ The `OAuth` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.oauth.oauth.Oauth` class for additional details.
        """
        return Oauth(self)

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
    def hashtag_search(self) -> HashtagSearch:
        """ The `HashtagSearch` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.hashtag_search.HashtagSearch` class for additional details.
        """
        return HashtagSearch(self)

    @property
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
    def ig_audio(self) -> IgAudio:
        """ The `IgAudio` node of the Instagram Graph API.
        See the :class:`pystagram.graph_api.endpoints.ig_audio.ig_audio.IgAudio` class for additional details.
        """
        return IgAudio(self)
