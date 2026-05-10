import asyncio
from agents import Agent, Runner
from agents.mcp import MCPServerStdio

async def main():

    async with MCPServerStdio(
        name="todo-server",
        params={
            "command": "python",
            "args": ["todo_mcp_server_stdio.py"]
        }
    ) as server:

        agent = Agent(
            name="Todo Assistant",
            instructions="You manage todo tasks using available tools.",
            mcp_servers=[server]
        )

        while True:
            user_input = input("You: ")

            if user_input.lower() == "exit":
                break

            result = await Runner.run(agent, user_input)

            print("Agent:", result.final_output)

asyncio.run(main())