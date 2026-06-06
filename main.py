from retrievers.faiss_store import (
    build_vectorstore
)

print(
    "\nBuilding FAISS Vector Database...\n"
)

build_vectorstore()

print(
    "\nFAISS Index Created Successfully\n"
)