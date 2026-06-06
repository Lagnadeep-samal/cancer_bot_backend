from utils.llm import get_llm

llm = get_llm()

def decompose_query(query):

    prompt = f"""
    Break this oncology query
    into smaller subqueries.

    Query:
    {query}
    """

    response = llm.invoke(prompt)

    subqueries = response.content.split("\n")

    return subqueries