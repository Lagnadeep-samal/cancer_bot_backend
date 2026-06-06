MEDICAL_TOPICS = [
    "cancer",
    "tumor",
    "oncology",
    "chemotherapy",
    "radiation",
    "therapy"
]

def in_medical_scope(query):

    query = query.lower()

    for topic in MEDICAL_TOPICS:

        if topic in query:

            return True

    return False