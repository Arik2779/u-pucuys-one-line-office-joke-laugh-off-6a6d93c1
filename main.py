#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — writes one original office joke to /output/entry.txt."""

import os

JOKE = "We switched to hot-desking, so now nobody knows where anyone sits \u2014 especially the manager looking for someone to blame."

OUTPUT_PATH = "/output/entry.txt"

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(text):
    """Gate: 1-200 characters, exactly one line, not whitespace-only."""
    if not isinstance(text, str):
        raise SystemExit("invalid entry: not text")
    if len(text) < MIN_LENGTH or not text.strip():
        raise SystemExit("invalid entry: empty or whitespace-only")
    if len(text) > MAX_LENGTH:
        raise SystemExit(
            "invalid entry: %d characters, over the %d limit"
            % (len(text), MAX_LENGTH)
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("invalid entry: must be exactly one line")
    if any(ord(ch) < 32 and ch not in ("\t",) for ch in text):
        raise SystemExit("invalid entry: contains control characters")
    return True


def main():
    validate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    print("wrote %d characters to %s" % (len(JOKE), OUTPUT_PATH))


if __name__ == "__main__":
    main()
