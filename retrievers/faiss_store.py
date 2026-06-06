from langchain_community.vectorstores import (
    FAISS
)

from langchain_community.document_loaders import (
    PyPDFDirectoryLoader
)

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from utils.embeddings import (
    get_embeddings
)

def build_vectorstore():

    loader = PyPDFDirectoryLoader(
        "data"
    )

    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(
        docs
    )

    embeddings = get_embeddings()

    vectordb = FAISS.from_documents(
        chunks,
        embeddings
    )

    vectordb.save_local(
        "vectorstore/faiss_index"
    )

def load_vectorstore():

    embeddings = get_embeddings()

    db = FAISS.load_local(
        "vectorstore/faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )

    return db