from pystagram.components.containers.base_container import BaseContainer
from pystagram.components.media_type.media_type import MediaType
from pystagram.components.poll import PollAttachment


class CarouselContainer(BaseContainer):
    """ Instagram Carousel Container.

    :param children: IDs of the containers of the images and videos of the carousel, up to 20. Create them first.
    :type children: list[str]
    :param caption: Caption of the post. Not supported on carousel items.
    :type caption: str | None, optional
    :param collaborators: Usernames of the collaborators, up to 3.
    :type collaborators: list[str] | None, optional
    :param location_id: ID of a Facebook Page associated with a location. Not supported on carousel items.
    :type location_id: str | None, optional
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
        children: list[str],
        caption: str | None = None,
        collaborators: list[str] | None = None,
        location_id: str | None = None,
        is_ai_generated: bool | None = None,
        branded_content_sponsor_ids: list[str] | None = None,
        is_paid_partnership: bool | None = None,
        poll_attachment: PollAttachment | None = None,
        is_poll_duration_extended: bool | None = None,
        is_comment_prompt_used: bool | None = None,
    ) -> None:
        """ Initialize a CarouselContainer."""
        super().__init__()
        self.media_type = MediaType.CAROUSEL
        if not all(isinstance(child, str) for child in children):
            raise TypeError("children must be the IDs of containers created with `user.media.create`.")
        self.children = ",".join(children)
        self.caption = caption
        self.collaborators = collaborators
        self.location_id = location_id
        self.is_ai_generated = is_ai_generated
        self.branded_content_sponsor_ids = branded_content_sponsor_ids
        self.is_paid_partnership = is_paid_partnership
        self.poll_attachment = poll_attachment
        self.is_poll_duration_extended = is_poll_duration_extended
        self.is_comment_prompt_used = is_comment_prompt_used
        self._check_caption_add_ons()
