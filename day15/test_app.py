import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_homepage(client):
    response = client.get("/")

    assert response.status_code == 200


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200


def test_health_response(client):
    response = client.get("/health")

    data = response.get_json()

    assert data["status"] == "healthy"


def test_unknown_endpoint(client):
    response = client.get("/unknown")

    assert response.status_code == 404
