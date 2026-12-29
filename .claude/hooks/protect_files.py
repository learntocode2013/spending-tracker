"""Stop Claude Code from changing protected files.

Claude Code sends the file path to this script as JSON, before an Edit or Write.
Exit code 0 allows the change. Exit code 2 blocks it and shows the message.
"""
import json
import os
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
MESSAGE = "This file is protected by a hook. Ask the human to change it."
SECRET_WORDS = ("secret", "password", "key")


def is_protected(path):
    """Check one full path. Capital letters do not matter, as on a Mac."""
    path = str(path).lower()
    name = os.path.basename(path)
    claude = str(PROJECT / ".claude").lower()

    if name.startswith(".env.") or name.endswith(".env"):
        return True
    if any(word in name for word in SECRET_WORDS):
        return True
    if path in (f"{claude}/settings.json", f"{claude}/settings.local.json"):
        return True
    return path.startswith(f"{claude}/hooks/")


def main():
    try:
        data = json.load(sys.stdin)
        path = Path(data.get("cwd") or PROJECT, data["tool_input"]["file_path"])
        # Check the path as written, and also the real file if the path is a link to it.
        blocked = is_protected(os.path.normpath(path)) or is_protected(path.resolve())
    except Exception:
        blocked = True  # If the path cannot be read, it is safer to stop.
    if blocked:
        print(MESSAGE, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
