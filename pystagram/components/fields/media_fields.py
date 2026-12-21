from enum import unique

from pystagram.components.fields.fields import Fields


@unique
class MediaFields(Fields):
    """ Fields available on an Instagram media."""
    ALT_TEXT = "alt_text"
    # Not available with Instagram Login.
    BOOST_ADS_LIST = "boost_ads_list"
    # Not available with Instagram Login.
    BOOST_ELIGIBILITY_INFO = "boost_eligibility_info"
    CAPTION = "caption"
    CHILDREN = "children"
    COMMENTS_COUNT = "comments_count"
    # Not available with Instagram Login.
    COPYRIGHT_CHECK_INFORMATION = "copyright_check_information"
    ID = "id"
    IS_AI_GENERATED = "is_ai_generated"
    IS_COMMENT_ENABLED = "is_comment_enabled"
    IS_SHARED_TO_FEED = "is_shared_to_feed"
    # Not available with Instagram Login.
    LEGACY_INSTAGRAM_MEDIA_ID = "legacy_instagram_media_id"
    LIKE_COUNT = "like_count"
    # Not available with Instagram Login.
    MEDIA_AUDIO_TYPE = "media_audio_type"
    MEDIA_PRODUCT_TYPE = "media_product_type"
    MEDIA_TYPE = "media_type"
    # Omitted by the API for videos with licensed audio or flagged for copyright.
    MEDIA_URL = "media_url"
    OWNER = "owner"
    PERMALINK = "permalink"
    # Not available with Instagram Login.
    REPOSTS_COUNT = "reposts_count"
    # Not available with Instagram Login.
    SAVED_COUNT = "saved_count"
    # Not available with Instagram Login.
    SHARES_COUNT = "shares_count"
    SHORTCODE = "shortcode"
    THUMBNAIL_URL = "thumbnail_url"
    TIMESTAMP = "timestamp"
    # Not available with Instagram Login.
    TOTAL_COMMENTS_COUNT = "total_comments_count"
    # Not available with Instagram Login.
    TOTAL_LIKE_COUNT = "total_like_count"
    # Not available with Instagram Login.
    TOTAL_VIEWS_COUNT = "total_views_count"
    USERNAME = "username"
    # Only through Business Discovery.
    VIEW_COUNT = "view_count"
