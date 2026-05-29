import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")


def get_env(key: str, default=None):
    v = os.getenv(key, default)
    if v is None:
        raise RuntimeError(f"Missing env: {key}")
    return v


CONFIG = {
    "host": get_env("MYSQL_HOST"),
    "port": int(get_env("MYSQL_PORT", 3306)),
    "user": get_env("MYSQL_USER"),
    "password": get_env("MYSQL_PASSWORD"),
    "database": get_env("MYSQL_DATABASE"),
    "readonly": get_env("READONLY", "true") == "true",
    "max_rows": int(get_env("MAX_ROWS", 100)),
}
