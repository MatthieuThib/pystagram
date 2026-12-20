from pystagram.components.containers.base_container import BaseContainer
from pystagram.components.media_type.media_type import MediaType
from pystagram.components.tags.user_tag import UserTag


class ReelContainer(BaseContainer):
    """ Instagram Reel Container.

    :param video_url: URL of the video, video must be hosted on a publicly accessible server.
    :type video_url: str
    :param share_to_feed: Whether to share the reel to the feed, defaults to True.
    :type share_to_feed: bool | None, optional
    :param caption: Caption for the reel.
    :type caption: str | None, optional
    :param collaborators: List of collaborators.
    :type collaborators: list[str] | None, optional
    :param cover_url: URL of the cover image, cover image must be hosted on a publicly accessible server.
    :type cover_url: str | None, optional
    :param audio_name: Name of the audio.
    :type audio_name: str | None, optional
    :param user_tags: List of user tags.
    :type user_tags: list[UserTag] | None, optional
    :param location_id: Location ID.
    :type location_id: str | None, optional
    :param thumb_offset: Thumbnail offset.
    :type thumb_offset: int | None, optional
    """
    def __init__(
        self,
        video_url: str,
        share_to_feed: bool | None = True,
        caption: str | None = None,
        collaborators: list[str] | None = None,
        cover_url: str | None = None,
        audio_name: str | None = None,
        user_tags: list[UserTag] | None = None,
        location_id: str | None = None,
        thumb_offset: int | None = 0,
    ) -> None:
        """ Initialize a ReelContainer."""
        super().__init__()
        self.media_type = MediaType.REEL
        self.video_url = video_url
        self.share_to_feed = share_to_feed
        self.caption = caption
        self.collaborators = collaborators
        self.cover_url = cover_url
        self.audio_name = audio_name
        self.user_tags = user_tags
        self.location_id = location_id
        self.thumb_offset = thumb_offset
