from enum import unique

from pystagram.components.metrics.metrics import Metrics


@unique
class MediaMetrics(Metrics):
    """ Metrics available on a feed media (image, video or carousel)."""
    COMMENTS = "comments"
    FACEBOOK_VIEWS = "facebook_views"
    FOLLOWS = "follows"
    # Only for media created before July 2, 2024.
    IMPRESSIONS = "impressions"
    LIKES = "likes"
    PROFILE_ACTIVITY = "profile_activity"
    PROFILE_VISITS = "profile_visits"
    REACH = "reach"
    # Not available with Instagram Login.
    REPOSTS = "reposts"
    SAVED = "saved"
    SHARES = "shares"
    # Not available with Instagram Login.
    TOTAL_COMMENTS = "total_comments"
    # Not available with Instagram Login.
    TOTAL_LIKES = "total_likes"
    # Not available with Instagram Login.
    TOTAL_VIEWERS = "total_viewers"
    # Not available with Instagram Login.
    TOTAL_VIEWS = "total_views"
    TOTAL_INTERACTIONS = "total_interactions"
    VIEWS = "views"
    # Not available with Instagram Login.
    VIEWERS = "viewers"
