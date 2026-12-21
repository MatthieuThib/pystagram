from enum import unique

from pystagram.components.fields.fields import Fields


@unique
class CommentFields(Fields):
    """ Fields available on an Instagram comment."""
    FROM = "from"
    HIDDEN = "hidden"
    ID = "id"
    LEGACY_INSTAGRAM_COMMENT_ID = "legacy_instagram_comment_id"
    LIKE_COUNT = "like_count"
    MEDIA = "media"
    PARENT_ID = "parent_id"
    REPLIES = "replies"
    TEXT = "text"
    TIMESTAMP = "timestamp"
    USER = "user"
    USERNAME = "username"
