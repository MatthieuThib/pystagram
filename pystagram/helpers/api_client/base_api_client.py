from collections.abc import Mapping
from typing import IO, Any

from requests import RequestException, Response, Timeout, request

from pystagram.helpers.api_client.api_response import PystagramApiResponse
from pystagram.helpers.errors import (
    PystagramApiError,
    PystagramApiRequestError,
    PystagramApiTimeoutError,
    PystagramAuthenticationRequiredError,
    PystagramOAuthError,
    build_api_error,
)
from pystagram.helpers.formatters import encode_params


class PystagramBaseApiClient:
    """ A base class for making requests to an API.

    :param base_url: The URL prepended to every endpoint.
    :type base_url: str
    :param timeout: Seconds to wait for the API to answer, None to wait forever, defaults to TIMEOUT
    :type timeout: float | None, optional
    """

    TIMEOUT: float = 30.0
    """ The default request timeout, in seconds."""

    def __init__(self, base_url: str, timeout: float | None = TIMEOUT) -> None:
        self.base_url = base_url
        self.timeout = timeout

    def api_request(
        self,
        method: str,
        endpoint: str,
        params: Mapping[str, Any],
        *,
        base_url: str | None = None,
        headers: Mapping[str, str] | None = None,
        body: bytes | IO[bytes] | None = None,
        timeout: float | None = None,
    ) -> PystagramApiResponse:
        """ Send a request to the API.

        :param method: The HTTP method.
        :type method: str
        :param endpoint: The path of the endpoint, starting with a slash.
        :type endpoint: str
        :param params: The parameters, sent in the body of POST requests and in the query string otherwise. None values are omitted.
        :type params: Mapping[str, Any]
        :param base_url: Overrides the base URL of the client for this request, defaults to None
        :type base_url: str | None, optional
        :param headers: Additional HTTP headers, defaults to None
        :type headers: Mapping[str, str] | None, optional
        :param body: Raw body to upload, in which case params are sent in the query string, defaults to None
        :type body: bytes | IO[bytes] | None, optional
        :param timeout: Overrides the timeout of the client for this request, defaults to None
        :type timeout: float | None, optional
        :return: The response of the API.
        :rtype: PystagramApiResponse
        :raises PystagramAuthenticationRequiredError: The client has no access token.
        :raises PystagramApiTimeoutError: The API did not answer in time.
        :raises PystagramApiRequestError: The API answered with an error.
        :raises PystagramApiError: The API could not be reached, or its answer is not JSON.
        """
        if "access_token" in params and not params["access_token"]:
            raise PystagramAuthenticationRequiredError()
        encoded = encode_params(params)
        in_body = method.upper() == "POST" and body is None
        url = (base_url or self.base_url) + endpoint
        failure: PystagramApiError | None = None
        try:
            response = request(
                url=url,
                method=method,
                params=None if in_body else encoded,
                data=encoded if in_body else body,
                headers=dict(headers) if headers else None,
                timeout=self.timeout if timeout is None else timeout,
            )
        except Timeout as err:
            failure = PystagramApiTimeoutError(self._describe_failure(err, method, url))
        except RequestException as err:
            failure = PystagramApiError(self._describe_failure(err, method, url))
        if failure is not None:
            # Raised out of the `except` blocks: the original exception holds the secrets of the request, and would be
            # kept in `__context__` even with `from None`.
            raise failure

        self._raise_for_error(response, method)
        return PystagramApiResponse(response)

    @staticmethod
    def _describe_failure(err: RequestException, method: str, url: str) -> str:
        """ Describe a network failure without its message, which may contain access tokens and the app secret."""
        # Connection errors wrap the exception of urllib3 telling what went wrong, such as `NameResolutionError`.
        reason = getattr(err.args[0], "reason", None) if err.args else None
        cause = f"{type(err).__name__}, {type(reason).__name__}" if reason is not None else type(err).__name__
        return f"{method} {url} failed ({cause})"

    @staticmethod
    def _raise_for_error(response: Response, method: str) -> None:
        """ Raise the exception matching the error held by a response, if any."""
        try:
            payload = response.json()
        except ValueError as err:
            if not response.ok:
                raise PystagramApiRequestError(
                    {"message": response.text, "code": response.status_code}, response
                ) from err
            raise PystagramApiError(
                f"The API answered with an invalid JSON document (HTTP {response.status_code})"
            ) from err

        if isinstance(payload, dict):
            error = payload.get("error")
            if isinstance(error, dict):
                raise build_api_error(error, response, method)
            if error:
                raise PystagramApiRequestError(str(error), response)
        if not response.ok:
            details = payload if isinstance(payload, dict) else {}
            # Instagram Login OAuth uses `error_message`, resumable uploads use `debug_info`.
            debug_info = details.get("debug_info") or {}
            error_type = details.get("error_type")
            error_class = PystagramOAuthError if error_type == "OAuthException" else PystagramApiRequestError
            raise error_class(
                {
                    **details,
                    "message": details.get("error_message") or debug_info.get("message") or response.text,
                    "type": error_type or debug_info.get("type"),
                    "code": details.get("code", response.status_code),
                },
                response,
            )
