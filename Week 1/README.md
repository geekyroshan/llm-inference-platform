
# LLM Inference Platform

A hands-on engineering project for building,
benchmarking, and deploying production LLM
inference infrastructure.

## Current Status

Version: 0.2.0

The platform currently uses a mock inference
engine. Real LLM and GPU inference will be
integrated in subsequent milestones.

## Implemented Features

### Day 1 — API Foundation

- FastAPI HTTP server
- Health endpoint
- Python virtual environment
- Pinned dependencies
- Automated regression tests

### Day 2 — Inference Request Validation

- Validated POST /generate endpoint
- Pydantic request and response schemas
- Strict token-limit validation
- Unknown parameter rejection
- Unique UUID request identifiers
- Mock engine execution-time measurement
- Modular inference backend
- Automated API and boundary-value tests
- Engine isolation using pytest monkeypatch

## Architecture

Client -> FastAPI -> Pydantic validation
       -> Mock inference engine -> JSON response

Invalid requests are rejected before reaching
the inference engine.

## Technology Stack

- Python 3.11
- FastAPI
- Pydantic
- Uvicorn
- pytest
- Starlette TestClient

## Installation

From the repository root:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r "Week 1/requirements.txt"
```

## Run the Server

```bash
cd "Week 1"
python -m uvicorn app:app --reload
```

API documentation:
http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | /health | Health check |
| POST | /generate | Mock inference |

## Example Request

```bash
curl -X POST http://127.0.0.1:8000/generate \
-H "Content-Type: application/json" \
-d '{"prompt":"Explain KV caching","max_tokens":256}'
```

## Request Constraints

| Parameter | Constraint | Default |
|-----------|------------|---------|
| prompt | 1-10000 characters after stripping | Required |
| max_tokens | Integer, 1-2048 | 128 |
| temperature | 0-2 | 0.7 |
| top_p | Greater than 0, at most 1 | 0.95 |
| stream | Boolean | false |

## Error Handling

- 200: Successful request
- 400: Unsupported streaming request
- 422: Invalid request parameters

## Automated Testing

From the Week 1 directory:

```bash
python -m pytest -v
```

Latest local test results:

- Total tests: 22
- Passed: 22
- Failed: 0
- Execution time: 0.31 seconds

## Current Limitations

- No real LLM or GPU computation
- Streaming is not implemented
- Generation parameters are validated but
  are not applied by the mock engine
- latency_ms measures mock engine execution,
  not end-to-end inference latency

## Upcoming Milestones

- Asynchronous request handling
- Concurrent inference workloads
- Docker deployment
- Hugging Face model serving
- vLLM and SGLang
- KV caching and continuous batching
- CUDA and Triton optimization
- Distributed inference
- Monitoring and inference economics
