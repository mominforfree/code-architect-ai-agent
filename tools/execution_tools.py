import subprocess
import sys
import os
from pathlib import Path


WORKSPACE_DIR = Path("workspace")


def run_python_file(file_name: str):
    """
    Workspace ke andar Python file run karta hai.
    Ye Reviewer Agent ka main tool hai.
    """
    file_path = WORKSPACE_DIR / file_name

    if not file_path.exists():
        return {
            "success": False,
            "stdout": "",
            "stderr": f"{file_name} not found in workspace."
        }

    code = file_path.read_text(encoding="utf-8")

    blocked_patterns = ["input(", "plt.show(", ".show("]

    for pattern in blocked_patterns:
        if pattern in code:
            return {
                "success": False,
                "stdout": "",
                "stderr": f"Blocked pattern found: {pattern}. Code should be non-interactive and should not open windows.",
                "return_code": None
            }

    try:
        env = os.environ.copy()
        env["MPLBACKEND"] = "Agg"

        result = subprocess.run(
            [sys.executable, str(file_path)],
            capture_output=True,
            text=True,
            timeout=30,
            stdin=subprocess.DEVNULL,
            env=env
        )

        return {
            "success": result.returncode == 0,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "return_code": result.returncode
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "stdout": "",
            "stderr": "Code execution timed out after 30 seconds. Possible infinite loop, input() wait, or blocking plot window.",
            "return_code": None
        }

    except Exception as error:
        return {
            "success": False,
            "stdout": "",
            "stderr": str(error),
            "return_code": None
        }