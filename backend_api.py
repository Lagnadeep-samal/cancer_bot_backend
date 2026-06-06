from fastapi import FastAPI

from pydantic import BaseModel

from fastapi.middleware.cors import (
    CORSMiddleware
)

from graph.rag_graph import (
    build_graph
)

import uvicorn
import os

app = FastAPI()

graph = build_graph()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Query(BaseModel):

    question:str

@app.post("/chat")
def chat(query:Query):

    response = graph.invoke({
        "question":query.question
    })

    return {
        "answer":response["final_answer"]
    }

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)