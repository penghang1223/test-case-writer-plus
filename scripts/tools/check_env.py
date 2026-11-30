"""Check the local Python runtime and generation dependencies."""

from importlib.util import find_spec
import sys

REQUIRED = ("pydantic", "yaml", "docx", "openpyxl")


def checks():
    return {"Python 3.11+": sys.version_info >= (3, 11),
            **{name: find_spec(name) is not None for name in REQUIRED}}


if __name__ == "__main__":
    results = checks()
    for name, passed in results.items():
        print(f"{name}: {'OK' if passed else '缺失'}")
    raise SystemExit(int(not all(results.values())))
