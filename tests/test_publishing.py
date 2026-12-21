import json
from io import BytesIO

import pytest

from pystagram.components.audio import AudioConfiguration
from pystagram.components.containers import (
    CarouselContainer,
    ImageContainer,
    ReelContainer,
    StoryContainer,
    VideoContainer,
)
from pystagram.components.graduation_strategy import GraduationStrategy
from pystagram.components.poll import PollAttachment
from pystagram.components.tags import ProductTag, UserTag
from pystagram.helpers.errors import (
    PystagramApiNotSupportedError,
    PystagramApiTimeoutError,
    PystagramPublishingError,
)


def create(api, graph, container):
    graph.user.media.create(container)
    method, url, query, body = api.last()
    assert (method, url, query) == ("POST", "https://graph.facebook.com/v27.0/42/media", {})
    assert body.pop("access_token") == "token"
    return body


def test_image(api, graph):
    body = create(api, graph, ImageContainer(
        "https://i", caption="hi", alt_text="alt", collaborators=["a", "b"], is_ai_generated=True,
        user_tags=[UserTag("me", 0.5, 0.25)], product_tags=[ProductTag("p", 0, 1)],
    ))
    assert "media_type" not in body
    assert json.loads(body["user_tags"]) == [{"username": "me", "x": 0.5, "y": 0.25}]
    assert json.loads(body["product_tags"]) == [{"product_id": "p", "x": 0, "y": 1}]
    assert json.loads(body["collaborators"]) == ["a", "b"]
    assert (body["is_ai_generated"], body["alt_text"]) == ("true", "alt")


def test_carousel(api, graph):
    assert create(api, graph, ImageContainer("https://i", is_carousel_item=True)) == {
        "image_url": "https://i", "is_carousel_item": "true",
    }
    assert create(api, graph, VideoContainer("https://v")) == {
        "media_type": "VIDEO", "video_url": "https://v", "is_carousel_item": "true",
    }
    assert create(api, graph, CarouselContainer(["1", "2"], caption="hi")) == {
        "media_type": "CAROUSEL", "children": "1,2", "caption": "hi",
    }


def test_carousel_rejects_containers():
    with pytest.raises(TypeError):
        CarouselContainer([ImageContainer("https://i")])  # ty: ignore[invalid-argument-type]


def test_reel(api, graph):
    body = create(api, graph, ReelContainer(
        "https://v", user_tags=[UserTag("me")], graduation_strategy=GraduationStrategy.MANUAL,
        audio_configuration=AudioConfiguration("a", audio_volume=80, video_volume=50),
    ))
    assert (body["media_type"], body["share_to_feed"]) == ("REELS", "true")
    assert json.loads(body["user_tags"]) == [{"username": "me"}]
    assert json.loads(body["trial_params"]) == {"graduation_strategy": "MANUAL"}
    assert json.loads(body["audio_configuration"]) == {"audio_id": "a", "audio_volume": 80, "video_volume": 50}


def test_story(api, graph):
    assert create(api, graph, StoryContainer(image_url="https://i")) == {"media_type": "STORIES", "image_url": "https://i"}
    assert create(api, graph, StoryContainer(video_url="https://v")) == {"media_type": "STORIES", "video_url": "https://v"}


def test_poll(api, graph):
    body = create(api, graph, ImageContainer("https://i", caption="?", poll_attachment=PollAttachment(["yes", "no"])))
    assert json.loads(body["poll_attachment"]) == {"option_a": "yes", "option_b": "no"}


@pytest.mark.parametrize("build", [
    lambda: ReelContainer(),
    lambda: ReelContainer("https://v", resumable=True),
    lambda: ReelContainer(resumable=True, audio_configuration=AudioConfiguration("a")),
    lambda: StoryContainer(),
    lambda: StoryContainer("https://i", "https://v"),
    lambda: StoryContainer("https://i", resumable=True),
    lambda: PollAttachment(["alone"]),
    lambda: ImageContainer("https://i", poll_attachment=PollAttachment(["yes", "no"])),
    lambda: ImageContainer("https://i", caption="?", is_comment_prompt_used=True, poll_attachment=PollAttachment(["yes", "no"])),
    lambda: ImageContainer("https://i", caption="?", is_poll_duration_extended=True),
])
def test_invalid_containers(build):
    with pytest.raises(ValueError):
        build()


def test_upload(api, graph, tmp_path):
    video = tmp_path / "video.mp4"
    video.write_bytes(b"0123456789")
    assert create(api, graph, ReelContainer(resumable=True))["upload_type"] == "resumable"

    graph.container.upload("7", video)
    sent = api.sent[-1]
    assert (sent.method, sent.url) == ("POST", "https://rupload.facebook.com/ig-api-upload/v27.0/7")
    assert sent.headers["Authorization"] == "OAuth token"
    assert (sent.headers["offset"], sent.headers["file_size"], sent.headers["Content-Length"]) == ("0", "10", "10")
    assert api.bodies == [b"0123456789"]


def test_resume_upload(api, graph, tmp_path):
    video = tmp_path / "video.mp4"
    video.write_bytes(b"0123456789")
    api.reply({"video_status": {"uploading_phase": {"status": "in_progress", "bytes_transferred": 4}}})
    graph.container.resume_upload("7", video)
    headers = api.sent[-1].headers
    assert (headers["offset"], headers["file_size"], headers["Content-Length"]) == ("4", "10", "6")
    assert api.bodies == [b"456789"]


def test_resume_complete_upload(api, graph, tmp_path):
    video = tmp_path / "video.mp4"
    video.write_bytes(b"0123456789")
    status = {"video_status": {"uploading_phase": {"status": "complete", "bytes_transferred": 10}}}
    for source in (video, BytesIO(b"0123456789")):
        api.reply(status)
        assert graph.container.resume_upload("7", source).data == status
    assert [sent.method for sent in api.sent] == ["GET", "GET"]


def test_upload_not_available_with_instagram_login(api, instagram):
    with pytest.raises(PystagramApiNotSupportedError):
        instagram.container.upload("7", "video.mp4")
    assert api.sent == []


def test_wait_until_ready(api, graph):
    api.reply({"status_code": "IN_PROGRESS"})
    api.reply({"status_code": "FINISHED"})
    assert graph.container.wait_until_ready("7", interval=0).data["status_code"] == "FINISHED"
    api.reply({"status_code": "ERROR", "status": "Error: bad codec"})
    with pytest.raises(PystagramPublishingError, match="bad codec"):
        graph.container.wait_until_ready("7")
    api.reply({"status_code": "IN_PROGRESS"})
    with pytest.raises(PystagramApiTimeoutError):
        graph.container.wait_until_ready("7", timeout=0)
