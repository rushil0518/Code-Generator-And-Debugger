from llms.llm import llm
from prompt.debugger_prompt import debugger_prompt
from state import AgentState

debugger_chain = debugger_prompt | llm


def debugger_agent(state: AgentState):

    response = debugger_chain.invoke(
        {
            "language": state["language"],
             "code": state["code"],
             "stdout": state["stdout"],
             "stderr": state["stderr"],
             "execution_status": state["execution_status"]
        }
    )

    # state["fixed_code"] = response.content
    if isinstance(response.content, list):
        state["fixed_code"] = response.content[0]["text"]
    else:
        state["fixed_code"] = response.content

    return state

# def debugger_agent(state: AgentState):

#     print("INPUT CODE:")
#     print(state["code"])

#     response = debugger_chain.invoke(
#         {
#             "language": state["language"],
#             "code": state["code"],
#         }
#     )

#     print("RAW RESPONSE:")
#     print(response)

#     print("CONTENT:")
#     print(repr(response.content))

#     state["fixed_code"] = response.content

#     return state