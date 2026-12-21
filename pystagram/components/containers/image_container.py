from pystagram.components.containers.base_container import BaseContainer
from pystagram.components.poll import PollAttachment
from pystagram.components.tags.product_tag import ProductTag
from pystagram.components.tags.user_tag import UserTag


class ImageContainer(BaseContainer):
    """ Instagram Image Container.

    :param image_url: URL of the image, which must be publicly accessible.
    :type image_url: str
    :param is_carousel_item: Whether the image will appear in a carousel.
    :type is_carousel_item: bool | None, optional
    :param caption: Caption of the post. Not supported on carousel items.
    :type caption: str | None, optional
    :param collaborators: Usernames of the collaborators, up to 3.
    :type collaborators: list[str] | None, optional
    :param location_id: ID of a Facebook Page associated with a location. Not supported on carousel items.
    :type location_id: str | None, optional
    :param user_tags: Instagram users to tag.
    :type user_tags: list[UserTag] | None, optional
    :param product_tags: Products to tag.
    :type product_tags: list[ProductTag] | None, optional
    :param alt_text: Alternative text of the image, up to 1000 characters.
    :type alt_text: str | None, optional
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
        image_url: str,
        is_carousel_item: bool | None = None,
        caption: str | None = None,
        collaborators: list[str] | None = None,
        location_id: str | None = None,
        user_tags: list[UserTag] | None = None,
        product_tags: list[ProductTag] | None = None,
        alt_text: str | None = None,
        is_ai_generated: bool | None = None,
        branded_content_sponsor_ids: list[str] | None = None,
        is_paid_partnership: bool | None = None,
        poll_attachment: PollAttachment | None = None,
        is_poll_duration_extended: bool | None = None,
        is_comment_prompt_used: bool | None = None,
    ) -> None:
        """ Initialize an ImageContainer."""
        super().__init__()
        self.image_url = image_url
        self.is_carousel_item = is_carousel_item
        self.caption = caption
        self.collaborators = collaborators
        self.location_id = location_id
        self.user_tags = user_tags
        self.product_tags = product_tags
        self.alt_text = alt_text
        self.is_ai_generated = is_ai_generated
        self.branded_content_sponsor_ids = branded_content_sponsor_ids
        self.is_paid_partnership = is_paid_partnership
        self.poll_attachment = poll_attachment
        self.is_poll_duration_extended = is_poll_duration_extended
        self.is_comment_prompt_used = is_comment_prompt_used
        self._check_caption_add_ons()
