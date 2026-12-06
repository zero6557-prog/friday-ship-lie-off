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


def main() -> None:
    length = len(LINE)
    assert 1 <= length <= 140, f"line must be 1-140 characters, got {length}"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
