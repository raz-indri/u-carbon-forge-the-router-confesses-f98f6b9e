"""The Router Confesses — one line from a home Wi-Fi router.

Writes a single-line excuse to /output/entry.txt: the router drops the
connection at the climax of a movie, and returns the favor.
"""

import os

LINE = (
    "I watched you skip the intro, rewind the kiss, and pause for snacks "
    "for two hours. At the climax I simply returned the favor: I paused you."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate wants 1-200 UTF-8 characters, one line, no trailing newline.
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars"
    assert "\n" not in LINE
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
