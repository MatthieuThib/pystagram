import builtins
from enum import Enum, unique


@unique
class Scopes(str, Enum):
    """ Permissions to request from the app user."""
    # Facebook Login and Unified Login
    CATALOG_MANAGEMENT = "catalog_management"
    INSTAGRAM_BASIC = "instagram_basic"
    INSTAGRAM_BRANDED_CONTENT_CREATOR = "instagram_branded_content_creator"
    INSTAGRAM_CONTENT_PUBLISH = "instagram_content_publish"
    INSTAGRAM_MANAGE_COMMENTS = "instagram_manage_comments"
    INSTAGRAM_MANAGE_CONTENTS = "instagram_manage_contents"
    INSTAGRAM_MANAGE_ENGAGEMENT = "instagram_manage_engagement"
    INSTAGRAM_MANAGE_INSIGHTS = "instagram_manage_insights"
    INSTAGRAM_MANAGE_MESSAGES = "instagram_manage_messages"
    INSTAGRAM_SHOPPING_TAG_PRODUCTS = "instagram_shopping_tag_products"
    PAGES_READ_ENGAGEMENT = "pages_read_engagement"
    PAGES_SHOW_LIST = "pages_show_list"
    # Instagram Login
    INSTAGRAM_BUSINESS_BASIC = "instagram_business_basic"
    INSTAGRAM_BUSINESS_CONTENT_PUBLISH = "instagram_business_content_publish"
    INSTAGRAM_BUSINESS_MANAGE_COMMENTS = "instagram_business_manage_comments"
    INSTAGRAM_BUSINESS_MANAGE_INSIGHTS = "instagram_business_manage_insights"
    INSTAGRAM_BUSINESS_MANAGE_MESSAGES = "instagram_business_manage_messages"

    @classmethod
    def list(cls) -> builtins.list[str]:
        """ Return a list of all scopes values."""
        return [scope.value for scope in cls]
