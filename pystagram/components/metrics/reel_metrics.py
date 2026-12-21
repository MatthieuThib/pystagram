from enum import unique

from pystagram.components.metrics.metrics import Metrics


@unique
class ReelMetrics(Metrics):
    """ Metrics available on a reel."""
    COMMENTS = "comments"
    CROSSPOSTED_VIEWS = "crossposted_views"
    FACEBOOK_VIEWS = "facebook_views"
    IG_REELS_AVG_WATCH_TIME = "ig_reels_avg_watch_time"
    IG_REELS_VIDEO_VIEW_TOTAL_TIME = "ig_reels_video_view_total_time"
    LIKES = "likes"
    REACH = "reach"
    REELS_SKIP_RATE = "reels_skip_rate"
    # Not available with Instagram Login.
    REPOSTS = "reposts"
    SAVED = "saved"
    SHARES = "shares"
    TOTAL_INTERACTIONS = "total_interactions"
    # Not available with Instagram Login.
    TOTAL_COMMENTS = "total_comments"
    # Not available with Instagram Login.
    TOTAL_LIKES = "total_likes"
    # Not available with Instagram Login.
    TOTAL_VIEWERS = "total_viewers"
    # Not available with Instagram Login.
    TOTAL_VIEWS = "total_views"
    VIEWS = "views"
    # Not available with Instagram Login.
    VIEWERS = "viewers"
