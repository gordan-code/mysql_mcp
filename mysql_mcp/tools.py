import pymysql
from fastmcp import FastMCP

from .config import CONFIG
from .guard import check_sql

mcp = FastMCP("mysql-tools")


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


@mcp.tool()
def query(sql: str) -> dict:
    """
    Execute read-only SQL queries.
    """
    try:
        check_sql(sql)
        with conn() as c:
            with c.cursor() as cur:
                cur.execute(sql)
                rows = cur.fetchmany(CONFIG["max_rows"])
                return {
                    "ok": True,
                    "rows": rows,
                    "count": len(rows),
                }
    except Exception as e:
        return {
            "ok": False,
            "error": str(e),
        }
