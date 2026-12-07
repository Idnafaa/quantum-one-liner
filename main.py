"""Quantum One-Liner Sprint entry.

Writes exactly one funny line, spoken by a quantum computer, to
/output/entry.txt.

The joke: the machine answers a human accusation (procrastination) with the
observer effect -- it was working and not working at once until the question
collapsed the superposition. No physics lecture, just the punchline.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280

LINE = (
    "I'm not procrastinating. I'm in a superposition of working and not "
    "working \u2014 and you just collapsed it by asking."
)


def main() -> None:
    # The gate requires one line of 1..280 characters, not only whitespace.
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE.strip(), "line must be a single line"
    assert len(LINE) <= MAX_CHARS, "line exceeds 280 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
