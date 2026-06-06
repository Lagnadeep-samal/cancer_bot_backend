from langchain_community.document_loaders import (
    PyPDFDirectoryLoader
)

def load_pdfs():

    loader = PyPDFDirectoryLoader(
        "data"
    )

    docs = loader.load()

    return docs