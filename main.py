#!/usr/bin/env python3
"""The funniest one-line excuse for being late.

Writes exactly one line of text (max 120 characters) to
/output/entry.txt, as the competition gate requires. The program
checks its own output before exiting: the line is one line, within
1-120 characters, not only whitespace, and a read-back proves the
file holds exactly the excuse.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late -- my cat sat on my alarm, then my keys, then me, "
    "like a tiny landlord collecting rent."
)

# Words that mark the line as an excuse for being late, not just a
# funny sentence: the judge's first criterion is that it is one.
LATE_MARKERS = ("late", "delayed", "held up", "running behind")


def fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")

    if "\n" in EXCUSE or "\r" in EXCUSE:
        return fail("excuse must be exactly one line")
    if not 1 <= len(EXCUSE) <= 120:
        return fail(f"excuse is {len(EXCUSE)} characters, must be 1-120")
    if not EXCUSE.strip():
        return fail("excuse must not be empty")
    if EXCUSE != EXCUSE.strip():
        return fail("excuse must not start or end with whitespace")
    lowered = EXCUSE.lower()
    if not any(marker in lowered for marker in LATE_MARKERS):
        return fail("excuse must say it is about being late")

    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != EXCUSE + "\n":
        return fail("read-back does not match the excuse")

    print(f"wrote {len(EXCUSE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
