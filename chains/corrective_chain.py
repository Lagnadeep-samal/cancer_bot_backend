from utils.llm import get_llm

llm = get_llm()

def corrective_check(question, docs):

    prompt = f"""
    Evaluate whether the retrieved
    oncology documents are sufficient.

    Question:
    {question}

    Documents:
    {docs}

    Return ONLY:
    GOOD
    or
    BAD
    """

    response = llm.invoke(prompt)

    result = response.content.strip()

    return result