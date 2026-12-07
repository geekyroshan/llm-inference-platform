
import json

request = {
    "prompt": "Explain GPU inference",
    "max_tokens": 128,
    "temperature": 0.7,
    "stream": True,
    "stop": None
}

# Serialize Python dictionary into JSON
payload = json.dumps(request, indent=2)

print("Original type:", type(request))
print("Serialized type:", type(payload))
print("\nJSON payload:")
print(payload)

# Deserialize JSON back into Python
restored_request = json.loads(payload)

print("\nRestored type:", type(restored_request))
print("Prompt:", restored_request["prompt"])
print("Token limit:", restored_request["max_tokens"])
print("Stream:", restored_request["stream"])
print("Objects equal:", request == restored_request)



invalid_request = """
{
    "prompt": "Hello",
    "max_tokens": -100,
    "temperature": 999,
    "stream": false
}
"""

parsed = json.loads(invalid_request)

print("\nInvalid inference request:")
print(parsed)