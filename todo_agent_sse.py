# todo_agent_sse.py

import asyncio

from agents import Agent, Runner
from agents.mcp import MCPServerSse


async def main():

    async with MCPServerSse(
        name="todo-server",
        params={
            "url": "http://127.0.0.1:8001/sse"
        }
    ) as server:

        agent = Agent(
            name="Todo Assistant",
            instructions="""
            You manage todo tasks using available tools.
            """,
            mcp_servers=[server]
        )

        while True:

            user_input = input("You: ")

            if user_input.lower() == "exit":
                break

            result = await Runner.run(
                agent,
                user_input
            )

            print("Agent:", result.final_output)


asyncio.run(main())