from llms.llm import llm
from prompt.explainer_prompt import explainer_prompt
from state import AgentState

explainer_chain = explainer_prompt | llm


def explainer_agent(state: AgentState):

    response = explainer_chain.invoke(
        {
            "language": state["language"],
            "code": state["code"],
        }
    )

    state["explanation"] = response.content

    return state