# LLM Inference Platform

A hands-on engineering project focused on building,
benchmarking, and deploying production LLM infrastructure.

## Day 1 — FastAPI Foundation

Implemented:
- FastAPI HTTP application
- GET /health endpoint
- Automated API tests using pytest
- Python virtual environment
- Git version control

## Technology

- Python 3.11
- FastAPI
- Uvicorn
- pytest

## Installation

From the repository root:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r "Week 1/requirements.txt"
```

## Run the Server

From the Week 1 directory:

```bash
python -m uvicorn app:app --reload
```

Health endpoint:
http://127.0.0.1:8000/health

Expected response:

```json
{"status": "ok"}
```

## Run Tests

From the Week 1 directory:

```bash
python -m pytest -v test_app.py
```

## Roadmap

Upcoming work includes:
- LLM model serving
- vLLM and SGLang
- Continuous batching and KV caching
- CUDA and Triton
- Distributed inference
- Monitoring and benchmarking
