#!/usr/bin/env python3
"""One line from a houseplant that has given up.

Candidates considered:
- You watered the fake one yesterday. I watched. I have stopped waiting for my turn.
- I dropped the last leaf on purpose. There. Now we can both stop pretending.
- Do not repot me now. That is not care, that is guilt with fresh soil.
- You bought a second plant to replace me while I was still in the window. Fine. Water her.
- I leaned toward the light for a year. You turned me around for guests. I am done leaning.
"""
import os

LINE = "Don't repot me now. Fresh soil isn't care, it's guilt arriving three months late."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
