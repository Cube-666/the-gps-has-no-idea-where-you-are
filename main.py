"""Write one GPS joke line to /output/entry.txt.

The entry is a single spoken line: a calm navigation instruction that
quietly admits the unit has been bluffing since the highway.
"""

import os

JOKE = (
    "In 200 feet, turn left, then ask someone local where we are — "
    "I've been bluffing confidently since the highway."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Create the output directory and write the joke as UTF-8."""
    assert 1 <= len(JOKE) <= 200 and "\n" not in JOKE
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
