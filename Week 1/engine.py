
from schemas import InferenceRequest


def run_inference(request: InferenceRequest) -> str:

    output = f"Mock response for: {request.prompt}"

    return output
