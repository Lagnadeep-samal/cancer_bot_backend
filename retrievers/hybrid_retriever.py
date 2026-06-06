from langchain_community.retrievers import (
    BM25Retriever
)

from langchain_classic.retrievers import (
    EnsembleRetriever
)

from retrievers.faiss_store import (
    load_vectorstore
)

def get_hybrid_retriever():

    db = load_vectorstore()

    vector_retriever = db.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k":5,
            "lambda_mult":0.5
        }
    )

    docs = list(
        db.docstore._dict.values()
    )

    bm25 = BM25Retriever.from_documents(
        docs
    )

    bm25.k = 5

    hybrid = EnsembleRetriever(
        retrievers=[
            bm25,
            vector_retriever
        ],
        weights=[0.4,0.6]
    )

    return hybrid