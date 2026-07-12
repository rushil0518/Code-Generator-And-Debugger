import subprocess
from pathlib import Path

from state import AgentState


TEMP_DIR = Path("temp")
TEMP_DIR.mkdir(exist_ok=True)

TEMP_FILE = TEMP_DIR / "temp.py"


def execute_python(state: AgentState) -> AgentState:
    """
    Executes Python code stored in state["code"] and updates the state
    with execution results.
    """

    with open(TEMP_FILE, "w", encoding="utf-8") as file:
        file.write(state["code"])

    result = subprocess.run(
        ["python", str(TEMP_FILE)],
        capture_output=True,
        text=True,
        timeout=20,
    )

    state["stdout"] = result.stdout
    state["stderr"] = result.stderr

    if result.returncode == 0:
        state["execution_status"] = "SUCCESS"
    else:
        state["execution_status"] = "FAILED"

    return state