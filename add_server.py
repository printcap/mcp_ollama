from loguru import logger
from mcp.server.fastmcp import FastMCP


# Initialize FastMCP server
mcp = FastMCP("public-demo")

@mcp.tool()
def add(number1: int, number2: int) -> int:
    logger.info(f"Agent: Adding {number1} and {number2}")
    return number1 + number2


if __name__ == "__main__":
    # Initialize and run the server
    mcp.run(transport='stdio')
