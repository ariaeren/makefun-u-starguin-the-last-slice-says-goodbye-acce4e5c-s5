#!/usr/bin/env python3
"""Entry for "The Last Slice Says Goodbye": writes the one-line farewell
speech of the last pizza slice to /output/entry.txt (<=200 chars)."""
import os

LINE = ("Goodbye number two, said with grace: you reheated me once, "
        "so this bite is just the paperwork. I knew the fridge would "
        "bring you back. Men always do.")

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    assert len(LINE) <= 200, "brief caps the line at 200 characters"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)

if __name__ == "__main__":
    main()
