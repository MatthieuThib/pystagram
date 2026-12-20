import builtins
from typing import Any

from pystagram.components.tags.tag import Tag


class UserTag(Tag):
    def __init__(self, username: str, x: float, y: float) -> None:
        self.username = username
        self.x = x
        self.y = y

    def dict(self) -> builtins.dict[str, Any]:
        return {
            "username": self.username,
            "x": self.x,
            "y": self.y
        }
