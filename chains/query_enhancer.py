from langchain_core.prompts import (
    PromptTemplate
)

from utils.llm import get_llm

llm = get_llm()

template = """
Enhance this oncology query
for better retrieval.

Query:
{query}
"""

prompt = PromptTemplate(
    template=template,
    input_variables=["query"]
)

chain = prompt | llm

def enhance_query(query):

    response = chain.invoke({
        "query":query
    })

    return response.content