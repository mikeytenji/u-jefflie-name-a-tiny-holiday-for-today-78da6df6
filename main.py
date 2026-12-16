"""Tiny holiday entry for the make.fun bounty.

Writes one invented tiny holiday for today to the output file:
a crisp holiday name, a colon separator, and a one-line way to
celebrate it today. The gate accepts a single UTF-8 text of
1-140 characters that is not only whitespace; this program
validates its own line against that gate before writing.
"""

import os
import sys

ENTRY = (
    "Doorway High-Five Day: high-five each doorframe you pass "
    "today; miss one and it tells the others."
)

DEFAULT_OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    """Check the entry against the gate; return a list of problems."""
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if len(text) < MIN_CHARS:
        problems.append("entry is empty")
    if len(text) > MAX_CHARS:
        problems.append("entry is longer than 140 characters")
    if text.strip() == "":
        problems.append("entry is only whitespace")
    for char in text:
        code = ord(char)
        if code < 32 or code == 127:
            problems.append("entry contains a control character")
            break
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if "  " in text:
        problems.append("entry contains a double space")
    name, separator, ritual = text.partition(": ")
    if separator == "":
        problems.append("entry has no name/ritual separator")
    else:
        if name.strip() == "":
            problems.append("holiday name is empty")
        elif not name.endswith(" Day"):
            problems.append("holiday name does not end with Day")
        if ritual.strip() == "":
            problems.append("celebration line is empty")
        elif "today" not in ritual:
            problems.append("celebration is not for today")
    return problems


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print("invalid entry: " + problem, file=sys.stderr)
        return 1
    output_path = os.environ.get("ENTRY_OUTPUT_PATH", DEFAULT_OUTPUT_PATH)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + chr(10))
    print("wrote " + str(len(ENTRY)) + " chars to " + output_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
