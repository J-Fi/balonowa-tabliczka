import pytest
from fastapi.testclient import TestClient

from app import main


@pytest.fixture
def client():
    return TestClient(main.app)


def test_index_serves_game(client):
    res = client.get("/")
    assert res.status_code == 200
    assert res.headers["content-type"].startswith("text/html")
    assert "bt_v1" in res.text


def test_index_has_security_and_cache_headers(client):
    res = client.get("/")
    assert res.headers["x-content-type-options"] == "nosniff"
    assert res.headers["x-frame-options"] == "DENY"
    assert res.headers["cache-control"] == "no-cache"


def test_index_is_gzipped(client):
    res = client.get("/", headers={"Accept-Encoding": "gzip"})
    assert res.headers.get("content-encoding") == "gzip"


def test_health_ok(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok", "index": True}


def test_missing_index_returns_503(client, monkeypatch, tmp_path):
    monkeypatch.setattr(main, "INDEX_FILE", tmp_path / "none.html")
    res = client.get("/")
    assert res.status_code == 503
    assert client.get("/health").json()["index"] is False


def test_unknown_path_returns_404(client):
    assert client.get("/nie-ma").status_code == 404


def test_api_docs_disabled(client):
    assert client.get("/docs").status_code == 404
    assert client.get("/openapi.json").status_code == 404


def test_post_not_allowed(client):
    assert client.post("/").status_code == 405


def test_unhandled_error_returns_500(monkeypatch):
    def boom():
        raise RuntimeError("x")

    main.app.add_api_route("/__boom", boom)
    res = TestClient(main.app, raise_server_exceptions=False).get("/__boom")
    assert res.status_code == 500
    assert res.headers["x-frame-options"] == "DENY"
