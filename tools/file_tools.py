from pathlib import Path


WORKSPACE_DIR = Path("workspace")


def ensure_workspace_exists():
    """
    Workspace folder ko ensure karta hai.
    Yahin generated code save hoga.
    """
    WORKSPACE_DIR.mkdir(exist_ok=True)


def write_file(file_name: str, content: str):
    """
    Workspace ke andar file write karta hai.
    Example: solution.py
    """
    ensure_workspace_exists()

    file_path = WORKSPACE_DIR / file_name

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)

    return {
        "success": True,
        "message": f"{file_name} saved successfully.",
        "file_path": str(file_path)
    }


def read_file(file_name: str):
    """
    Workspace ke andar se file read karta hai.
    """
    file_path = WORKSPACE_DIR / file_name

    if not file_path.exists():
        return {
            "success": False,
            "message": f"{file_name} does not exist.",
            "content": None
        }

    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()

    return {
        "success": True,
        "message": f"{file_name} read successfully.",
        "content": content
    }