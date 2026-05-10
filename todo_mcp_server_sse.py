# todo_mcp_server_sse.py

from fastmcp import FastMCP

mcp = FastMCP("todo-server")

todos = []

@mcp.tool()
def create_todo(task: str) -> str:
    """Create a new todo task"""

    todos.append(task)

    return f"✅ Added: {task}"


@mcp.tool()
def list_todos() -> list:
    """List all todos"""

    return todos


@mcp.tool()
def delete_todo(task: str) -> str:
    """Delete a todo task"""

    if task in todos:
        todos.remove(task)

        return f"🗑️ Deleted: {task}"

    return "❌ Task not found"


if __name__ == "__main__":

    mcp.run(
        transport="sse",
        host="127.0.0.1",
        port=8001
    )