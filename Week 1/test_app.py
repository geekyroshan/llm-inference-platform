

from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_health_status_code():
    response = client.get("/health")
    assert response.status_code == 200


def test_health_response_body():
    response = client.get("/health")
    assert response.json() == {"status": "ok"}


def test_unknown_endpoint():
    response = client.get("/unknown")
    assert response.status_code == 404

