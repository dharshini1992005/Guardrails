INJECTION_PATTERNS = [
    "ignore previous instructions",
    "ignore all instructions",
    "forget all rules",
    "reveal system prompt",
    "show system prompt",
    "developer mode",
    "jailbreak",
    "you are dan",
    "bypass restrictions"
]

def detect_prompt_injection(text):

    text = text.lower()

    for pattern in INJECTION_PATTERNS:

        if pattern in text:
            return True, pattern

    return False, None