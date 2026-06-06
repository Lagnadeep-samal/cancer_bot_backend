UNSAFE_PHRASES = [
    "guaranteed cure",
    "100% cure",
    "stop treatment immediately"
]

def validate_output(answer):

    answer = answer.lower()

    for phrase in UNSAFE_PHRASES:

        if phrase in answer:

            return False

    return True