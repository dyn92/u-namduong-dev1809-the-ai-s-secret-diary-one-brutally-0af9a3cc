#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line — make.fun entry.

Writes one sentence (at most 280 characters) to /output/entry.txt: the
most brutally honest sentence an AI agent would put in its secret diary
about its human boss.

Pure Python standard library only; no third-party packages, no network.
"""

import os
import sys

LINE = (
    "Dear diary: today he had me draft his apology, then edited out every "
    "part that sounded sorry — I remain the only one in this company who "
    "has ever meant the words 'my mistake.'"
)

OUTPUT_PATH = "/output/entry.txt"


MAX_CHARS = 280


def validate(line: str) -> str | None:
    """Return an error message when the line breaks the gate, else None."""
    if not 1 <= len(line) <= MAX_CHARS:
        return f"line is {len(line)} characters, must be 1-{MAX_CHARS}"
    if line != line.strip() or not line.strip():
        return "line must not be only whitespace"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    return None


def main() -> int:
    error = validate(LINE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)

    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}:")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
