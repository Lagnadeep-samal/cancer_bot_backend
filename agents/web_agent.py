from tools.duckduckgo_tool import (
    duckduckgo_tool
)

def web_agent(state):

    query = state["question"]

    results = duckduckgo_tool.invoke(query)

    return {
        "web_results":results
    }