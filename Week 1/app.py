
import time
from uuid import uuid4

from fastapi import FastAPI, HTTPException

from schemas import InferenceRequest, InferenceResponse
from engine import run_inference


app = FastAPI(
    title="LLM Inference Platform",
    version="0.2.0"
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post(
    "/generate",
    response_model=InferenceResponse
)
def generate(
    request: InferenceRequest
) -> InferenceResponse:

    if request.stream:
        raise HTTPException(
            status_code=400,
            detail="Streaming is not supported yet"
        )

    request_id = str(uuid4())

    start_time = time.perf_counter()

    output = run_inference(request)

    latency_ms = (
        time.perf_counter() - start_time
    ) * 1000

    return InferenceResponse(
        request_id=request_id,
        model="mock-model-v1",
        output=output,
        latency_ms=round(latency_ms, 3),
        mock=True
    )
