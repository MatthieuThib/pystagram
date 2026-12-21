from pystagram.components.containers.base_container import BaseContainer
from pystagram.components.media_type.media_type import MediaType
from pystagram.components.tags.product_tag import ProductTag
from pystagram.components.tags.user_tag import UserTag


class VideoContainer(BaseContainer):
    """ Instagram Video Container, for the videos of a carousel. Use a ReelContainer to publish a single video.

    :param video_url: URL of the video, which must be publicly accessible. Leave it out with `resumable`.
    :type video_url: str | None, optional
    :param user_tags: Instagram users to tag.
    :type user_tags: list[UserTag] | None, optional
    :param product_tags: Products to tag.
    :type product_tags: list[ProductTag] | None, optional
    :param thumb_offset: Position of the frame used as thumbnail, in milliseconds.
    :type thumb_offset: int | None, optional
    :param resumable: Whether the video is a file sent with `container.upload`, defaults to False. Not available with Instagram Login.
    :type resumable: bool, optional
    """
    def __init__(
        self,
        video_url: str | None = None,
        user_tags: list[UserTag] | None = None,
        product_tags: list[ProductTag] | None = None,
        thumb_offset: int | None = None,
        resumable: bool = False,
    ) -> None:
        """ Initialize a VideoContainer."""
        super().__init__()
        self.media_type = MediaType.VIDEO
        self.is_carousel_item = True
        self._set_video(video_url, resumable)
        self.user_tags = user_tags
        self.product_tags = product_tags
        self.thumb_offset = thumb_offset
