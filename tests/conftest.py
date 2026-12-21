import json
from typing import Any
from urllib.parse import parse_qsl, urlsplit

import pytest
import requests

from pystagram import PystagramGraphApi, PystagramInstagramApi


class FakeApi:
    """ Replaces the network, keeping the requests exactly as they would be sent."""

    def __init__(self) -> None:
        self.sent: list[requests.PreparedRequest] = []
        self.timeouts: list[float | None] = []
        self.bodies: list[bytes] = []
        self._responses: list[tuple[int, Any]] = []

    def reply(self, payload: Any, status: int = 200) -> None:
        """ Queue a response, `{"id": "1"}` being the default one."""
        self._responses.append((status, payload))

    def request(self, method: str, url: str, timeout: float | None = None, **kwargs: Any) -> requests.Response:
        prepared = requests.Request(method=method, url=url, **kwargs).prepare()
        self.sent.append(prepared)
        self.timeouts.append(timeout)
        if hasattr(prepared.body, "read"):
            self.bodies.append(prepared.body.read())
        status, payload = self._responses.pop(0) if self._responses else (200, {"id": "1"})
        response = requests.Response()
        response.status_code = status
        response.url = prepared.url or ""
        response._content = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
        return response

    def last(self) -> tuple[str, str, dict[str, str], dict[str, str]]:
        """ Method, URL, query string and form body of the last request."""
        sent = self.sent[-1]
        url = urlsplit(str(sent.url))
        body = dict(parse_qsl(sent.body)) if isinstance(sent.body, str) else {}
        return str(sent.method), f"{url.scheme}://{url.netloc}{url.path}", dict(parse_qsl(url.query)), body


@pytest.fixture
def api(monkeypatch: pytest.MonkeyPatch) -> FakeApi:
    fake = FakeApi()
    monkeypatch.setattr("pystagram.helpers.api_client.base_api_client.request", fake.request)
    return fake


@pytest.fixture
def graph() -> PystagramGraphApi:
    return PystagramGraphApi(app_id=1, app_secret="secret", access_token="token", user_id="42")


@pytest.fixture
def instagram() -> PystagramInstagramApi:
    return PystagramInstagramApi(app_id=1, app_secret="secret", access_token="token", user_id="42")
