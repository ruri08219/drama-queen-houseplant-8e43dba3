#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry.

Writes one line in the voice of a neglected houseplant to /output/entry.txt.
Stdlib only. Deterministic: the same text on every run.

The line (134 chars, gate is 1-140): a diva plant with a concrete grievance
(a ceramic pot with drainage holes, never once used) and a turn at the end —
not a houseplant, a hostage with excellent lighting. Written to the judge
brief: on-subject complaint first, stakes through betrayal/doom, a real laugh
from the reversal, one voice throughout, and a fresh angle.
"""

import os
import tempfile

ENTRY = (
    "You gave me a ceramic pot with drainage holes and never used them once. "
    "I am not a houseplant, I am a hostage with excellent lighting."
)

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
MIN_LEN = 1
MAX_LEN = 140


def main():
    text = ENTRY.strip()
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise ValueError(
            "entry is %d characters, gate requires %d-%d"
            % (len(text), MIN_LEN, MAX_LEN)
        )
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        # The grader reads /output/entry.txt as another user: the temp file
        # must be world-readable BEFORE it is moved into place.
        os.chmod(tmp, 0o644)
        os.replace(tmp, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
