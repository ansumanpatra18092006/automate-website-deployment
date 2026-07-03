"""
test_app.py
-----------
Basic automated tests for the Flask application.

These are the tests that Jenkins / GitHub Actions will run automatically
in the CI/CD pipeline BEFORE building the Docker image. If any test fails,
the pipeline stops - preventing broken code from being deployed.

Run locally with:
    pytest app/tests/test_app.py -v
"""

import sys
import os

# Make sure Python can find app.py when tests run from the project root.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from app import app as flask_app


@pytest.fixture
def client():
    """Creates a Flask test client for sending fake HTTP requests."""
    flask_app.config["TESTING"] = True
    with flask_app.test_client() as client:
        yield client


def test_home_page_loads(client):
    """The home page should load successfully (HTTP 200)."""
    response = client.get("/")
    assert response.status_code == 200


def test_about_page_loads(client):
    """The about page should load successfully."""
    response = client.get("/about")
    assert response.status_code == 200


def test_services_page_loads(client):
    """The services page should load successfully."""
    response = client.get("/services")
    assert response.status_code == 200


def test_contact_page_loads(client):
    """The contact page should load successfully."""
    response = client.get("/contact")
    assert response.status_code == 200


def test_health_api(client):
    """The /api/health endpoint should return status 'ok'."""
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"


def test_services_api(client):
    """The /api/services endpoint should return a non-empty JSON list."""
    response = client.get("/api/services")
    assert response.status_code == 200
    data = response.get_json()
    assert data["count"] == 3
    assert len(data["services"]) == 3
    assert data["services"][0]["name"] == "Web Development"


def test_404_for_unknown_route(client):
    """An unknown route should correctly return a 404 error."""
    response = client.get("/this-route-does-not-exist")
    assert response.status_code == 404
