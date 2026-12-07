
from pydantic import BaseModel, Field, ValidationError


class InferenceRequest(BaseModel):

    prompt: str = Field(
        min_length=1,
        max_length=10000
    )

    max_tokens: int = Field(
        default=128,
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


# Experiment 1: Valid request
request = InferenceRequest(
    prompt="Explain KV caching",
    max_tokens=256
)

print("Valid request:")
print(request.model_dump())


# Experiment 2: Invalid request
try:
    invalid = InferenceRequest(
        prompt="",
        max_tokens=-100,
        temperature=999
    )

except ValidationError as error:
    print("\nValidation failed:")
    print(error)


# Experiment 3: Type coercion

request = InferenceRequest(
    prompt="Explain batching",
    max_tokens="256"
)

print("\nType coercion:")
print(request.max_tokens)
print(type(request.max_tokens))


# Experiment 4: Strict validation

class StrictRequest(BaseModel):
    max_tokens: int = Field(
        strict=True,
        ge=1,
        le=2048
    )


try:
    StrictRequest(max_tokens="256")

except ValidationError as error:
    print("\nStrict validation failed:")
    print(error)