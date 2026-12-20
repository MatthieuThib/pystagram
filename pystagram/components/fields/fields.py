import builtins
from enum import Enum

from pystagram.components.fields.base_fields import BaseFields


class Fields(str, Enum, metaclass=BaseFields):
    """ Base class for fields."""
    @classmethod
    def list(cls) -> builtins.list[str]:
        """ Return a list of all fields values."""
        return list(map(lambda field: field.value, cls))
