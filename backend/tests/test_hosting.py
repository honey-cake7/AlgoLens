"""Hosted build (decision 030): the API also serves the built frontend."""

import pytest
from fastapi.testclient import TestClient

from app.core.config import get_frontend_dist
from app.main import create_app


@pytest.fixture
def dist(tmp_path):
    folder = tmp_path / "dist"
    (folder / "assets").mkdir(parents=True)
    (folder / "index.html").write_text("<!doctype html><title>AlgoLens test page</title>", encoding="utf-8")
    (folder / "assets" / "index-abc123.js").write_text("console.log('asset')", encoding="utf-8")
    (folder / "theme-init.js").write_text("// theme", encoding="utf-8")
    return folder


@pytest.fixture
def hosted(dist, monkeypatch):
    monkeypatch.setenv("FRONTEND_DIST", str(dist))
    with TestClient(create_app()) as client:
        yield client


def test_page_and_assets_are_served_with_the_page_policy(hosted):
    page = hosted.get("/")
    assert page.status_code == 200 and "AlgoLens test page" in page.text
    policy = page.headers["content-security-policy"]
    assert "script-src 'self';" in policy and "connect-src 'self';" in policy and "font-src 'self' data:;" in policy
    assert "frame-ancestors https://huggingface.co" in policy and "'unsafe-eval'" not in policy
    assert "x-frame-options" not in page.headers and page.headers["cache-control"] == "no-cache"
    asset = hosted.get("/assets/index-abc123.js")
    assert asset.status_code == 200 and "immutable" in asset.headers["cache-control"]
    assert hosted.get("/theme-init.js").headers["cache-control"] == "no-cache"


def test_api_keeps_strict_headers_when_pages_are_served(hosted):
    response = hosted.get("/api/v1/health")
    assert response.status_code == 200
    assert response.headers["content-security-policy"] == "default-src 'none'; frame-ancestors 'none'"
    assert response.headers["x-frame-options"] == "DENY" and response.headers["cache-control"] == "no-store"


def test_unknown_api_paths_stay_json_not_the_page(hosted):
    for method in ("get", "post"):
        response = getattr(hosted, method)("/api/v1/nope")
        assert response.status_code == 404 and response.json()["detail"]["code"] == "not_found"
        assert "AlgoLens test page" not in response.text


def test_missing_files_are_404s_that_are_not_cached_for_good(hosted):
    assert hosted.get("/missing.js").status_code == 404
    missing = hosted.get("/assets/index-gone999.js")
    assert missing.status_code == 404 and missing.headers["cache-control"] == "no-cache"


def test_similar_search_still_works_beside_the_page(hosted):
    response = hosted.post("/api/v1/similar", json={"statement": "Find inclusive interval sums for many queries on a fixed signed array."})
    assert response.status_code == 200 and response.json()["matches"]


@pytest.mark.parametrize("value", ["", "   "])
def test_nothing_is_served_by_default(value, monkeypatch):
    monkeypatch.setenv("FRONTEND_DIST", value)
    assert get_frontend_dist() is None
    with TestClient(create_app()) as client:
        response = client.get("/")
    assert response.status_code == 404
    assert response.headers["content-security-policy"] == "default-src 'none'; frame-ancestors 'none'"


def test_folder_without_index_is_ignored(tmp_path, monkeypatch):
    monkeypatch.setenv("FRONTEND_DIST", str(tmp_path / "absent"))
    assert get_frontend_dist() is None
    (tmp_path / "empty").mkdir()
    monkeypatch.setenv("FRONTEND_DIST", str(tmp_path / "empty"))
    assert get_frontend_dist() is None
