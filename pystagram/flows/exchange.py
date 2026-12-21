import time
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any

from pystagram.flows.token import Token
from pystagram.helpers.errors import PystagramApiError, is_temporary_error

if TYPE_CHECKING:
    from pystagram.helpers.protocols import PystagramApiClientProtocol


MAX_ATTEMPTS: int = 3
RETRY_DELAY: float = 1.0


def get_long_lived_token(client: PystagramApiClientProtocol, endpoint: str, params: Mapping[str, Any], base_url: str | None = None) -> Token:
    """ Exchange a short-lived access token for a long-lived one.

    Temporary failures are retried: the authorization code is already used at this point, so the user would have to log in again.
    """
    attempt = 1
    while True:
        try:
            data = client.api_request(method="GET", endpoint=endpoint, params=params, base_url=base_url).data
            return Token(data["access_token"], data.get("expires_in"))
        except PystagramApiError as err:
            if attempt >= MAX_ATTEMPTS or not is_temporary_error(err):
                raise
        attempt += 1
        time.sleep(RETRY_DELAY)
