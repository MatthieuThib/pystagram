import builtins
from typing import Any

from pystagram.components.tags.tag import Tag


class ProductTag(Tag):
    """ Instagram Product Tag.

    :param product_id: Product id.
    :type product_id: str
    :param x: X coordinate, only for images. Range: [0, 1].
    :type x: float | None
    :param y: Y coordinate, only for images. Range: [0, 1].
    :type y: float | None
    :param merchant_id: Merchant id.
    :type merchant_id: str | None
    """
    def __init__(self, product_id: str, x: float | None = None, y: float | None = None, merchant_id: str | None = None) -> None:
        self.product_id = product_id
        self.merchant_id = merchant_id
        self.x = x
        self.y = y

    def dict(self) -> builtins.dict[str, Any]:
        """ Return a dictionary representation of the tag."""
        tag = {"product_id": self.product_id, "x": self.x, "y": self.y}
        return {key: value for key, value in tag.items() if value is not None}

    def info(self) -> builtins.dict[str, Any]:
        """ Return an alternative dictionary representation of the tag."""
        return {
            "product_id": self.product_id,
            "merchant_id": self.merchant_id,
        }
