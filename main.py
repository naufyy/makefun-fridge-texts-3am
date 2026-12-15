"""The Chocolate Behind the Pickles.

One line a fridge would text its owner at 3am, written to /output/entry.txt.
The fridge has watched the good chocolate get hidden behind the pickles
once too often, and tonight it finally says something.
"""

import os

ENTRY = (
    "It's 3am and you moved the good chocolate behind the pickles again. "
    "I watched the whole thing. "
    "The pickles have questions, and frankly so do I."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
