class PystagramApiError(Exception):
    pass


class PystagramApiNotSupportedError(PystagramApiError):
    pass


class PystagramLoginNotSupportedError(PystagramApiNotSupportedError):
    """ The operation is not available with Instagram Login.

    :param operation: The name of the operation.
    :type operation: str
    """
    def __init__(self, operation: str) -> None:
        self.operation = operation
        super().__init__(
            f"`{operation}` is not available with Instagram Login, "
            "use PystagramGraphApi with Facebook Login or Unified Login instead."
        )


class PystagramApiEndpointError(PystagramApiError):
    pass
