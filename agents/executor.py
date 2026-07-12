from state import AgentState

from tools.python_executor import execute_python
from tools.cpp_executor import execute_cpp


def executor_agent(state: AgentState):

    if state["language"] == "Python":
        return execute_python(state)

    return execute_cpp(state)