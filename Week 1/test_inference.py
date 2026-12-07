
import pytest
from uuid import UUID
from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


# 1. Successful inference request

def test_valid_inference_request():
    response = client.post(
        "/generate",
        json={
            "prompt": "Explain GPU inference",
            "max_tokens": 256
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["model"] == "mock-model-v1"
    assert data["mock"] is True
    assert data["latency_ms"] >= 0
    assert data["output"] == (
        "Mock response for: Explain GPU inference"
    )

    UUID(data["request_id"])


# 2. Invalid inference requests

@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"prompt": ""},
        {"prompt": "   "},
        {"prompt": 123},
        {"prompt": "Hello", "max_tokens": 0},
        {"prompt": "Hello", "max_tokens": -100},
        {"prompt": "Hello", "max_tokens": 2049},
        {"prompt": "Hello", "max_tokens": "256"},
        {"prompt": "Hello", "temperature": -1},
        {"prompt": "Hello", "temperature": 3},
        {"prompt": "Hello", "top_p": 0},
        {"prompt": "Hello", "top_p": 1.1},
        {"prompt": "Hello", "max_token": 256},
    ]
)
def test_invalid_inference_requests(payload):
    response = client.post(
        "/generate",
        json=payload
    )

    assert response.status_code == 422
    assert "detail" in response.json()


# 3. Boundary-value testing

@pytest.mark.parametrize("max_tokens", [1, 2048])
def test_valid_token_boundaries(max_tokens):
    response = client.post(
        "/generate",
        json={
            "prompt": "Hello",
            "max_tokens": max_tokens
        }
    )

    assert response.status_code == 200


# 4. Unique request IDs

def test_unique_request_ids():
    payload = {"prompt": "Hello"}

    first = client.post("/generate", json=payload)
    second = client.post("/generate", json=payload)

    assert first.status_code == 200
    assert second.status_code == 200

    assert (
        first.json()["request_id"]
        != second.json()["request_id"]
    )


# 5. Unsupported streaming

def test_unsupported_streaming():
    response = client.post(
        "/generate",
        json={
            "prompt": "Hello",
            "stream": True
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == (
        "Streaming is not supported yet"
    )


# 6. Engine isolation using monkeypatch

def test_invalid_request_does_not_call_engine(
    monkeypatch
):
    engine_calls = []

    def fake_inference(request):
        engine_calls.append(request)
        return "Fake output"

    monkeypatch.setattr(
        "app.run_inference",
        fake_inference
    )

    invalid = client.post(
        "/generate",
        json={
            "prompt": "Hello",
            "max_tokens": -100
        }
    )

    assert invalid.status_code == 422
    assert len(engine_calls) == 0

    valid = client.post(
        "/generate",
        json={"prompt": "Hello"}
    )

    assert valid.status_code == 200
    assert len(engine_calls) == 1
    assert valid.json()["output"] == "Fake output"
