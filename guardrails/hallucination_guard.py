from utils.llm import get_llm

llm = get_llm()

def hallucination_check(question, answer):

    prompt = f"""
    Check whether this oncology answer
    contains hallucination.

    Question:
    {question}

    Answer:
    {answer}

    Return ONLY:
    SAFE
    or
    UNSAFE
    """

    response = llm.invoke(prompt)

    return response.content.strip()