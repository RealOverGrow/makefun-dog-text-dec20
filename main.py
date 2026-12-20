#!/usr/bin/env python3
"""The Cat Ate First - one text from a dog to its owner.

Gate (make.fun brief): /output/entry.txt, one line, 1-160 characters.
Delivery: writes ONLY to $OUTPUT_DIR/entry.txt (default /output).
Print alone is not delivery (Lesson 41), so the file write is the entry.
"""
import os

LINE = (
    "You fed the cat first at 6:02. 214 walks, zero complaints, "
    "and this is my thanks? I'm sitting on your good shoes until "
    "justice is served."
)


def main() -> None:
    assert LINE.isascii(), "entry must be ASCII"
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 160, f"gate: 1-160 chars, got {len(LINE)}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="ascii") as fh:
        fh.write(LINE + "\n")
    assert os.path.isfile(path), "entry.txt was not written"
    print(LINE)


if __name__ == "__main__":
    main()
