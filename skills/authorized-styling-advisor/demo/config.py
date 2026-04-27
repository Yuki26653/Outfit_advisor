from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv


DEMO_DIR = Path(__file__).resolve().parent
ENV_PATH = DEMO_DIR / ".env"

load_dotenv(ENV_PATH, override=True)


def get_openai_api_key() -> str:
    return os.getenv("OPENAI_API_KEY", "").strip()


def get_openai_model() -> str:
    return os.getenv("OPENAI_MODEL", "").strip() or "gpt-5.4"


def use_mock_model() -> bool:
    return os.getenv("USE_MOCK_MODEL", "true").strip().lower() == "true"


def runtime_status() -> dict[str, str | bool]:
    api_key = get_openai_api_key()
    return {
        "env_path": str(ENV_PATH),
        "env_exists": ENV_PATH.exists(),
        "api_key_found": bool(api_key),
        "api_key_prefix": api_key[:8] if api_key else "",
        "openai_model": get_openai_model(),
        "use_mock_model": use_mock_model(),
    }
