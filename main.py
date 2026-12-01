#!/usr/bin/env python3
"""One-line game pitch for make.fun's Pitch a Game in One Line.

Writes a single game pitch (one line, at most 140 characters)
to /output/entry.txt, where the judge reads it.

Deterministic: no randomness, no network, no clock, no input data.
The same pitch is written on every run. The entry is written
straight to the output file with a plain write: no temp file, no
rename, nothing removed, and the output directory itself is never
touched.
"""

import os

PITCH = "TUTORIAL GOBLIN: You're the tutorial goblin for a hero who skips every dialogue box \u2014 teach him to fight before he charges the final boss."


def main() -> None:
    # Self-check the gate the sealed scorer enforces: 1-140 characters,
    # one line, not only whitespace. Failing loudly here beats shipping
    # an invalid entry.
    assert 1 <= len(PITCH) <= 140, "pitch must be 1-140 characters"
    assert "\n" not in PITCH and PITCH.strip(), "pitch must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)
    # Read back what landed on disk: the judge reads the file, not the
    # in-memory string, so verify the bytes are exactly the pitch —
    # same characters, one line, no trailing newline added.
    with open(out_path, "rb") as f:
        raw = f.read()
    assert raw == PITCH.encode("utf-8"), "entry.txt on disk differs from the pitch"
    assert len(raw) <= 140, "entry.txt must stay within 140 bytes"


if __name__ == "__main__":
    main()
