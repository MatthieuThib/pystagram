from pystagram.components.containers.base_container import BaseContainer
from pystagram.components.media_type.media_type import MediaType
from pystagram.components.tags.product_tag import ProductTag
from pystagram.components.tags.user_tag import UserTag


class VideoContainer(BaseContainer):
    """ Instagram Video Container.

    :param video_url: URL of the video, video must be hosted on a publicly accessible server.
    :type video_url: str
    :param is_carousel_item: Whether the video will appear in a carousel, defaults to False.
    :type is_carousel_item: bool | None, optional
    :param caption: Caption for the video.
    :type caption: str | None, optional
    :param collaborators: List of collaborators.
    :type collaborators: list[str] | None, optional
    :param location_id: Location ID.
    :type location_id: str | None, optional
    :param user_tags: List of user tags.
    :type user_tags: list[UserTag] | None, optional
    :param product_tags: Product tags.
    :type product_tags: list[ProductTag] | None, optional
    """
    def __init__(
        self,
        video_url: str,
        is_carousel_item: bool | None = False,
        caption: str | None = None,
        collaborators: list[str] | None = None,
        location_id: str | None = None,
        user_tags: list[UserTag] | None = None,
        product_tags: list[ProductTag] | None = None,
    ) -> None:
        """ Initialize a VideoContainer."""
        super().__init__()
        self.media_type = MediaType.VIDEO
        self.video_url = video_url
        self.is_carousel_item = is_carousel_item
        self.caption = caption
        self.collaborators = collaborators
        self.location_id = location_id
        self.user_tags = user_tags
        self.product_tags = product_tags
