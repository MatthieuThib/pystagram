import builtins
from typing import Any

from pystagram.components.tags.tag import Tag


class UserTag(Tag):
    """ Instagram User Tag.

    :param username: Username of a public Instagram account.
    :type username: str
    :param x: X coordinate, required on images, optional on stories, not supported on reels. Range: [0, 1].
    :type x: float | None
    :param y: Y coordinate, required on images, optional on stories, not supported on reels. Range: [0, 1].
    :type y: float | None
    """
    def __init__(self, username: str, x: float | None = None, y: float | None = None) -> None:
        self.username = username
        self.x = x
        self.y = y

    def dict(self) -> builtins.dict[str, Any]:
        """ Return a dictionary representation of the tag."""
        tag = {"username": self.username, "x": self.x, "y": self.y}
        return {key: value for key, value in tag.items() if value is not None}
