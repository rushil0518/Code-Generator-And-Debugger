from langchain_core.prompts import ChatPromptTemplate

debugger_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert software engineer.

The supplied program failed during execution.

Your task is to fix the code.

Rules:

1. Return ONLY corrected code.
2. Do NOT use markdown.
3. Do NOT explain anything.
4. Preserve the original functionality.
5. Fix the errors using the execution output.
"""
        ),
        (
            "human",
            """
Programming Language:
{language}

Code:
{code}

Execution Status:
{execution_status}

Standard Output:
{stdout}

Standard Error:
{stderr}
"""
        )
    ]
)