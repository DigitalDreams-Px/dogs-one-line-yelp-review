#!/usr/bin/env python3
"""Entry program for "A Dog's One-Line Yelp Review" (make.fun).

Writes a single dog-authored Yelp review to the harness output path.
Pure Python standard library; the output is fully deterministic.
"""

# Writes the dog's one-line Yelp review to entry.txt in the output dir.
import os

# The entry text below is the dog's one-line Yelp review, verbatim.
REVIEW = (
    "The vet poked my butt and paid me off with a biscuit. "
    "Two stars \u2014 great biscuit, but I know what a bribe smells like."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
