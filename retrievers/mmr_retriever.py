from retrievers.faiss_store import (
    load_vectorstore
)

def get_mmr_retriever():

    db = load_vectorstore()

    retriever = db.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k":5,
            "lambda_mult":0.5
        }
    )

    return retriever