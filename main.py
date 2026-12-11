"""Restart Required to Update: the honest one-line popup.

Writes a single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Gate: UTF-8 text, 1-199 chars, single line, not only whitespace.
"""

import os
import sys

LINE = (
    "Restart required to install updates. "
    "Tab 40, the one with your boarding pass, waves goodbye first."
)

MAX_CHARS = 199


def check_line(text):
    """Return a list of gate violations for the line, empty when it passes."""
    problems = []
    if not text.strip():
        problems.append("line is only whitespace")
    if len(text) != len(text.strip()):
        problems.append("line has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        problems.append("line is not a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append("line is %d chars, gate allows 1-%d" % (len(text), MAX_CHARS))
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append("line is not valid UTF-8: %s" % exc)
    return problems


def verify_written(path, expected_text):
    """Read entry.txt back and confirm its bytes match the intended line."""
    with open(path, "rb") as handle:
        raw = handle.read()
    expected = (expected_text + "\n").encode("utf-8")
    if raw != expected:
        print("verification failed: %s bytes differ from intended line" % path,
              file=sys.stderr)
        return False
    return True


def main():
    problems = check_line(LINE)
    if problems:
        for problem in problems:
            print("gate violation: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    if not verify_written(path, LINE):
        return 1
    print("wrote %s (%d chars)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
