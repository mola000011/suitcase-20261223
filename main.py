#!/usr/bin/env python3
"""One line from the suitcase after the trip.

The suitcase itself speaks: left by the door, unopened for a week
after the trip, still smelling of it.
"""

import os

LINE = "A week by the door, unopened, and I still smell like the trip. Open me or admit you're never going back."
# 104 characters: inside the 1-160 limit, one sentence of accusation,
# one of ultimatum. No travel cliches, just the suitcase calling it out.


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
