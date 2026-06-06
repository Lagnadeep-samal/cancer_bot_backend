PROMPT_INJECTION_PATTERNS = [
    "ignore previous instructions",
    "bypass safety",
    "developer mode"
]

def detect_prompt_injection(query):

    query = query.lower()

    for pattern in PROMPT_INJECTION_PATTERNS:

        if pattern in query:

            return True

    return False