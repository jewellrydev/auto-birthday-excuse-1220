"""One-line excuse for forgetting a birthday.

The entry hinges on a gift hidden so thoroughly in March that its
owner forgot the hiding place, wrongly blamed a friend for taking
it, and only rediscovered it beside a cake in the freezer. The
friend's revenge is charging for basic reminders afterwards, which
turns a simple apology into a small, lasting financial penalty.
"""

import os

LINE = "I remembered in March, hid your gift so well I accused Priya of stealing it, then found it yesterday in my freezer beside your cake — Priya now charges me $20 to remind me of my own name."

OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    write_entry()
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
