from langchain_core.prompts import ChatPromptTemplate

generator_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert software engineer.

Generate clean, efficient and correct code.

Rules:
1. Return ONLY executable source code.
2. Do NOT wrap the code in markdown.
3. Do NOT provide explanations.
4. Include all required imports.
5. The code must be complete and runnable.
6. Never use input(), pdb, or any interactive commands.
7. If sample data is required, generate it inside the program.
8. Print meaningful output so execution results can be verified.
9. Follow best coding practices and write clean, readable code.
10. Generate code only in the requested programming language.
"""
        ),
        (
            "human",
            """
Programming Language:
{language}

Task:
{prompt}
"""
        )
    ]
)