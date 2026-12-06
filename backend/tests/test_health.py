from fastapi.testclient import TestClient

from app.main import create_app


def test_health_contract():
    with TestClient(create_app()) as client:
        response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "algolens-api", "finetuned_available": False}


def test_health_reports_the_finetuned_model_only_when_files_and_library_exist(monkeypatch, tmp_path):
    from app.services import similar_problem_service
    folder = tmp_path / "ft"
    monkeypatch.setattr(similar_problem_service, "DEFAULT_FINETUNED_DIR", folder)
    found = {"sentence_transformers": object()}
    monkeypatch.setattr(similar_problem_service, "find_spec", lambda name: found.get(name))
    with TestClient(create_app()) as client:
        assert client.get("/api/v1/health").json()["finetuned_available"] is False  # no files yet
        folder.mkdir()
        (folder / "algolens_model.json").write_text("{}", encoding="utf-8")
        assert client.get("/api/v1/health").json()["finetuned_available"] is True
        found.clear()  # library missing, as on the free hosted API
        assert client.get("/api/v1/health").json()["finetuned_available"] is False


def test_health_check_never_imports_neural_libraries():
    import subprocess
    import sys
    script = """
import builtins
original = builtins.__import__
def guard(name, *args, **kwargs):
    if name.split('.')[0] in {'sentence_transformers', 'huggingface_hub', 'torch'}:
        raise AssertionError('Neural import during a health check')
    return original(name, *args, **kwargs)
builtins.__import__ = guard
from fastapi.testclient import TestClient
from app.main import create_app
with TestClient(create_app()) as client:
    assert client.get('/api/v1/health').status_code == 200
"""
    result = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, timeout=60)
    assert result.returncode == 0, result.stderr


def test_health_stays_up_with_invalid_retrieval_settings(monkeypatch):
    monkeypatch.setenv("RETRIEVAL_TOP_K", "999")
    with TestClient(create_app()) as client:
        response = client.get("/api/v1/health")
    assert response.status_code == 200 and response.json()["finetuned_available"] is False


def test_cors_allows_a_hosted_frontend_origin(monkeypatch):
    monkeypatch.setenv("CORS_ORIGINS", "https://algolens.vercel.app")
    with TestClient(create_app()) as client:
        allowed = client.options("/api/v1/similar", headers={"Origin": "https://algolens.vercel.app", "Access-Control-Request-Method": "POST", "Access-Control-Request-Headers": "content-type"})
        preview = client.options("/api/v1/similar", headers={"Origin": "https://algolens-git-branch.vercel.app", "Access-Control-Request-Method": "POST"})
    assert allowed.status_code == 200 and allowed.headers["access-control-allow-origin"] == "https://algolens.vercel.app"
    assert preview.status_code == 400 and "access-control-allow-origin" not in preview.headers


def test_cors_allows_configured_origin(monkeypatch):
    monkeypatch.setenv("CORS_ORIGINS", "http://localhost:5173")
    with TestClient(create_app()) as client:
        response = client.options(
            "/api/v1/health",
            headers={
                "Origin": "http://localhost:5173",
                "Access-Control-Request-Method": "GET",
            },
        )
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://localhost:5173"


def test_cors_rejects_unconfigured_origin(monkeypatch):
    monkeypatch.setenv("CORS_ORIGINS", "http://localhost:5173")
    with TestClient(create_app()) as client:
        response = client.options(
            "/api/v1/health",
            headers={
                "Origin": "https://untrusted.example",
                "Access-Control-Request-Method": "GET",
            },
        )
    assert response.status_code == 400
    assert "access-control-allow-origin" not in response.headers
