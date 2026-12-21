from pystagram.components.audio import AudioConfiguration
from pystagram.components.containers.base_container import BaseContainer
from pystagram.components.graduation_strategy import GraduationStrategy
from pystagram.components.media_type.media_type import MediaType
from pystagram.components.poll import PollAttachment
from pystagram.components.tags.user_tag import UserTag


class ReelContainer(BaseContainer):
    """ Instagram Reel Container.

    :param video_url: URL of the video, which must be publicly accessible. Leave it out with `resumable`.
    :type video_url: str | None, optional
    :param share_to_feed: Whether the reel can also appear in the feed, defaults to True.
    :type share_to_feed: bool | None, optional
    :param caption: Caption of the post. Not supported on carousel items.
    :type caption: str | None, optional
    :param collaborators: Usernames of the collaborators, up to 3.
    :type collaborators: list[str] | None, optional
    :param cover_url: URL of the cover image, which must be publicly accessible. Takes precedence over `thumb_offset`.
    :type cover_url: str | None, optional
    :param audio_name: Name of the audio of the reel.
    :type audio_name: str | None, optional
    :param user_tags: Instagram users to tag.
    :type user_tags: list[UserTag] | None, optional
    :param location_id: ID of a Facebook Page associated with a location. Not supported on carousel items.
    :type location_id: str | None, optional
    :param thumb_offset: Position of the frame used as thumbnail, in milliseconds.
    :type thumb_offset: int | None, optional
    :param resumable: Whether the video is a file sent with `container.upload`, defaults to False. Not available with Instagram Login.
    :type resumable: bool, optional
    :param graduation_strategy: Publishes a trial reel, which is shared with followers under this condition.
    :type graduation_strategy: GraduationStrategy | None, optional
    :param audio_configuration: Audio to attach to the reel. Requires a `video_url`, not available with Instagram Login.
    :type audio_configuration: AudioConfiguration | None, optional
    :param is_ai_generated: Whether to disclose the use of AI. Not supported on carousel items, set it on the carousel.
    :type is_ai_generated: bool | None, optional
    :param branded_content_sponsor_ids: IDs of the brands to tag as partners, up to 2. Not available with Instagram Login.
    :type branded_content_sponsor_ids: list[str] | None, optional
    :param is_paid_partnership: Whether to add the "Paid partnership" label. Not available with Instagram Login.
    :type is_paid_partnership: bool | None, optional
    :param poll_attachment: Poll attached to the caption. Not available with Instagram Login.
    :type poll_attachment: PollAttachment | None, optional
    :param is_poll_duration_extended: Whether the poll stays open indefinitely, instead of 3 days.
    :type is_poll_duration_extended: bool | None, optional
    :param is_comment_prompt_used: Whether the caption is a prompt answered in the comments. Not available with Instagram Login.
    :type is_comment_prompt_used: bool | None, optional
    """
    def __init__(
        self,
        video_url: str | None = None,
        share_to_feed: bool | None = True,
        caption: str | None = None,
        collaborators: list[str] | None = None,
        cover_url: str | None = None,
        audio_name: str | None = None,
        user_tags: list[UserTag] | None = None,
        location_id: str | None = None,
        thumb_offset: int | None = None,
        resumable: bool = False,
        graduation_strategy: GraduationStrategy | None = None,
        audio_configuration: AudioConfiguration | None = None,
        is_ai_generated: bool | None = None,
        branded_content_sponsor_ids: list[str] | None = None,
        is_paid_partnership: bool | None = None,
        poll_attachment: PollAttachment | None = None,
        is_poll_duration_extended: bool | None = None,
        is_comment_prompt_used: bool | None = None,
    ) -> None:
        """ Initialize a ReelContainer."""
        super().__init__()
        self.media_type = MediaType.REELS
        self._set_video(video_url, resumable)
        if resumable and audio_configuration is not None:
            # The API accepts it, but publishes the reel without the audio.
            raise ValueError("audio_configuration requires a video_url, it is ignored on uploaded files.")
        self.trial_params = (
            {"graduation_strategy": graduation_strategy.value} if graduation_strategy is not None else None
        )
        self.share_to_feed = share_to_feed
        self.caption = caption
        self.collaborators = collaborators
        self.cover_url = cover_url
        self.audio_name = audio_name
        self.user_tags = user_tags
        self.location_id = location_id
        self.thumb_offset = thumb_offset
        self.audio_configuration = audio_configuration
        self.is_ai_generated = is_ai_generated
        self.branded_content_sponsor_ids = branded_content_sponsor_ids
        self.is_paid_partnership = is_paid_partnership
        self.poll_attachment = poll_attachment
        self.is_poll_duration_extended = is_poll_duration_extended
        self.is_comment_prompt_used = is_comment_prompt_used
        self._check_caption_add_ons()
