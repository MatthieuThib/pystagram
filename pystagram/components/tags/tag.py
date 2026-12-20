import builtins
from abc import ABC, abstractmethod
from typing import Any


class Tag(ABC):
    """ Abstract class for an Instagram Tag."""
    @abstractmethod
    def dict(self) -> builtins.dict[str, Any]:
        pass
