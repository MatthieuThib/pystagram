from pystagram.components.containers.base_container import BaseContainer
from pystagram.components.media_type.media_type import MediaType


class CarouselContainer(BaseContainer):
    """ Instagram Carousel Container.

    :param children: List of children containers.
    :type children: list[BaseContainer]
    :param caption: Caption for the carousel.
    :type caption: str | None
    """
    def __init__(self, children: list[BaseContainer], caption: str | None = None) -> None:
        """ Initialize a CarouselContainer."""
        super().__init__()
        self.media_type = MediaType.CAROUSEL
        self.children = children
        self.caption = caption
