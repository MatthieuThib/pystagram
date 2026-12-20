from abc import ABC
from typing import Any

from pystagram.components.media_type.media_type import MediaType
from pystagram.components.tags.tag import Tag


class BaseContainer(ABC):
    """ Abstract class for an Instagram Container."""
    @property
    def fields(self) -> dict[str, Any]:
        """ Returns the fields of the container as a dictionary."""
        values: dict[str, Any] = {}
        for key, value in self.__dict__.items():
            if isinstance(value, MediaType):
                values[key] = value.value
            elif isinstance(value, Tag):
                values[key] = value.dict()
            elif isinstance(value, list):
                values[key] = [
                    item.dict() if isinstance(item, Tag) else item
                    for item in value
                ]
            else:
                values[key] = value
        return values
