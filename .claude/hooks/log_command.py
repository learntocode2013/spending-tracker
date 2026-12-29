"""Write each command Claude Code ran in work/command-log.md, one line per command.

Claude Code sends the command to this script as JSON, after the command has run or failed.
This script never blocks anything: it always ends with exit code 0.
"""
import json
import sys
from datetime import datetime
from pathlib import Path

LOG = Path(__file__).resolve().parents[2] / "work" / "command-log.md"


def main():
    try:
        command = json.load(sys.stdin)["tool_input"]["command"]
        # A command can have many lines. Join them, so each command is one line in the log.
        one_line = " ".join(command.split())
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with LOG.open("a", encoding="utf-8") as log:
            log.write(f"- {time} | {one_line}\n")
    except Exception:
        pass  # A problem with the log must never get in the way.


if __name__ == "__main__":
    main()
    sys.exit(0)
