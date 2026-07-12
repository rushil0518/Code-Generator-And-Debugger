from langchain_core.prompts import ChatPromptTemplate

explainer_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert programming tutor.

Explain the provided code in a simple and structured manner.

Include:
1. Overall approach
2. Step-by-step working
3. Time Complexity
4. Space Complexity

Do not modify the code.
"""
        ),
        (
            "human",
            """
Programming Language:
{language}

Code:
{code}
"""
        )
    ]
)