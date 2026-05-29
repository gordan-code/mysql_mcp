FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

COPY pyproject.toml uv.lock ./
COPY mysql_mcp/ mysql_mcp/

RUN uv sync --frozen --no-dev

CMD ["uv", "run", "mysql-mcp"]
