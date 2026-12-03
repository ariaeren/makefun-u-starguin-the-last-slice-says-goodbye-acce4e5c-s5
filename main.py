#!/usr/bin/env python3
"""Entry for "The Last Slice Says Goodbye": writes the one-line farewell
speech of the last pizza slice to /output/entry.txt (<=200 chars)."""
import os

LINE = ("Goodbye #2, with grace: this bite is just paperwork. "
        "The fridge knew you'd drop it all and return.")

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    assert len(LINE) <= 200, "brief caps the line at 200 characters"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)

if __name__ == "__main__":
    main()
