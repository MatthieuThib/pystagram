from enum import Enum, unique


@unique
class MediaType(str, Enum):
    """ Type of a media container. Containers of images have none."""
    CAROUSEL = "CAROUSEL"
    REELS = "REELS"
    STORIES = "STORIES"
    # Only for the videos of a carousel.
    VIDEO = "VIDEO"
