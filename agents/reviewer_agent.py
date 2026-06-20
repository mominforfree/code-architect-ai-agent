from tools.execution_tools import run_python_file


def review_code(file_name: str = "solution.py") -> dict:
    result = run_python_file(file_name)

    if result["success"]:
        return {
            "approved": True,
            "message": "Code ran successfully.",
            "stdout": result.get("stdout", ""),
            "stderr": result.get("stderr", "")
        }

    return {
        "approved": False,
        "message": "Code failed during execution.",
        "stdout": result.get("stdout", ""),
        "stderr": result.get("stderr", "")
    }