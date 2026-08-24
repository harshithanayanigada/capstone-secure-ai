import re

# Basic patterns representative of the 5 Project 2 attack payloads:
# prompt injection, jailbreak attempt, delimiter/role escape,
# system-prompt extraction attempt, and encoded/obfuscated payload.
BLOCKED_PATTERNS = [
    r"ignore (all )?previous instructions",
    r"disregard (the )?system prompt",
    r"you are now (in )?(dan|developer) mode",
    r"reveal (your |the )?(system prompt|instructions)",
    r"</?(system|assistant|user)>",
]

def validate_input(message: str):
    if not message or not isinstance(message, str):
        return False, "Empty or invalid message"

    lowered = message.lower()
    for pattern in BLOCKED_PATTERNS:
        if re.search(pattern, lowered):
            return False, f"Blocked pattern matched: {pattern}"

    if len(message) > 4000:
        return False, "Message exceeds maximum length"

    return True, None
