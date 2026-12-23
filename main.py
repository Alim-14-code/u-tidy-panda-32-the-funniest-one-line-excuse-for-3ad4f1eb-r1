#!/usr/bin/env python3
"""
Entry generator for the funniest one-line excuse competition.

Writes the competition entry to a file and prints it to stdout.
Output path priority: OUTPUT env > MAKEFUN_OUTPUT_DIR/entry.txt > /output/entry.txt
"""

import os
from pathlib import Path


ENTRY: str = (
    "Sorry, running late: Miso is asleep on both my shoes, "
    "staring like I owe her rent, and moving her would void "
    "the treaty we signed in 2023."
)


def get_output_path() -> Path:
    """Determine the output file path based on environment variables."""
    if output_env := os.environ.get("OUTPUT"):
        return Path(output_env)
    if makefun_dir := os.environ.get("MAKEFUN_OUTPUT_DIR"):
        return Path(makefun_dir) / "entry.txt"
    return Path("/output/entry.txt")


def write_entry(output_path: Path) -> None:
    """Write the entry text with a trailing newline to the given path."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


def main() -> None:
    output_path = get_output_path()
    write_entry(output_path)
    print(ENTRY)


if __name__ == "__main__":
    main()