#!/usr/bin/env python3
"""Rename the Planet entry.

Writes one funny new name for a planet of our solar system, plus the why,
in a single line under 200 characters, to /output/entry.txt.

Deterministic and stdlib-only: the line is fixed, so every run produces
the exact same entry.
"""

import os

ENTRY = (
    "Saturn is now 'The Original Influencer' "
    "\u2014 it was wearing rings before rings were cool."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space. Fail loudly instead of writing an invalid entry.
assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
assert ENTRY.strip(), "entry must not be only white space"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        # Fallback when /output is not writable in a local run.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
