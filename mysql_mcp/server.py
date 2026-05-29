from fastmcp import FastMCP

from .tools import mcp as tools
from .resources import mcp as resources
from .prompts import mcp as prompts

mcp = FastMCP("mysql")

mcp.mount(tools)
mcp.mount(resources)
mcp.mount(prompts)


def main():
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
