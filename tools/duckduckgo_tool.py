from duckduckgo_search import DDGS
from langchain_core.tools import Tool

def search_web(query):

    results = []

    with DDGS() as ddgs:

        for r in ddgs.text(
            query,
            max_results=5
        ):

            results.append(
                r["body"]
            )

    return "\n".join(results)

duckduckgo_tool = Tool(
    name="DuckDuckGoSearch",
    func=search_web,
    description="Search latest oncology information"
)