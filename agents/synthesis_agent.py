from utils.llm import get_llm

llm = get_llm(
    streaming=True
)

def synthesize(state):

    question = state["question"]

    docs = state.get(
        "documents",
        []
    )

    web_results = state.get(
        "web_results",
        ""
    )

    memory = state.get(
        "memory",
        ""
    )

    context = "\n".join([
        doc.page_content
        for doc in docs
    ])

    prompt = f"""
    You are an oncology AI assistant.

    Use:
    - retrieved documents
    - web results
    - conversation memory

    Question:
    {question}

    Memory:
    {memory}

    Context:
    {context}

    Web Results:
    {web_results}

    Generate medically safe answer.
    """

    stream = llm.stream(prompt)

    final_answer = ""

    for chunk in stream:

        if chunk.content:

            print(
                chunk.content,
                end="",
                flush=True
            )

            final_answer += chunk.content

    return {
        "final_answer":final_answer
    }