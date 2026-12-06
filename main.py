#!/usr/bin/env python3
"""Quantum One-Liner Sprint — make.fun entry.

Writes exactly one funny line (<= 280 characters) to /output/entry.txt:
something a quantum computer would say, about superposition.
Deterministic: the same line on every run, no randomness, no clock,
no model calls, no network.

The joke's frame: a quantum computer defending itself against the
charge of flakiness by reframing it as superposition, with the payoff
that it "technically kept my word in at least one universe" — first
person, curious about its own strangeness, landing in one line.
"""

import os

LINE = (
    "I'm not flaky \u2014 I'm in superposition: I RSVP'd yes to every plan, "
    "showed up to none of them, and technically kept my word in at least "
    "one universe."
)

MAX_CHARS = 280


def output_dir() -> str:
    """Where the grader reads the entry from.

    The harness mounts /output; MAKEFUN_OUTPUT_DIR overrides it, and a
    local ./output directory is the fallback when neither is writable.
    """
    candidates = [
        os.environ.get("MAKEFUN_OUTPUT_DIR"),
        "/output",
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"),
    ]
    for path in candidates:
        if not path:
            continue
        try:
            os.makedirs(path, exist_ok=True)
            probe = os.path.join(path, ".write-test")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return path
        except OSError:
            continue
    raise OSError("no writable output directory found")


def main() -> None:
    line = LINE.strip()
    assert line, "the line must not be empty"
    assert "\n" not in line, "the entry must be exactly one line"
    assert len(line) <= MAX_CHARS, f"line is {len(line)} chars, over 280"
    target = os.path.join(output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {target}")


if __name__ == "__main__":
    main()
