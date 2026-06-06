from langchain_core.tools import Tool

def calculator(expression):

    try:

        return str(eval(expression))

    except:

        return "Invalid Expression"

calculator_tool = Tool(
    name="Calculator",
    func=calculator,
    description="Performs calculations"
)