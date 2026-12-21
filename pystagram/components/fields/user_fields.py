from enum import unique

from pystagram.components.fields.fields import Fields


@unique
class UserFields(Fields):
    """ Fields available on an Instagram account."""
    # Only on `GET /me` with Instagram Login.
    ACCOUNT_TYPE = "account_type"
    BIOGRAPHY = "biography"
    FOLLOWERS_COUNT = "followers_count"
    FOLLOWS_COUNT = "follows_count"
    # Not available with Instagram Login.
    HAS_PROFILE_PIC = "has_profile_pic"
    ID = "id"
    # Not available with Instagram Login.
    IS_PUBLISHED = "is_published"
    # Not available with Instagram Login.
    LEGACY_INSTAGRAM_USER_ID = "legacy_instagram_user_id"
    MEDIA_COUNT = "media_count"
    NAME = "name"
    PROFILE_PICTURE_URL = "profile_picture_url"
    # Not available with Instagram Login.
    SHOPPING_PRODUCT_TAG_ELIGIBILITY = "shopping_product_tag_eligibility"
    # Only on `GET /me` with Instagram Login.
    USER_ID = "user_id"
    USERNAME = "username"
    WEBSITE = "website"
