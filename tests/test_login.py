from urllib.parse import parse_qs, urlsplit

import pytest

from pystagram import (
    AccessTokenFlow,
    ApiHost,
    FacebookLoginFlow,
    InstagramLoginFlow,
    PystagramClient,
    PystagramGraphApi,
    UnifiedLoginFlow,
)
from pystagram.components.scopes import Scopes
from pystagram.flows import OAuthFlow, RefreshableFlow
from pystagram.helpers.errors import (
    PystagramApiError,
    PystagramApiNotSupportedError,
    PystagramApiRequestError,
    PystagramAuthenticationRequiredError,
    PystagramOAuthError,
    PystagramPermissionError,
)

CALLBACK = "https://example.com/cb"
FACEBOOK = FacebookLoginFlow(1, "secret")
UNIFIED = UnifiedLoginFlow(1, "secret", config_id=2)
INSTAGRAM = InstagramLoginFlow(1, "secret")
NO_PAGES = {"error": {"code": 200, "message": "no pages permission"}}
CREDENTIALS = {"client_id": "1", "client_secret": "secret"}


@pytest.mark.parametrize(
    ("url", "page", "params"),
    [
        (
            FACEBOOK.authorization_url(CALLBACK, [Scopes.INSTAGRAM_BASIC, "pages_show_list"], state="s"),
            "https://www.facebook.com/dialog/oauth",
            {"scope": "instagram_basic,pages_show_list", "state": "s"},
        ),
        (
            UNIFIED.authorization_url(CALLBACK, state="s", prompt="login"),
            "https://www.facebook.com/dialog/oauth",
            {"config_id": "2", "state": "s", "prompt": "login"},
        ),
        (
            INSTAGRAM.authorization_url(CALLBACK, force_reauth=True),
            "https://www.instagram.com/oauth/authorize",
            {"scope": "instagram_business_basic", "force_reauth": "true"},
        ),
    ],
)
def test_authorization_url(url, page, params):
    parts = urlsplit(url)
    assert f"{parts.scheme}://{parts.netloc}{parts.path}" == page
    assert {key: value for key, (value,) in parse_qs(parts.query).items()} == {
        "client_id": "1", "redirect_uri": CALLBACK, "response_type": "code", **params,
    }


def test_facebook_authenticate(api):
    client = PystagramClient(flow=FACEBOOK, user_id="previous")
    api.reply({"access_token": "short"})
    api.reply({"access_token": "long", "expires_in": 5184000})
    token = client.authenticate("code", CALLBACK)
    assert (token.access_token, token.expires_in) == ("long", 5184000)
    assert "long" not in repr(token)
    first, second = (dict(parse_qs(urlsplit(sent.url).query)) for sent in api.sent)
    assert first == {**{k: [v] for k, v in CREDENTIALS.items()}, "redirect_uri": [CALLBACK], "code": ["code"]}
    assert (second["grant_type"], second["fb_exchange_token"]) == (["fb_exchange_token"], ["short"])
    # The account of the previous user is forgotten
    api.reply({"data": [{"instagram_business_account": {"id": "42"}}]})
    assert client.user_id == "42"
    assert api.last()[2]["access_token"] == "long"


def test_unified_authenticate(api):
    client = PystagramClient(flow=UNIFIED)
    api.reply({"access_token": "long"})
    assert client.authenticate("code", CALLBACK).expires_in is None
    assert api.last() == (
        "GET", "https://graph.facebook.com/v27.0/oauth/access_token",
        {**CREDENTIALS, "redirect_uri": CALLBACK, "code": "code"}, {},
    )
    assert len(api.sent) == 1
    api.reply({"data": [{"id": "43"}]})
    assert client.user_id == "43"
    assert api.last()[1].endswith("/me/assigned_instagram_accounts")


@pytest.mark.parametrize("payload", [{"access_token": "short"}, {"data": [{"access_token": "short"}]}])
def test_instagram_authenticate(api, payload):
    client = PystagramClient(flow=INSTAGRAM)
    api.reply(payload)
    api.reply({"access_token": "long", "expires_in": 5184000})
    assert client.authenticate("code#_", CALLBACK).access_token == "long"
    assert api.sent[0].url == "https://api.instagram.com/oauth/access_token"
    assert {key: value for key, (value,) in parse_qs(api.sent[0].body).items()} == {
        **CREDENTIALS, "grant_type": "authorization_code", "redirect_uri": CALLBACK, "code": "code",
    }
    assert api.last()[1:3] == ("https://graph.instagram.com/access_token", {
        "grant_type": "ig_exchange_token", "client_secret": "secret", "access_token": "short",
    })


@pytest.mark.parametrize("flow", [FACEBOOK, INSTAGRAM])
def test_authenticate_retries_the_long_lived_token(api, monkeypatch, flow):
    monkeypatch.setattr("pystagram.flows.exchange.RETRY_DELAY", 0)
    client = PystagramClient(flow=flow)
    api.reply({"access_token": "short"})
    api.reply({"error": {"code": 2, "is_transient": True}}, status=400)
    api.reply(b"<html>", status=502)
    api.reply({"access_token": "long"})
    assert client.authenticate("code", CALLBACK).access_token == "long"
    assert len(api.sent) == 4
    # Gives up after three attempts
    api.reply({"access_token": "short"})
    for _ in range(3):
        api.reply({"error": {"code": 1}}, status=500)
    with pytest.raises(PystagramApiRequestError):
        client.authenticate("code", CALLBACK)
    assert len(api.sent) == 8
    # Other errors are not retried
    api.reply({"access_token": "short"})
    api.reply({"error": {"code": 190}}, status=400)
    with pytest.raises(PystagramOAuthError):
        client.authenticate("code", CALLBACK)
    assert len(api.sent) == 10


def test_instagram_refresh_token(api, instagram):
    api.reply({"access_token": "new", "expires_in": 5184000})
    assert instagram.refresh_token().access_token == "new"
    assert api.last()[1:3] == ("https://graph.instagram.com/refresh_access_token", {
        "grant_type": "ig_refresh_token", "access_token": "token",
    })
    instagram.media.get("9")
    assert api.last()[2]["access_token"] == "new"


def test_refresh_requires_a_token(api):
    with pytest.raises(PystagramAuthenticationRequiredError):
        PystagramClient(flow=INSTAGRAM).refresh_token()
    assert api.sent == []


def test_flow_is_shared_without_sharing_tokens(api):
    first, second = PystagramClient(flow=INSTAGRAM), PystagramClient(flow=INSTAGRAM)
    api.reply({"access_token": "short"})
    api.reply({"access_token": "long"})
    first.authenticate("code", CALLBACK)
    with pytest.raises(PystagramAuthenticationRequiredError):
        second.media.get("9")


def test_flow_capabilities(api, graph):
    provided = AccessTokenFlow("token", ApiHost.FACEBOOK)
    assert [isinstance(flow, OAuthFlow) for flow in (FACEBOOK, UNIFIED, INSTAGRAM, provided)] == [True, True, True, False]
    assert [isinstance(flow, RefreshableFlow) for flow in (FACEBOOK, UNIFIED, INSTAGRAM, provided)] == [False, False, True, False]
    with pytest.raises(PystagramApiNotSupportedError, match="AccessTokenFlow"):
        PystagramClient(flow=provided).authenticate("code", CALLBACK)
    with pytest.raises(PystagramApiNotSupportedError, match="FacebookLoginFlow"):
        graph.refresh_token()
    assert api.sent == []


@pytest.mark.parametrize(
    ("host", "domain"),
    [
        (ApiHost.FACEBOOK, "graph.facebook.com"),
        (ApiHost.UNIFIED, "graph.facebook.com"),
        (ApiHost.INSTAGRAM, "graph.instagram.com"),
    ],
)
def test_access_token_flow(api, host, domain):
    PystagramClient(flow=AccessTokenFlow("token", host)).media.get("9")
    assert api.last()[1:3] == (f"https://{domain}/v27.0/9", {"access_token": "token"})


def test_access_token_flow_rejects_empty_token():
    with pytest.raises(ValueError):
        AccessTokenFlow("", ApiHost.FACEBOOK)


@pytest.mark.parametrize("payload", [{"data": [{"user_id": "42"}]}, {"user_id": "42", "id": "1"}])
@pytest.mark.parametrize("flow", [INSTAGRAM, AccessTokenFlow("token", ApiHost.INSTAGRAM)])
def test_instagram_user_id(api, flow, payload):
    api.reply(payload)
    client = PystagramClient(flow=flow, access_token="token")
    assert (client.user_id, client.user_id) == ("42", "42")
    assert api.last()[1:3] == ("https://graph.instagram.com/v27.0/me", {"fields": "user_id", "access_token": "token"})
    assert len(api.sent) == 1


def test_facebook_user_id_skips_pages_without_instagram(api):
    client = PystagramClient(flow=FACEBOOK, access_token="token")
    api.reply({"data": [{"id": "page1"}, {"id": "page2", "instagram_business_account": {"id": "42"}}]})
    assert (client.user_id, client.user_id) == ("42", "42")
    assert len(api.sent) == 1


@pytest.mark.parametrize(("payload", "status"), [(NO_PAGES, 403), ({"data": []}, 200)])
def test_access_token_flow_finds_assigned_account(api, payload, status):
    api.reply(payload, status=status)
    api.reply({"data": [{"id": "43"}]})
    assert PystagramClient(flow=AccessTokenFlow("token", ApiHost.FACEBOOK)).user_id == "43"


def test_access_token_flow_reports_the_relevant_error(api):
    client = PystagramClient(flow=AccessTokenFlow("token", ApiHost.FACEBOOK))
    rejected = {"error": {"code": 100, "message": "nonexisting field (assigned_instagram_accounts)"}}
    api.reply(NO_PAGES, status=403)
    api.reply(rejected, status=400)
    with pytest.raises(PystagramPermissionError, match="no pages permission"):
        client.user_id
    api.reply({"data": []})
    api.reply(rejected, status=400)
    with pytest.raises(PystagramApiError, match="No Instagram professional account"):
        client.user_id
    # A temporary failure says nothing about the accounts of the user
    api.reply(NO_PAGES, status=403)
    api.reply({"error": {"code": 2, "message": "try again", "is_transient": True}}, status=500)
    with pytest.raises(PystagramApiRequestError, match="try again"):
        client.user_id


def test_facebook_user_id_reports_missing_permission(api):
    api.reply(NO_PAGES, status=403)
    with pytest.raises(PystagramPermissionError):
        PystagramClient(flow=FACEBOOK, access_token="token").user_id


@pytest.mark.parametrize("flow", [FACEBOOK, UNIFIED, INSTAGRAM])
def test_user_id_not_found(api, flow):
    api.reply({"data": []})
    with pytest.raises(PystagramApiError, match="No Instagram professional account"):
        PystagramClient(flow=flow, access_token="token").user_id


def test_deprecated_graph_api_client(api):
    with pytest.warns(DeprecationWarning, match="PystagramClient"):
        client = PystagramGraphApi(1, "secret", "token", api_version="v26.0")
    assert isinstance(client.flow, FacebookLoginFlow)
    client.oauth.access_token.get()
    assert api.last()[1:3] == ("https://graph.facebook.com/v26.0/oauth/access_token", {
        **CREDENTIALS, "grant_type": "fb_exchange_token", "fb_exchange_token": "token",
    })
    client.media.get("9")
    assert api.last()[1] == "https://graph.facebook.com/v26.0/9"
