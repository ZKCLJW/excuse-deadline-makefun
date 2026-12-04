"""One deadpan line explaining a missed deadline.

The program holds a single excuse, checks that it fits the competition
gate (plain text, 1 to 280 characters, no exclamation mark, no stray
whitespace at either end), and writes it to ``entry.txt`` inside the output directory.

Only the Python standard library is used. There is no randomness, no
clock, and no network access, so repeated runs produce the same file
byte for byte.
"""

import os
import sys

# The excuse itself. One sentence, flat tone, one ordinary detail.
EXCUSE = (
    "I had the draft ready at nine, but the VPN dropped during the "
    "save and the autosave kept the version from Tuesday."
)

MAX_LENGTH = 280


def gate_ok(text):
    """Return True when *text* satisfies the competition's gate."""
    if not text:
        return False
    if text != text.strip():
        return False
    if len(text) > MAX_LENGTH:
        return False
    # The judge rewards a flat, deadpan tone: an exclamation mark would
    # break it, so the line must contain none.
    if "!" in text:
        return False
    return True


def output_folder():
    """Resolve where entry.txt goes: env override, else /output."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return folder


def main():
    if not gate_ok(EXCUSE):
        print("error: excuse fails the 1-280 character gate", file=sys.stderr)
        return 1

    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE)

    print("wrote %s (%d characters)" % (target, len(EXCUSE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
