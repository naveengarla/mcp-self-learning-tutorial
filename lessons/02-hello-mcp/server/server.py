from mcp.server.fastmcp import FastMCP


mcp = FastMCP("hello-mcp")


@mcp.tool()
def hello(name: str = "world") -> str:
    """Return a simple greeting."""
    return f"Hello, {name}!"


if __name__ == "__main__":
    mcp.run()
