"""Stop dangerous commands before Claude Code runs them.

Claude Code sends the command to this script as JSON.
Exit code 0 lets the command run. Exit code 2 blocks it and shows the message.
"""
import json
import re
import sys

# "git", then any settings such as "-C folder", then "push" or "reset" and the rest.
GIT = r"(?<![\w-])git(?:\s+-[Cc]\s+\S+|\s+-\S+)*\s+{}\b(.*)"


def options(text):
    """Return the words that start with a dash, such as -rf or --force."""
    return [word.strip("\"'()`") for word in text.split() if word.strip("\"'()`").startswith("-")]


def has_letter(words, letters):
    """Check for a short option, also inside a group: -rf has both r and f."""
    return any(re.fullmatch(r"-[A-Za-z]+", word) and set(letters) & set(word) for word in words)


def broken_rule(command):
    """Return the rule this command breaks, or None if it is allowed."""
    command = command.replace("\\\n", " ")  # a long command can be split over lines

    if re.search(r"(?<![\w-])sudo(?![\w-])", command):
        return "sudo is not allowed. It gives full control over the computer."

    if re.search(r"(?<![\w-])(curl|wget)\b[^;\n]*\|&?\s*(\S*/)?(env\s+)?(ba|z)?sh\b", command):
        return "curl or wget piped into a shell is not allowed. It runs code nobody has read."

    # Look at each command on its own: "a && b; c" is three commands.
    for part in re.split(r"[;&|\n]", command):
        found = re.search(r"(?<![\w-])rm\s+(.*)", part)
        if found:
            words = options(found.group(1))
            recursive = has_letter(words, "rR") or "--recursive" in words
            if recursive and (has_letter(words, "f") or "--force" in words):
                return "rm -rf is not allowed. It deletes whole folders without asking."

        found = re.search(GIT.format("push"), part)
        if found:
            words = options(found.group(1))
            if has_letter(words, "f") or any(word.startswith("--force") for word in words):
                return "git push --force is not allowed. It can overwrite the history on GitHub."

        found = re.search(GIT.format("reset"), part)
        if found and "--hard" in options(found.group(1)):
            return "git reset --hard is not allowed. It throws away uncommitted changes."

    return None


def main():
    try:
        command = json.load(sys.stdin)["tool_input"]["command"]
        rule = broken_rule(command)
    except Exception as problem:
        # If the guard cannot read the command, it is safer to stop.
        rule = f"the safety check could not read this command ({type(problem).__name__})."
    if rule:
        print(f"Blocked: {rule}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
