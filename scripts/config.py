"""Resolve settings relative to the repository, with environment overrides."""

import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def get(name: str, default: str = "") -> str:
    if name in os.environ:
        return os.environ[name]
    dotenv = PROJECT_ROOT / ".env"
    if dotenv.is_file():
        for line in dotenv.read_text(encoding="utf-8").splitlines():
            key, sep, value = line.partition("=")
            if sep and key.strip() == name:
                value = value.strip()
                if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
                    return value[1:-1]
                return value
    return default


def resolve_path(name: str, default: str) -> Path:
    return (PROJECT_ROOT / Path(get(name, default) or default).expanduser()).resolve()


def kb_root() -> Path:
    return resolve_path("KB_ROOT", "knowledge")


def output_root() -> Path:
    return resolve_path("OUTPUT_DIR", "requirements")
