import pickle
import traceback
from io import BytesIO

import pytest
import requests

from pystagram import FacebookLoginFlow, PystagramClient
from pystagram.components.scopes import Scopes
from pystagram.helpers.errors import (
    PystagramApiError,
    PystagramApiRequestError,
    PystagramApiTimeoutError,
    PystagramAuthenticationRequiredError,
    PystagramLoginNotSupportedError,
    PystagramOAuthError,
    PystagramPermissionError,
    PystagramPublishingError,
    PystagramRateLimitError,
)
from pystagram.helpers.formatters import encode_params, format_values


def test_encode_params():
    assert encode_params({"a": [{"x": 0.5}], "b": True, "c": False, "d": None, "e": "é", "f": 0}) == {
        "a": '[{"x":0.5}]', "b": "true", "c": "false", "e": "é", "f": 0,
    }


def test_get_sends_params_in_query(api, graph):
    graph.media.get("9", fields=["id", "caption"])
    assert api.last() == (
        "GET", "https://graph.facebook.com/v27.0/9", {"fields": "id,caption", "access_token": "token"}, {},
    )
    assert api.timeouts == [30.0]


def test_post_sends_params_in_body(api, graph):
    graph.comment.update("9", hide=True)
    assert api.last() == ("POST", "https://graph.facebook.com/v27.0/9", {}, {"hide": "true", "access_token": "token"})


@pytest.mark.parametrize(
    ("error", "expected"),
    [
        ({"code": 190}, PystagramOAuthError),
        ({"code": 10}, PystagramPermissionError),
        ({"code": 200}, PystagramPermissionError),
        ({"code": 4}, PystagramRateLimitError),
        ({"code": 613}, PystagramRateLimitError),
        ({"code": -1, "error_subcode": 2207086}, PystagramApiRequestError),
        ({"code": 100, "type": "OAuthException"}, PystagramApiRequestError),
    ],
)
def test_api_errors(api, graph, error, expected):
    api.reply({"error": {"message": "nope", "fbtrace_id": "trace", **error}}, status=400)
    with pytest.raises(PystagramApiRequestError) as caught:
        graph.media.get("9")
    assert type(caught.value) is expected
    assert isinstance(caught.value, (PystagramApiError, requests.HTTPError))
    assert caught.value.code == error["code"]
    assert caught.value.error_subcode == error.get("error_subcode")
    assert caught.value.fbtrace_id == "trace"
    assert caught.value.response.status_code == 400


@pytest.mark.parametrize("error", [{"code": 4, "error_subcode": 2207051}, {"code": 9007, "error_subcode": 2207027}])
def test_publishing_errors(api, graph, error):
    api.reply({"error": error}, status=400)
    with pytest.raises(PystagramPublishingError):
        graph.user.media_publish.create("7")


def test_instagram_oauth_error(api, instagram):
    api.reply({"error_type": "OAuthException", "code": 400, "error_message": "used"}, status=400)
    with pytest.raises(PystagramOAuthError) as caught:
        instagram.authenticate("code", "https://example.com/")
    assert caught.value.message == "used"


def test_upload_error(api, graph, tmp_path):
    video = tmp_path / "video.mp4"
    video.write_bytes(b"video")
    api.reply({"debug_info": {"type": "ProcessingFailedError", "message": "failed"}}, status=400)
    with pytest.raises(PystagramApiRequestError) as caught:
        graph.container.upload("7", video)
    assert (caught.value.type, caught.value.message) == ("ProcessingFailedError", "failed")


def test_non_json_responses(api, graph):
    api.reply(b"<html>", status=502)
    with pytest.raises(PystagramApiRequestError) as caught:
        graph.media.get("9")
    assert caught.value.code == 502
    api.reply(b"<html>")
    with pytest.raises(PystagramApiError):
        graph.media.get("9")


@pytest.mark.parametrize(
    ("raised", "expected"),
    [(requests.ReadTimeout(), PystagramApiTimeoutError), (requests.ConnectionError(), PystagramApiError)],
)
def test_network_errors(monkeypatch, graph, raised, expected):
    def fail(**_):
        raise raised

    monkeypatch.setattr("pystagram.helpers.api_client.base_api_client.request", fail)
    with pytest.raises(expected):
        graph.media.get("9")


@pytest.mark.parametrize("error", [requests.ConnectionError, requests.ReadTimeout])
def test_network_errors_hide_secrets(monkeypatch, error):
    def fail(url, params, **_):
        raise error(f"Max retries exceeded with url: {url}?{params}")

    monkeypatch.setattr("pystagram.helpers.api_client.base_api_client.request", fail)
    # Variables, as the traceback shows the source of the calls
    secret, code = "s3cret", "c0de"
    client = PystagramClient(flow=FacebookLoginFlow(1, secret))
    with pytest.raises(PystagramApiError, match=error.__name__) as caught:
        client.authenticate(code, "https://example.com/cb")
    text = "".join(traceback.format_exception(caught.value))
    assert "/oauth/access_token" in text
    assert secret not in text and code not in text
    assert caught.value.__cause__ is None and caught.value.__context__ is None


@pytest.mark.parametrize(
    "error",
    [
        PystagramAuthenticationRequiredError(),
        PystagramLoginNotSupportedError("hashtag"),
        PystagramApiTimeoutError("late"),
        PystagramApiRequestError({"message": "bad", "code": 100}),
    ],
)
def test_errors_can_be_pickled(error):
    copy = pickle.loads(pickle.dumps(error))
    assert (type(copy), str(copy), vars(copy)) == (type(error), str(error), vars(error))


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ("instagram_basic", "instagram_basic"),
        (Scopes.INSTAGRAM_BASIC, "instagram_basic"),
        ([Scopes.INSTAGRAM_BASIC, "other"], "instagram_basic,other"),
    ],
)
def test_format_values(values, expected):
    assert format_values(values) == expected


def page(ids, after, last=False):
    paging = {"cursors": {"after": after}}
    if not last:
        paging["next"] = "https://next"
    return {"data": [{"id": i} for i in ids], "paging": paging}


def test_pagination_stops_on_last_page(api, graph):
    api.reply(page(["1", "2"], "A"))
    api.reply(page(["3"], "B", last=True))
    response = graph.user.media.get()
    assert [media["id"] for media in response.data["data"]] == ["1", "2", "3"]
    assert len(api.sent) == 2
    assert api.last()[2]["after"] == "A"


def test_pagination_max_pages(api, graph):
    graph.MAX_PAGES = 1
    api.reply(page(["1"], "A"))
    assert len(graph.user.media.get().data["data"]) == 1
    assert len(api.sent) == 1


def test_access_token_is_required(api):
    client = PystagramClient(flow=FacebookLoginFlow(1, "secret"), user_id="42")
    for call in (client.user.media.get, lambda: client.media.delete("9"), lambda: client.container.upload("7", BytesIO(b"video"))):
        with pytest.raises(PystagramAuthenticationRequiredError):
            call()
    assert api.sent == []
    client.media.get("9", access_token="other")
    assert api.last()[2]["access_token"] == "other"
