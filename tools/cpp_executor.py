import subprocess
from pathlib import Path

from state import AgentState


TEMP_DIR = Path("temp")
TEMP_DIR.mkdir(exist_ok=True)

CPP_FILE = TEMP_DIR / "temp.cpp"

EXE_FILE = TEMP_DIR / "program"


def execute_cpp(state: AgentState) -> AgentState:
    """
    Compiles and executes C++ code.
    """

    with open(CPP_FILE, "w", encoding="utf-8") as file:
        file.write(state["code"])

    compile_process = subprocess.run(
        [
            "g++",
            str(CPP_FILE),
            "-o",
            str(EXE_FILE),
        ],
        capture_output=True,
        text=True,
    )

    if compile_process.returncode != 0:

        state["stdout"] = ""

        state["stderr"] = compile_process.stderr

        state["execution_status"] = "FAILED"

        return state

    run_process = subprocess.run(
        [str(EXE_FILE)],
        capture_output=True,
        text=True,
    )

    state["stdout"] = run_process.stdout

    state["stderr"] = run_process.stderr

    if run_process.returncode == 0:
        state["execution_status"] = "SUCCESS"
    else:
        state["execution_status"] = "FAILED"

    return state