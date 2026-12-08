"""The Funniest Lazy One-Liner — make.fun entry.

Writes one joke about being lazy to /output/entry.txt.
"""

import os

LINE = "I started a journal about my laziness, but by page two I'd outsourced the writing to future me — and he quit on day one, citing burnout."
# The joke: starting a laziness journal is already peak lazy ambition, and the
# punchline is that even the lazier future self you delegate to quits — burnout
# from doing nothing is the twist that keeps it likably lazy, not try-hard.

OUTPUT_PATH = "/output/entry.txt"


def main():
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must be exactly one line"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
