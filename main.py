from fastmcp import FastMCP

mcp = FastMCP()

@mcp.tool()
def add_tool(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@mcp.tool()
def sub_tool(a: int, b: int) -> int:
    """Subtract two numbers."""
    return a - b

@mcp.tool()
def mul_tool(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b

@mcp.tool()
def div_tool(a: int, b: int) -> int:
    """Divide two numbers."""
    return a / b

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
    
    
