from pystagram.components.containers.base_container import BaseContainer
from pystagram.components.media_type.media_type import MediaType
from pystagram.components.tags.user_tag import UserTag


class StoryContainer(BaseContainer):
    """ Instagram Story Container, holding either an image or a video.

    :param image_url: URL of the image, which must be publicly accessible.
    :type image_url: str | None, optional
    :param video_url: URL of the video, which must be publicly accessible. Leave it out with `resumable`.
    :type video_url: str | None, optional
    :param user_tags: Instagram users to tag.
    :type user_tags: list[UserTag] | None, optional
    :param resumable: Whether the video is a file sent with `container.upload`, defaults to False. Not available with Instagram Login.
    :type resumable: bool, optional
    :param is_ai_generated: Whether to disclose the use of AI. Not supported on carousel items, set it on the carousel.
    :type is_ai_generated: bool | None, optional
    """
    def __init__(
        self,
        image_url: str | None = None,
        video_url: str | None = None,
        user_tags: list[UserTag] | None = None,
        resumable: bool = False,
        is_ai_generated: bool | None = None,
    ) -> None:
        """ Initialize a StoryContainer."""
        super().__init__()
        self.media_type = MediaType.STORIES
        if image_url is None:
            self._set_video(video_url, resumable)
        elif video_url is not None or resumable:
            raise ValueError("A story holds either an image or a video.")
        self.image_url = image_url
        self.user_tags = user_tags
        self.is_ai_generated = is_ai_generated
