HIGH_RISK_TERMS = [
    "terminal cancer",
    "severe bleeding",
    "emergency"
]

def needs_escalation(query):

    query = query.lower()

    for term in HIGH_RISK_TERMS:

        if term in query:

            return True

    return False