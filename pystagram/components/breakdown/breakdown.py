from enum import Enum, unique


@unique
class Breakdown(str, Enum):
    """ Designates how to break down a result set into subsets."""
    # Media insights
    ACTION_TYPE = "action_type"
    STORY_NAVIGATION_ACTION_TYPE = "story_navigation_action_type"
    # Account insights
    AGE = "age"
    CITY = "city"
    CONTACT_BUTTON_TYPE = "contact_button_type"
    COUNTRY = "country"
    FOLLOW_TYPE = "follow_type"
    GENDER = "gender"
    MEDIA_PRODUCT_TYPE = "media_product_type"
