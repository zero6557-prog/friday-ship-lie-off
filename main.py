"""The Friday Ship Lie-Off — make.fun entry.

Writes one line (at most 140 characters) to /output/entry.txt:
the most convincing lie a developer tells themselves right
before shipping on a Friday.

The output directory defaults to /output, as the grader runs it.
Set MAKEFUN_OUTPUT_DIR to redirect it when testing locally.
"""

import os

LINE = "Ship it, it's Friday — the config change is too small to break anything, and Monday me can deal with it."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate_line(line: str) -> int:
    """Check the entry line against the bounty gate; return its length.

    Gate: UTF-8 text of 1-140 characters, not only whitespace.
    """
    length = len(line)
    assert 1 <= length <= 140, f"line must be 1-140 characters, got {length}"
    assert line.strip(), "line must not be only whitespace"
    return length


def main() -> int:
    validate_line(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify what landed on disk is exactly the entry line.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the entry line"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
