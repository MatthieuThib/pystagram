from typing import Any

from requests import HTTPError, Response, Timeout

from pystagram.helpers.errors.pystagram_errors import PystagramApiError


class PystagramApiTimeoutError(PystagramApiError, Timeout):
    """ The API did not answer within the configured timeout."""


class PystagramApiRequestError(PystagramApiError, HTTPError):
    """ The API answered with an error.

    :param error: The error returned by the API, or a plain message.
    :type error: dict[str, Any] | str
    :param response: The HTTP response holding the error, defaults to None
    :type response: Response | None, optional
    """
    def __init__(self, error: dict[str, Any] | str, response: Response | None = None) -> None:
        self.error: dict[str, Any] = error if isinstance(error, dict) else {"message": error}
        self.message: str | None = self.error.get("message")
        self.type: str | None = self.error.get("type")
        self.code: int | None = self.error.get("code")
        self.error_subcode: int | None = self.error.get("error_subcode")
        self.error_user_title: str | None = self.error.get("error_user_title")
        self.error_user_msg: str | None = self.error.get("error_user_msg")
        self.is_transient: bool = bool(self.error.get("is_transient", False))
        self.fbtrace_id: str | None = self.error.get("fbtrace_id")
        super().__init__(str(self.error), response=response)

    def __reduce__(self) -> tuple[Any, ...]:
        """ Pickle the arguments of the constructor instead of the message."""
        return type(self), (self.error, self.response), self.__dict__


class PystagramOAuthError(PystagramApiRequestError):
    """ The access token is missing, invalid or expired."""


class PystagramPermissionError(PystagramApiRequestError):
    """ The app or the user lacks a permission required by the endpoint."""


class PystagramRateLimitError(PystagramApiRequestError):
    """ Too many calls were made to the API."""


class PystagramPublishingError(PystagramApiRequestError):
    """ A media could not be created or published, see `error_subcode` for the reason."""


OAUTH_CODES = frozenset({102, 190})
RATE_LIMIT_CODES = frozenset({4, 17, 32, 613, 80002})


def build_api_error(error: dict[str, Any], response: Response | None = None, method: str = "GET") -> PystagramApiRequestError:
    """ Build the exception matching an error returned by the API.

    :param error: The error returned by the API.
    :type error: dict[str, Any]
    :param response: The HTTP response holding the error, defaults to None
    :type response: Response | None, optional
    :param method: The HTTP method of the request, defaults to "GET"
    :type method: str, optional
    :return: The exception to raise.
    :rtype: PystagramApiRequestError
    """
    code = error.get("code")
    subcode = error.get("error_subcode")
    # Publishing subcodes come with generic codes (4, 9, 100...), so they are checked first.
    # Reading insights returns some of them as well.
    if method.upper() == "POST" and isinstance(subcode, int) and 2207000 <= subcode <= 2207999:
        return PystagramPublishingError(error, response)
    if code in OAUTH_CODES:
        return PystagramOAuthError(error, response)
    if code in RATE_LIMIT_CODES:
        return PystagramRateLimitError(error, response)
    if isinstance(code, int) and (code == 10 or 200 <= code <= 299):
        return PystagramPermissionError(error, response)
    return PystagramApiRequestError(error, response)


def is_temporary_error(error: PystagramApiError) -> bool:
    """ Tell whether the same request may succeed later: network failure, timeout or internal error of the API."""
    if isinstance(error, PystagramApiRequestError):
        return error.is_transient or (error.response is not None and error.response.status_code >= 500)
    # The subclasses other than timeouts are raised before any request is sent.
    return isinstance(error, PystagramApiTimeoutError) or type(error) is PystagramApiError
