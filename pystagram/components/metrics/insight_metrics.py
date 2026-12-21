from enum import unique

from pystagram.components.metrics.metrics import Metrics


@unique
class InsightMetrics(Metrics):
    """ Metrics available on an Instagram account."""
    ACCOUNTS_ENGAGED = "accounts_engaged"
    # Not available with Instagram Login.
    ACTIVE_FOLLOWER_COUNT = "active_follower_count"
    COMMENTS = "comments"
    ENGAGED_AUDIENCE_DEMOGRAPHICS = "engaged_audience_demographics"
    FOLLOWER_COUNT = "follower_count"
    FOLLOWER_DEMOGRAPHICS = "follower_demographics"
    # Not available with Instagram Login.
    FOLLOWER_DEMOGRAPHICS_PERCENTAGE = "follower_demographics_percentage"
    FOLLOWS_AND_UNFOLLOWS = "follows_and_unfollows"
    LIKES = "likes"
    ONLINE_FOLLOWERS = "online_followers"
    PROFILE_LINKS_TAPS = "profile_links_taps"
    PROFILE_VIEWS = "profile_views"
    REACH = "reach"
    REACHED_AUDIENCE_DEMOGRAPHICS = "reached_audience_demographics"
    REPLIES = "replies"
    REPOSTS = "reposts"
    SAVES = "saves"
    SHARES = "shares"
    TOTAL_INTERACTIONS = "total_interactions"
    # Not available with Instagram Login.
    TOTAL_VIEWS = "total_views"
    VIEWS = "views"
    # Not available with Instagram Login.
    VIEWERS = "viewers"
    WEBSITE_CLICKS = "website_clicks"
