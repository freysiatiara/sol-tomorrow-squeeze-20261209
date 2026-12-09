#!/usr/bin/env python3
"""Write the one-line SOL price call to entry.txt."""

import os
import re


ENTRY = (
    "SOL closes tomorrow at $64.80 as perp shorts trapped by today's "
    "6% squeeze off $58.58 must buy back through the $63.27 high."
)


def output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(name)
        if directory:
            return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def validate_entry(text):
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # Decimal points in prices are not sentence terminators.
    without_prices = re.sub(r"\$\d+\.\d+", "", text)
    if without_prices.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")


def main():
    validate_entry(ENTRY)
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
