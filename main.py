"""Write the entry line to /output/entry.txt.

One line, at most 199 characters: a game character's Yelp-style review
of the player who controls them.
"""

import os

LINE = (
    "★☆☆☆☆ I'm a legendary dragonslayer, yet he makes me steal every spoon "
    "and carry 300 cheese wheels 'just in case.' My final boss is back pain."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
