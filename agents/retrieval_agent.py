from retrievers.hybrid_retriever import (
    get_hybrid_retriever
)

retriever = get_hybrid_retriever()

def retrieve_documents(state):

    query = state["enhanced_query"]

    docs = retriever.invoke(query)

    return {
        "documents":docs
    }