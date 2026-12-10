"""Emit a single real-life error message for the bounty entry."""

import os

CHAR_LIMIT = 180
WORD_LIMIT = 25
OUTPUT_PATH = "/output/entry.txt"

NOTICE = (
    "Error 0x51A: since 9:12 I have reheated this coffee 4 times "
    "at 90 seconds each, and the microwave has filed it as a dependent."
)


def check_limits(text):
    if len(text) > CHAR_LIMIT:
        raise ValueError("entry exceeds the character limit")
    if len(text.split()) > WORD_LIMIT:
        raise ValueError("entry exceeds the word limit")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence")


def main():
    check_limits(NOTICE)
    folder = os.path.dirname(OUTPUT_PATH)
    os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(NOTICE + "\n")


if __name__ == "__main__":
    main()
