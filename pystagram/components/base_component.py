import builtins
from abc import ABC, abstractmethod
from typing import Any


class BaseComponent(ABC):
    """ Abstract class for a parameter sent to the API as a JSON object."""
    @abstractmethod
    def dict(self) -> builtins.dict[str, Any]:
        """ Return a dictionary representation of the component."""
