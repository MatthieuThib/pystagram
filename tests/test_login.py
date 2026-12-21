from urllib.parse import parse_qs, urlsplit

import pytest

from pystagram import PystagramInstagramApi
from pystagram.components.scopes import Scopes


def test_instagram_authorization_url(api, instagram):
    url = urlsplit(instagram.oauth.authorization_url(
        "https://example.com/cb", [Scopes.INSTAGRAM_BUSINESS_BASIC, Scopes.INSTAGRAM_BUSINESS_MANAGE_COMMENTS],
        state="s", force_reauth=True,
    ))
    assert f"{url.scheme}://{url.netloc}{url.path}" == "https://www.instagram.com/oauth/authorize"
    assert parse_qs(url.query) == {
        "client_id": ["1"], "redirect_uri": ["https://example.com/cb"], "response_type": ["code"],
        "scope": ["instagram_business_basic,instagram_business_manage_comments"], "state": ["s"], "force_reauth": ["true"],
    }
    assert api.sent == []


def test_instagram_tokens(api, instagram):
    instagram.oauth.create_token("code#_", "https://example.com/cb")
    assert api.last() == ("POST", "https://api.instagram.com/oauth/access_token", {}, {
        "client_id": "1", "client_secret": "secret", "grant_type": "authorization_code",
        "redirect_uri": "https://example.com/cb", "code": "code",
    })
    instagram.oauth.create_long_lived_token()
    assert api.last()[1:3] == ("https://graph.instagram.com/access_token", {
        "grant_type": "ig_exchange_token", "client_secret": "secret", "access_token": "token",
    })
    instagram.oauth.refresh_token()
    assert api.last()[1:3] == ("https://graph.instagram.com/refresh_access_token", {
        "grant_type": "ig_refresh_token", "access_token": "token",
    })


@pytest.mark.parametrize("payload", [{"access_token": "short"}, {"data": [{"access_token": "short"}]}])
def test_instagram_token_response(api, instagram, payload):
    api.reply(payload)
    assert instagram.oauth.create_token("code", "https://example.com/cb").data["access_token"] == "short"


@pytest.mark.parametrize("payload", [{"data": [{"user_id": "42"}]}, {"user_id": "42", "id": "1"}])
def test_instagram_user_id(api, payload):
    api.reply(payload)
    client = PystagramInstagramApi(1, "secret", "token")
    assert (client.user_id, client.user_id) == ("42", "42")
    assert api.last()[1:3] == ("https://graph.instagram.com/v27.0/me", {"fields": "user_id", "access_token": "token"})
    assert len(api.sent) == 1


def test_facebook_tokens(api, graph):
    graph.oauth.access_token.create("code")
    assert api.last()[1:3] == ("https://graph.facebook.com/v27.0/oauth/access_token", {
        "client_id": "1", "client_secret": "secret", "code": "code",
    })
    graph.oauth.access_token.get()
    assert api.last()[2]["fb_exchange_token"] == "token"
