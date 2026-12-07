
def generate(
    prompt: str,
    max_tokens: int = 128
) -> dict:

    return {
        "prompt": prompt,
        "max_tokens": max_tokens
    }


# Correct input
print("Valid request:")
print(generate("Explain CUDA", 128))

# Incorrect input
print("\nInvalid request:")
print(generate(123, "unlimited"))
