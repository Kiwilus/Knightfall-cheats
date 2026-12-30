import os
from pathlib import Path

ENV_FILE = Path(__file__).resolve().parent / ".env"


def load_env(path=ENV_FILE):
    if not path.exists():
        raise FileNotFoundError(
            f"{path} not found. Copy .env.example to .env and fill in your values."
        )
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


def env_int(name):
    value = os.environ.get(name)
    if value is None or value == "":
        raise ValueError(f"{name} is missing from the .env file.")
    try:
        return int(value, 0)
    except ValueError:
        raise ValueError(f"{name} must be an integer, got {value!r}.") from None


load_env()

COIN_OFFSET = env_int("COIN_OFFSET")
COIN_VALUE = env_int("COIN_VALUE")
FREEZE_X_OFFSET = env_int("FREEZE_X_OFFSET")
FREEZE_Y_OFFSET = env_int("FREEZE_Y_OFFSET")
WRITE_INTERVAL_MS = env_int("WRITE_INTERVAL_MS")
