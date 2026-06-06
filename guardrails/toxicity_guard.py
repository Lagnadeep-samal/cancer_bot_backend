TOXIC_WORDS = [
    "hate",
    "idiot",
    "kill"
]

def detect_toxicity(text):

    text = text.lower()

    for word in TOXIC_WORDS:

        if word in text:

            return True

    return False