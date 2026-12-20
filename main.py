"""One-line fridge complaint at 2 AM: writes the entry text to /output/entry.txt."""

import os

LINE = (
    "It's 2 AM: nine days I've kept your leftovers alive, and still you "
    "only visit to ask my light whether you're hungry."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
