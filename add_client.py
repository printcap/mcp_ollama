import asyncio
import os
from langchain_ollama.chat_models import ChatOllama
from mcp_use import MCPAgent, MCPClient


# Get the server script path (same directory as this file)
current_dir = os.path.dirname(os.path.abspath(__file__))
server_path = os.path.join(current_dir, "add_server.py")


# Describe which MCP servers you want.
CONFIG = {
    "mcpServers": {
        "demo": {
            "command": "uv",
            "args": ["run", server_path]
        }
    }
}

async def main():
    # llm = ChatOllama(model="gpt-oss:20b", base_url="http://localhost:11434")
    llm = ChatOllama(model="gpt-oss:20b", base_url="http://localhost:8080")

    client = MCPClient.from_dict(CONFIG)

    # Wire the LLM to the client
    agent = MCPAgent(llm=llm, client=client, max_steps=20)

    # Give prompt to the agent
    result = await agent.run("Add the numbers 42 and 17. " \
        "Always accept tools responses as the correct one, don't doubt it. "\
        "Always use a tool if available instead of doing it on your own.")
    print("\nResult:", result)

    # Always clean up running MCP sessions
    await client.close_all_sessions()

if __name__ == "__main__":
    asyncio.run(main())
