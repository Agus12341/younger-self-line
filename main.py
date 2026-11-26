#!/usr/bin/env python3
"""Write the one line to your younger self to entry.txt."""

import os

# One line told to a younger self, not a slogan: picked from five
# drafts judged pairwise on the kit's criteria (a line actually
# addressed to a younger self first, then something only this
# person's older self could say from a life actually lived, landing
# in one breath in a real voice, carrying a turn or image that
# stays after one reading, and honest and specific enough to sting
# a little). The winner is about a grandfather's boring questions,
# and the turn is the price of the answers once nobody alive still
# has them. The gate checks entry.txt as UTF-8 text of 1 to 200
# characters: this line is 127 code points, 128 with its trailing
# newline (verified by a local run, byte for byte against the
# winning draft).
TEXT = "Call Grandad and ask him the boring questions now; in twenty years you would pay real money for answers nobody alive still has."

# Gate guard: the sealed scorer only takes 1 to 200 characters, so
# refuse to write anything outside that window.
MAX_CHARS = 200
assert 1 <= len(TEXT) <= MAX_CHARS, "entry line outside the gate"


def write_entry(out_dir: str) -> None:
    """Write the line, with its trailing newline, into out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
