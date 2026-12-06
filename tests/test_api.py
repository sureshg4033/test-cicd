from unittest.mock import patch

import requests
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


class FakeResponse:
    """Pretends to be GitHub's reply so tests don't need the internet."""

    def __init__(self, status_code, data=None):
        self.status_code = status_code
        self.data = data or []

    def json(self):
        return self.data


GIST = {"id": "abc", "description": "Hello", "html_url": "https://gist.github.com/octocat/abc"}


@patch("app.github.requests.get", return_value=FakeResponse(200, [GIST]))
def test_returns_gists_for_octocat(mock_get):
    response = client.get("/octocat")
    assert response.status_code == 200
    assert response.json() == {
        "user": "octocat",
        "gists": [{"id": "abc", "description": "Hello", "url": "https://gist.github.com/octocat/abc"}],
    }


@patch("app.github.requests.get", return_value=FakeResponse(200, [{"id": "x", "description": None, "html_url": "u"}]))
def test_missing_description_gets_default(mock_get):
    gists = client.get("/octocat").json()["gists"]
    assert gists[0]["description"] == "No description"


@patch("app.github.requests.get", return_value=FakeResponse(200, []))
def test_user_with_no_gists(mock_get):
    response = client.get("/octocat")
    assert response.status_code == 200
    assert response.json()["gists"] == []


@patch("app.github.requests.get", return_value=FakeResponse(404))
def test_unknown_user_returns_404(mock_get):
    assert client.get("/nobody").status_code == 404


@patch("app.github.requests.get", return_value=FakeResponse(500))
def test_github_error_returns_502(mock_get):
    assert client.get("/octocat").status_code == 502


@patch("app.github.requests.get", side_effect=requests.ConnectionError)
def test_github_unreachable_returns_502(mock_get):
    assert client.get("/octocat").status_code == 502


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}