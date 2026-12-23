#!/usr/bin/env python3
"""Generate the make.fun bounty entry for
u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.

Writes the single entry line (plus a trailing newline) to entry.txt.
Stdlib only, deterministic.

Why this line works, in my view: the elevator is not broken, it is
keeping accounts. Every machine that carries people all day collects
small insults it cannot answer: buttons mashed for fun, doors held
open with a shoulder, the alarm treated as a toy because it makes a
noise and brings adults running. Thirty-one false alarms is not an
accident, it is a hobby, and the dinosaur shoes make the culprit
impossible to mistake for anyone else in the building. So the revenge
has to be elevator-shaped: no chase, no speech, just one long pause
between floors where nobody can leave and the boy who cried emergency
finally has to sit inside one of his own. The gate below protects
that timing. It checks the length and the single-line shape before
anything is written, then reads the file back byte for byte, so the
excuse lands exactly as rehearsed, deadpan, between floors.
"""

import os
import sys

ENTRY = (
    "I stopped between 4 and 5 because the kid in dinosaur shoes has "
    "hit my alarm 31 times since March, and today the emergency is "
    "that he has to wait."
)

MAX_CHARS = 160


def resolve_output_dir():
    """Return the output directory to use.

    Priority: MAKEFUN_OUTPUT_DIR env var, then /output if writable,
    otherwise ./output.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    # Pre-write gate: content must be 1-160 chars and exactly one line.
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        print(
            "ERROR: entry must be 1-%d chars, got %d chars"
            % (MAX_CHARS, len(ENTRY)),
            file=sys.stderr,
        )
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("ERROR: entry must be exactly one line", file=sys.stderr)
        return 1

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    content = ENTRY + "\n"
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    os.chmod(out_path, 0o644)

    # Post-write verification: read the file back as bytes and compare
    # exactly against the intended content (ENTRY + newline, utf-8).
    expected = content.encode("utf-8")
    with open(out_path, "rb") as f:
        actual = f.read()
    if actual != expected:
        print(
            "ERROR: post-write verification failed for %s: "
            "expected %d bytes, got %d bytes; content mismatch"
            % (out_path, len(expected), len(actual)),
            file=sys.stderr,
        )
        return 1

    print("Wrote %s (%d chars + newline)" % (out_path, len(ENTRY)))
    print(
        "Verified %s: %d bytes, byte-identical to intended content"
        % (out_path, len(actual))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
