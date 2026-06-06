from utils.llm import get_llm

llm = get_llm()

def reflection_agent(state):

    answer = state["final_answer"]

    prompt = f"""
    Review this oncology answer.

    Check:
    - hallucination
    - unsupported claims
    - unsafe medical advice

    Answer:
    {answer}
    """

    response = llm.invoke(prompt)

    return {
        "reflection":response.content
    }