
from pydantic import BaseModel, Field, ConfigDict


class InferenceRequest(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    prompt: str = Field(
        min_length=1,
        max_length=10000
    )

    max_tokens: int = Field(
        default=128,
        strict=True,
        ge=1,
        le=2048
    )

    temperature: float = Field(
        default=0.7,
        ge=0.0,
        le=2.0
    )

    top_p: float = Field(
        default=0.95,
        gt=0.0,
        le=1.0
    )

    stream: bool = False


class InferenceResponse(BaseModel):

    request_id: str
    model: str
    output: str
    latency_ms: float
    mock: bool
