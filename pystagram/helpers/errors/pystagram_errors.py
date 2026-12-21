from typing import Any


class PystagramApiError(Exception):
    pass


class PystagramApiNotSupportedError(PystagramApiError):
    pass


class PystagramAuthenticationRequiredError(PystagramApiError):
    """ The client has no access token yet."""
    def __init__(self) -> None:
        super().__init__(
            "The client has no access token: pass it one, or log the user in and call `client.authenticate`."
        )

    def __reduce__(self) -> tuple[Any, ...]:
        """ Pickle the arguments of the constructor instead of the message."""
        return type(self), (), self.__dict__


class PystagramLoginNotSupportedError(PystagramApiNotSupportedError):
    """ The operation is not available with Instagram Login.

    :param operation: The name of the operation.
    :type operation: str
    """
    def __init__(self, operation: str) -> None:
        self.operation = operation
        super().__init__(
            f"`{operation}` is not available with Instagram Login, "
            "use FacebookLoginFlow or UnifiedLoginFlow instead."
        )

    def __reduce__(self) -> tuple[Any, ...]:
        """ Pickle the arguments of the constructor instead of the message."""
        return type(self), (self.operation,), self.__dict__


class PystagramApiEndpointError(PystagramApiError):
    pass
