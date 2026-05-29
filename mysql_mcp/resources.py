import pymysql
from fastmcp import FastMCP

from .config import CONFIG

mcp = FastMCP("mysql-resources")


def conn():
    return pymysql.connect(
        host=CONFIG["host"],
        port=CONFIG["port"],
        user=CONFIG["user"],
        password=CONFIG["password"],
        database=CONFIG["database"],
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
    )


@mcp.resource("mysql://tables")
def tables():
    with conn() as c:
        with c.cursor() as cur:
            cur.execute(
                """
                SELECT table_name
                FROM information_schema.tables
                WHERE table_schema = %s
                """,
                (CONFIG["database"],),
            )
            return [r["table_name"] for r in cur.fetchall()]
