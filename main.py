#!/usr/bin/env python3
"""Indonesia in One Line -- make.fun entry.

Running this program produces the entry file the competition scores:
one line promoting Indonesia to the world, vivid enough to make a
reader want to book a flight. The file lands at /output/entry.txt,
or at $MAKEFUN_OUTPUT_DIR/entry.txt when set.
"""

import os

# Three hooks in one line: scale (17,000 islands), one iconic image
# (Borobudur sunrise), one taste (rendang).
ENTRY = "Indonesia: 17,000 islands, one sunrise over Borobudur, rendang worth the flight alone — come for the beaches, stay because your heart refuses to leave."


def entry_text():
    """Return the exact text that is submitted as the entry."""
    return ENTRY


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
