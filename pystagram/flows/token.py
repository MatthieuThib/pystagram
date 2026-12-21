from dataclasses import dataclass, field


@dataclass(frozen=True)
class Token:
    """ Access token obtained by a flow, to store in order to create a client later.

    :param access_token: The access token, left out of the representation of the object.
    :type access_token: str
    :param expires_in: The number of seconds before it expires, None if the API does not tell, defaults to None
    :type expires_in: int | None, optional
    """
    access_token: str = field(repr=False)
    expires_in: int | None = None
