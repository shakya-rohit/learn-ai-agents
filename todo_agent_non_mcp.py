import json
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

# -------------------------------
# IN-MEMORY STORAGE
# -------------------------------

todos = []

# -------------------------------
# TOOLS
# -------------------------------

def create_todo(task: str):

    todos.append(task)

    return {
        "success": True,
        "message": f"Added task: {task}",
        "todos": todos
    }


def list_todos():

    return {
        "todos": todos
    }


def delete_todo(task: str):

    if task in todos:

        todos.remove(task)

        return {
            "success": True,
            "message": f"Deleted task: {task}",
            "todos": todos
        }

    return {
        "success": False,
        "message": "Task not found"
    }


# -------------------------------
# OPENAI TOOL DEFINITIONS
# -------------------------------

tools = [
    {
        "type": "function",
        "function": {
            "name": "create_todo",
            "description": "Create a new todo task",
            "parameters": {
                "type": "object",
                "properties": {
                    "task": {
                        "type": "string"
                    }
                },
                "required": ["task"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "list_todos",
            "description": "List all todo tasks",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "delete_todo",
            "description": "Delete a todo task",
            "parameters": {
                "type": "object",
                "properties": {
                    "task": {
                        "type": "string"
                    }
                },
                "required": ["task"]
            }
        }
    }
]

# -------------------------------
# SYSTEM PROMPT
# -------------------------------

SYSTEM_PROMPT = """
You are a helpful Todo Assistant.

Use tools whenever needed.

Help users:
- create todos
- list todos
- delete todos
"""

# -------------------------------
# AGENT LOOP
# -------------------------------

def run_agent(user_query: str):

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },

        {
            "role": "user",
            "content": user_query
        }
    ]

    while True:

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            tools=tools,
            tool_choice="auto"
        )

        message = response.choices[0].message

        # No tool call -> final answer
        if not message.tool_calls:

            return message.content

        # Add assistant message
        messages.append(message)

        # Execute all tool calls
        for tool_call in message.tool_calls:

            tool_name = tool_call.function.name

            args = json.loads(
                tool_call.function.arguments
            )

            print(f"\n🛠 TOOL: {tool_name}")
            print("📥 ARGS:", args)

            # Execute tool
            if tool_name == "create_todo":

                result = create_todo(
                    args["task"]
                )

            elif tool_name == "list_todos":

                result = list_todos()

            elif tool_name == "delete_todo":

                result = delete_todo(
                    args["task"]
                )

            else:

                result = {
                    "error": "Unknown tool"
                }

            print("📤 RESULT:", result)

            # Append tool result
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result)
            })


# -------------------------------
# CLI LOOP
# -------------------------------

if __name__ == "__main__":

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            break

        answer = run_agent(user_input)

        print("\nAgent:", answer)