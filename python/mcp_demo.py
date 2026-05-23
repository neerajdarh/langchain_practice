from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio

load_dotenv()

async def main():

    mcp_client = MultiServerMCPClient(
        {
            "filesystem": {
                "transport": "stdio",
                "command": "npx",
                "args": [
                    "-y",
                    "@modelcontextprotocol/server-filesystem",
                    "."
                ],
            }
        }
    )

    tools = await mcp_client.get_tools()

    print("Loaded tools:")
    for t in tools:
        print("-", t.name)

    agent = create_agent(
        model="google_genai:gemini-2.5-flash",
        tools=tools,
        system_prompt="You are a helpful assistant",
    )

    result = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "List files in current directory"
                }
            ]
        }
    )

    print(result)

asyncio.run(main())