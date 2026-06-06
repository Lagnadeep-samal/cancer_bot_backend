from langchain_classic.memory import (
    ConversationSummaryBufferMemory
)

from utils.llm import get_llm

llm = get_llm()

memory = ConversationSummaryBufferMemory(
    llm=llm,
    max_token_limit=1000,
    return_messages=True
)

def save_context(question, answer):

    memory.save_context(
        {"input":question},
        {"output":answer}
    )

def load_memory():

    return memory.load_memory_variables({})