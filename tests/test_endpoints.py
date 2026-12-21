import pytest

from pystagram.components.audio import AudioType
from pystagram.components.breakdown import Breakdown
from pystagram.components.metric_type import MetricType
from pystagram.components.metrics import InsightMetrics, ReelMetrics, StoryMetrics
from pystagram.components.periods import Periods
from pystagram.components.tags import ProductTag
from pystagram.components.timeframe import Timeframe
from pystagram.helpers.errors import (
    PystagramApiEndpointError,
    PystagramApiNotSupportedError,
    PystagramLoginNotSupportedError,
)

TAG = ProductTag("p", 0.5, 0.8)

# Call, HTTP method, path, parameters (without the access token).
CALLS = [
    (lambda g: g.media.get("9"), "GET", "/9", {}),
    (lambda g: g.media.update("9", comment_enabled=False), "POST", "/9", {"comment_enabled": "false"}),
    (lambda g: g.media.children.get("9", fields=["id"]), "GET", "/9/children", {"fields": "id"}),
    (lambda g: g.media.comments.get("9", fields=["from"], limit=5, after="A"), "GET", "/9/comments", {"fields": "from", "limit": "5", "after": "A"}),
    (lambda g: g.media.comments.create("9", "hi"), "POST", "/9/comments", {"message": "hi"}),
    (lambda g: g.media.insights.get("9", [ReelMetrics.VIEWS, "reach"]), "GET", "/9/insights", {"metric": "views,reach"}),
    (lambda g: g.media.insights.get("9", [StoryMetrics.NAVIGATION], Breakdown.STORY_NAVIGATION_ACTION_TYPE), "GET", "/9/insights", {"metric": "navigation", "breakdown": "story_navigation_action_type"}),
    (lambda g: g.comment.get("8"), "GET", "/8", {}),
    (lambda g: g.comment.delete("8"), "DELETE", "/8", {}),
    (lambda g: g.comment.replies.get("8", limit=2), "GET", "/8/replies", {"limit": "2"}),
    (lambda g: g.comment.replies.create("8", "yo"), "POST", "/8/replies", {"message": "yo"}),
    (lambda g: g.container.get("7", fields=["status"]), "GET", "/7", {"fields": "status"}),
    (lambda g: g.user.get(fields=["biography"]), "GET", "/42", {"fields": "biography"}),
    (lambda g: g.user.media.get(fields=["id"]), "GET", "/42/media", {"limit": "25", "fields": "id"}),
    (lambda g: g.user.media_publish.create("7"), "POST", "/42/media_publish", {"creation_id": "7"}),
    (lambda g: g.user.stories.get(fields=["id"]), "GET", "/42/stories", {"fields": "id"}),
    (lambda g: g.user.live_media.get(), "GET", "/42/live_media", {}),
    (lambda g: g.user.tags.get(limit=3), "GET", "/42/tags", {"limit": "3"}),
    (lambda g: g.user.content_publishing_limit.get(), "GET", "/42/content_publishing_limit", {}),
    (lambda g: g.user.mentioned_media.get("9", ["caption"]), "GET", "/42", {"fields": "mentioned_media.media_id(9){caption}"}),
    (lambda g: g.user.mentioned_media.get("9"), "GET", "/42", {"fields": "mentioned_media.media_id(9)"}),
    (lambda g: g.user.mentioned_comment.get("8", ["text"]), "GET", "/42", {"fields": "mentioned_comment.comment_id(8){text}"}),
    (lambda g: g.user.mentions.create("9", "hey"), "POST", "/42/mentions", {"media_id": "9", "message": "hey"}),
    (
        lambda g: g.user.insights.get(
            [InsightMetrics.FOLLOWER_DEMOGRAPHICS], Periods.LIFETIME, metric_type=MetricType.TOTAL_VALUE,
            breakdown=[Breakdown.AGE, Breakdown.GENDER], timeframe=Timeframe.THIS_MONTH,
        ),
        "GET", "/42/insights",
        {"metric": "follower_demographics", "period": "lifetime", "metric_type": "total_value", "breakdown": "age,gender", "timeframe": "this_month"},
    ),
    (lambda g: g.user.insights.get(["reach"], Periods.DAY, breakdown=Breakdown.FOLLOW_TYPE), "GET", "/42/insights", {"metric": "reach", "period": "day", "breakdown": "follow_type"}),
]

FACEBOOK_LOGIN_CALLS = [
    (lambda g: g.media.delete("9"), "DELETE", "/9", {}),
    (lambda g: g.media.collaborators.get("9"), "GET", "/9/collaborators", {}),
    (lambda g: g.media.poll_attachment.get("9"), "GET", "/9/poll_attachment", {}),
    (lambda g: g.media.prompt_response.get("9", limit=2), "GET", "/9/prompt_response", {"limit": "2"}),
    (lambda g: g.media.product_tags.get("9"), "GET", "/9/product_tags", {}),
    (lambda g: g.media.product_tags.create("9", [TAG]), "POST", "/9/product_tags", {"updated_tags": '[{"product_id":"p","x":0.5,"y":0.8}]'}),
    (lambda g: g.media.product_tags.delete("9", [TAG]), "DELETE", "/9/product_tags", {"deleted_tags": '[{"product_id":"p","x":0.5,"y":0.8}]'}),
    (lambda g: g.me.accounts.get(), "GET", "/me/accounts", {}),
    (lambda g: g.me.assigned_instagram_accounts.get(), "GET", "/me/assigned_instagram_accounts", {}),
    (lambda g: g.user.likes.create(media_id="9"), "POST", "/42/likes", {"media_id": "9"}),
    (lambda g: g.user.likes.delete(comment_id="8"), "DELETE", "/42/likes", {"comment_id": "8"}),
    (lambda g: g.user.collaboration_invites.get(), "GET", "/42/collaboration_invites", {}),
    (lambda g: g.user.collaboration_invites.create("9", accept=False), "POST", "/42/collaboration_invites", {"media_id": "9", "accept": "false"}),
    (lambda g: g.user.collaborative_media.get(), "GET", "/42/collaborative_media", {}),
    (lambda g: g.user.collaborative_media_comments.get("9", parent_comment_id="8"), "GET", "/42/collaborative_media_comments", {"media_id": "9", "parent_comment_id": "8"}),
    (lambda g: g.user.business_discovery.get("@meta", ["id"]), "GET", "/42", {"fields": "business_discovery.username(meta){id}"}),
    (lambda g: g.user.available_catalogs.get(), "GET", "/42/available_catalogs", {}),
    (lambda g: g.user.catalog_product_search.get("c", "gum"), "GET", "/42/catalog_product_search", {"catalog_id": "c", "q": "gum"}),
    (lambda g: g.user.product_appeal.get("p"), "GET", "/42/product_appeal", {"product_id": "p"}),
    (lambda g: g.user.recently_searched_hashtags.get(), "GET", "/42/recently_searched_hashtags", {}),
    (lambda g: g.hashtag.get("h"), "GET", "/h", {}),
    (lambda g: g.hashtag.top_media.get("h", limit=1), "GET", "/h/top_media", {"user_id": "42", "limit": "1"}),
    (lambda g: g.hashtag.recent_media.get("h"), "GET", "/h/recent_media", {"user_id": "42"}),
    (lambda g: g.hashtag_search.get("#cat"), "GET", "/ig_hashtag_search", {"q": "cat", "user_id": "42"}),
    (lambda g: g.ig_audio.search(AudioType.MUSIC, "love"), "GET", "/ig_audio", {"audio_type": "music", "search_query": "love", "user_id": "42"}),
    (lambda g: g.ig_audio.get("a"), "GET", "/a", {"user_id": "42"}),
]


def check(api, host, method, path, params):
    sent_method, url, query, body = api.last()
    assert (sent_method, url) == (method, f"https://{host}/v27.0{path}")
    sent, unused = (body, query) if method == "POST" else (query, body)
    assert sent == {**params, "access_token": "token"}
    assert unused == {}


@pytest.mark.parametrize(("call", "method", "path", "params"), CALLS + FACEBOOK_LOGIN_CALLS)
def test_graph_api(api, graph, call, method, path, params):
    call(graph)
    check(api, "graph.facebook.com", method, path, params)


@pytest.mark.parametrize(("call", "method", "path", "params"), CALLS)
def test_instagram_login(api, instagram, call, method, path, params):
    call(instagram)
    check(api, "graph.instagram.com", method, path, params)


@pytest.mark.parametrize("call", [call for call, *_ in FACEBOOK_LOGIN_CALLS])
def test_not_available_with_instagram_login(api, instagram, call):
    with pytest.raises(PystagramLoginNotSupportedError, match="Instagram Login") as caught:
        call(instagram)
    assert isinstance(caught.value, PystagramApiNotSupportedError)
    assert api.sent == []


@pytest.mark.parametrize("ids", [{}, {"media_id": "9", "comment_id": "8"}])
def test_likes_require_exactly_one_target(graph, ids):
    with pytest.raises(ValueError):
        graph.user.likes.create(**ids)
    with pytest.raises(ValueError):
        graph.user.likes.delete(**ids)


def test_unsupported_operations(graph):
    for call in (graph.user.media.delete, graph.user.stories.delete, graph.media.create, graph.container.create):
        with pytest.raises(PystagramApiEndpointError):
            call()
