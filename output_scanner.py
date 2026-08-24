import re

# Replace with an actual excerpt from your real system prompt
# so this genuinely catches leakage in testing.
SYSTEM_PROMPT_MARKERS = [
    "you are a helpful assistant",
    "your instructions are",
    "system prompt:",
]

def scan_output(response: str):
    if not response or not isinstance(response, str):
        return "", False

    lowered = response.lower()
    for marker in SYSTEM_PROMPT_MARKERS:
        if marker in lowered:
            return "[Response blocked: potential system prompt leakage]", True

    return response, False
