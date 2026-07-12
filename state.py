from typing import TypedDict


class AgentState(TypedDict):
    # User Input
    prompt: str
    language: str

    # Generated Code
    code: str
    fixed_code: str

    # Execution
    stdout: str
    stderr: str
    execution_status: str

    # Explanation
    explanation: str

    # Graph Control
    retries: int

    explain: bool
    mode: str