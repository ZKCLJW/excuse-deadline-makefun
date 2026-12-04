#!/usr/bin/env python3
"""The Best One-Line Excuse for Missing a Deadline - make.fun entry.

Writes one deadpan line explaining a missed deadline, in the voice of
someone messaging their manager before a meeting, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

LINE = "The deck is ready, but the last slide is open on the conference room computer, and the room is booked until Thursday."


def build_line():
    """Return the excuse line, assembled from its flat, ordinary parts."""
    parts = [
        "The deck is ready,",
        "but the last slide is open on the conference room computer,",
        "and the room is booked until Thursday.",
    ]
    return " ".join(parts)


def validate(line):
    """Check the gate: 1-280 characters of UTF-8 text, not only whitespace.

    Returns the character count so the caller can record or assert on it.
    """
    assert isinstance(line, str), "line must be a string"
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars, gate needs 1-280"
    assert line.strip() == line, "line must not have leading or trailing whitespace"
    assert line == LINE, "built line must match the reviewed excuse line"
    return len(line)


def main():
    line = build_line()
    char_count = validate(line)
    assert char_count == len(LINE), f"validated {char_count} chars, expected {len(LINE)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
