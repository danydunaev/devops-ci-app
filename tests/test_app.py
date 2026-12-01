"""Tests for the Flask application endpoints."""

from app.app import app


def test_root_returns_welcome_message():
    """The root endpoint returns a successful welcome response."""
    response = app.test_client().get("/")

    assert response.status_code == 200
    assert response.json == {
        "message": "Hello from devops-ci-app",
        "version": "1.1.0-dunaev",
    }


def test_health_returns_ok():
    """The health endpoint returns the expected JSON payload."""
    response = app.test_client().get("/health")

    assert response.status_code == 200
    assert response.json == {"status": "ok"}
