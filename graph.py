from langgraph.graph import StateGraph, END

from agents.generator import generator_agent 
from agents.explainer import explainer_agent
from agents.debugger import debugger_agent
from agents.executor import executor_agent
from state import AgentState
from langgraph.graph import END

def route(state: AgentState):

    if state["mode"] == "debug":
        return "executor"

    return "generator"

# def route(state: AgentState):
#     print("========== ROUTE ==========")
#     print(state)
#     print("MODE =", state["mode"])

#     if state["mode"] == "debug":
#         print("GOING TO DEBUGGER")
#         return "debugger"

#     print("GOING TO GENERATOR")
#     return "generator"

def route_after_generator(state):
    if state["explain"]:
        return "explainer"

    return END

builder = StateGraph(AgentState)

builder.add_node("generator", generator_agent)
builder.add_node("explainer", explainer_agent)
builder.add_node("executor", executor_agent)
builder.add_node("debugger", debugger_agent)


builder.set_conditional_entry_point(route)

builder.add_conditional_edges("generator", route_after_generator,
{
    "explainer": "explainer",
    END: END,                               
},
)

def after_execution(state: AgentState):
    print("STATUS:", state["execution_status"])
    print("STDERR:", repr(state["stderr"]))

    if state["execution_status"] == "FAILED":
        return "debugger"

    return END

builder.add_conditional_edges(
    "executor",
    after_execution,
    {
        "debugger": "debugger",
        END: END,
    },
)

builder.add_edge("debugger", END)

builder.add_edge("explainer", END)

graph = builder.compile()
