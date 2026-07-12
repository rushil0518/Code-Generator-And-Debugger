from llms.llm import llm
import llms.llm

print("Generator is importing:", llms.llm.__file__)
from prompt.generator_prompt import generator_prompt
from state import AgentState
import os

generator_chain = generator_prompt | llm


def generator_agent(state: AgentState):
    print("Generator called")
    print("API key prefix:", os.getenv("GOOGLE_API_KEY")[:12])
    response = generator_chain.invoke(
        {
            "language": state["language"],
            "prompt": state["prompt"],
        }
    )

    state["code"] = response.content

    return state