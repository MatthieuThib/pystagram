from enum import unique

from pystagram.components.metrics.metrics import Metrics


@unique
class StoryMetrics(Metrics):
    """ Metrics available on a story, for 24 hours. Error code 10 is returned while it has too few viewers."""
    FACEBOOK_VIEWS = "facebook_views"
    FOLLOWS = "follows"
    # Not available with Instagram Login.
    LINK_CLICKS = "link_clicks"
    NAVIGATION = "navigation"
    PROFILE_ACTIVITY = "profile_activity"
    PROFILE_VISITS = "profile_visits"
    REACH = "reach"
    REPLIES = "replies"
    # Not available with Instagram Login.
    REPOSTS = "reposts"
    SHARES = "shares"
    TOTAL_INTERACTIONS = "total_interactions"
    # Not available with Instagram Login.
    TOTAL_VIEWERS = "total_viewers"
    # Not available with Instagram Login.
    TOTAL_VIEWS = "total_views"
    VIEWS = "views"
    # Not available with Instagram Login.
    VIEWERS = "viewers"
