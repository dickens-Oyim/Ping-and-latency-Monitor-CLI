import os
import sys
from types import SimpleNamespace

import requests

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.ping_tool import get_host_location


def test_get_host_location_uses_requested_ip(monkeypatch):
    requested_urls = []

    def fake_get(url, timeout):
        requested_urls.append(url)
        assert timeout == 5
        return SimpleNamespace(
            status_code=200,
            json=lambda: {"city": "Nairobi", "country": "KE"},
        )

    monkeypatch.setattr("utils.ping_tool.requests.get", fake_get)

    assert get_host_location("8.8.8.8") == "Nairobi, KE"
    assert requested_urls == ["https://ipinfo.io/8.8.8.8/json"]


def test_get_host_location_returns_not_found_for_api_error(monkeypatch):
    monkeypatch.setattr(
        "utils.ping_tool.requests.get",
        lambda url, timeout: SimpleNamespace(status_code=404),
    )

    assert get_host_location("203.0.113.1") == "Location not found"


def test_get_host_location_returns_not_found_for_request_failure(monkeypatch):
    def fake_get(url, timeout):
        raise requests.ConnectionError("network unavailable")

    monkeypatch.setattr("utils.ping_tool.requests.get", fake_get)

    assert get_host_location("203.0.113.1") == "Location not found"
