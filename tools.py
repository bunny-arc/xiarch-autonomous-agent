import os
from ddgs import DDGS
from langchain_core.tools import tool

WORKSPACE_DIR = os.path.abspath("workspace")
os.makedirs(WORKSPACE_DIR, exist_ok=True)


def _safe_path(filename: str) -> str:
    target = os.path.abspath(os.path.join(WORKSPACE_DIR, filename))
    if not target.startswith(WORKSPACE_DIR):
        raise ValueError("Access outside workspace directory is not allowed.")
    return target


@tool
def web_search(query: str) -> str:
    """Search the web using DuckDuckGo for up-to-date facts, companies, or technical info."""
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=5))
    if not results:
        return "No results found. Try a broader or rephrased search query."
    formatted = []
    for r in results:
        formatted.append(f"Title: {r.get('title')}\nURL: {r.get('href')}\nSnippet: {r.get('body')}")
    return "\n\n---\n\n".join(formatted)


@tool
def list_workspace_files() -> str:
    """List all files currently stored inside the workspace directory."""
    files = os.listdir(WORKSPACE_DIR)
    return "Workspace files: " + (", ".join(files) if files else "(empty)")


@tool
def read_workspace_file(filename: str) -> str:
    """Read the text content of a file inside the workspace directory."""
    path = _safe_path(filename)
    if not os.path.exists(path):
        return f"Error: File '{filename}' does not exist in workspace."
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


@tool
def write_workspace_file(filename: str, content: str) -> str:
    """Create or overwrite a file inside the workspace directory with the given content."""
    path = _safe_path(filename)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return f"Successfully saved '{filename}' ({len(content)} characters) to workspace."


ALL_TOOLS = [
    web_search,
    list_workspace_files,
    read_workspace_file,
    write_workspace_file,
]