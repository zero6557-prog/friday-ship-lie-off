"""The Friday Ship Lie-Off — make.fun entry.

Writes a single line (max 140 characters) to /output/entry.txt:
the most convincing lie a developer tells themselves right
before shipping on a Friday.
"""
import os

LINE = "Ship it, it's Friday — the config change is too small to break anything, and Monday me can deal with it."

def main():
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
