from fastmcp import FastMCP

mcp = FastMCP("mysql-prompts")


@mcp.prompt()
def explain_schema(table: str):
    return f"""
You are a senior MySQL engineer.
The user wants to understand the table `{table}`.
Use the mysql://table/{table} resource and suggest:
1. Index optimization
2. Query patterns
3. Potential risks
"""
