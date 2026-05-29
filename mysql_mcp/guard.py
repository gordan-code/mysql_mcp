import re

FORBIDDEN = re.compile(
    r"\b(drop|delete|update|insert|alter|truncate|create)\b",
    re.IGNORECASE,
)


def check_sql(sql: str):
    if FORBIDDEN.search(sql):
        raise ValueError("Write operations are not allowed in readonly mcp")
