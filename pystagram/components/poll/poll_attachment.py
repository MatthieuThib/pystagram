import builtins
from typing import Any

from pystagram.components.base_component import BaseComponent


class PollAttachment(BaseComponent):
    """ Poll attached to a post, whose question is the caption. Not available with Instagram Login.

    :param options: The 2 to 4 options of the poll, up to 25 characters each.
    :type options: list[str]
    """
    def __init__(self, options: list[str]) -> None:
        if not 2 <= len(options) <= 4:
            raise ValueError("A poll must have between 2 and 4 options.")
        self.options = options

    def dict(self) -> builtins.dict[str, Any]:
        """ Return a dictionary representation of the poll."""
        return {f"option_{letter}": option for letter, option in zip("abcd", self.options)}
