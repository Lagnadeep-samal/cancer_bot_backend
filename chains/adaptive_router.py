from utils.llm import get_llm

llm = get_llm()

def adaptive_router(state):

    question = state["question"].lower()

    web_keywords = [
        "latest",
        "recent",
        "new",
        "2025",
        "2026",
        "clinical trial",
        "clinical trials",
        "fda approved"
    ]

    hybrid_keywords = [
        "compare",
        "difference",
        "versus",
        "vs",
        "advantages",
        "disadvantages"
    ]

    for word in web_keywords:

        if word in question:

            return {
                "route":"WEBSEARCH"
            }

    for word in hybrid_keywords:

        if word in question:

            return {
                "route":"HYBRID"
            }

    return {
        "route":"VECTORSTORE"
    }