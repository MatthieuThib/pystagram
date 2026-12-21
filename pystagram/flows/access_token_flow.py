from typing import TYPE_CHECKING

from pystagram.flows.accounts import find_assigned_account, find_instagram_account, find_page_account
from pystagram.flows.api_host import ApiHost
from pystagram.helpers.errors import (
    PystagramApiRequestError,
    PystagramOAuthError,
    PystagramPermissionError,
    PystagramRateLimitError,
    is_temporary_error,
)

if TYPE_CHECKING:
    from pystagram.helpers.protocols import PystagramApiClientProtocol


class AccessTokenFlow:
    """ Use an access token obtained elsewhere, such as the App Dashboard. No app ID or app secret is needed.
    Unlike the other flows, it belongs to a single user.

    :param access_token: The access token.
    :type access_token: str
    :param host: The host of the login for which the token was created: `ApiHost.FACEBOOK`, `ApiHost.UNIFIED` or `ApiHost.INSTAGRAM`.
    :type host: ApiHost
    """

    def __init__(self, access_token: str, host: ApiHost) -> None:
        """ Initialize the flow."""
        if not access_token:
            raise ValueError("access_token should not be empty.")
        self._access_token = access_token
        self._host = ApiHost(host)

    @property
    def host(self) -> ApiHost:
        """ The host to which the client sends its requests."""
        return self._host

    @property
    def access_token(self) -> str:
        """ The access token given to the flow."""
        return self._access_token

    def find_user_id(self, client: PystagramApiClientProtocol) -> str | None:
        """ Look up the first Instagram account the token gives access to, whatever the login it comes from."""
        if self.host is ApiHost.INSTAGRAM:
            return find_instagram_account(client)
        pages_error: PystagramPermissionError | None = None
        try:
            user_id = find_page_account(client)
        except PystagramPermissionError as err:
            # The tokens of Unified Login do not come with permissions on Facebook Pages.
            user_id, pages_error = None, err
        if user_id:
            return user_id
        try:
            return find_assigned_account(client)
        except PystagramApiRequestError as err:
            if isinstance(err, (PystagramOAuthError, PystagramRateLimitError)) or is_temporary_error(err):
                raise
            # Only system users have assigned accounts: for other users, the answer about Pages is the relevant one.
            if pages_error is not None:
                raise pages_error from err
            return None
