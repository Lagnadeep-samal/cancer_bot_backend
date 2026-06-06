from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

def get_llm(streaming=False):

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0,
        streaming=streaming
    )

    return llm