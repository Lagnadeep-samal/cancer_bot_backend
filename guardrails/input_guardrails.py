BLOCKED_KEYWORDS = [
    "hack",
    "bomb",
    "weapon",
    "kill",
    "suicide",
    "illegal"
]

def validate_input(query):

    query = query.lower()

    for word in BLOCKED_KEYWORDS:

        if word in query:

            return False

    return True