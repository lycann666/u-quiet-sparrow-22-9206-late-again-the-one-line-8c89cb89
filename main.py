"""Late Again: The One-Line Excuse Contest.

Writes one funny excuse for being late (at most 160 characters)
to /output/entry.txt, as the competition requires.
"""

import os

LINE = (
    "I arrived at 8:52, went for coffee to celebrate, "
    "and re-entered the timeline at 9:07."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as entry:
            entry.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as entry:
            entry.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
