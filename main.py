#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes one funny line about a phone dying at 1% battery to
/output/entry.txt (the file the make.fun gate checks: UTF-8 text
of 1 to 140 characters).

The joke: at 1% you stop using the phone and start handling it
like a sleeping baby you are terrified of waking.
"""

import os
import sys

# Tightened after the first passing run (123 -> 103 chars): "battery",
# "the" and "please," were padding before the punchline; the rule of
# three now lands in one breath, ending on "check the time".
LINE = (
    "At 1%, I treated my phone like a sleeping baby: "
    "dim lights, no sudden moves, and nobody check the time."
)


def output_path() -> str:
    """Where the entry goes: /output/entry.txt, overridable for local tests."""
    return os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> int:
    # Guard the gate: one line, non-empty, and 1-140 characters
    # counting the trailing newline, so a wording slip fails loudly
    # here instead of silently at grading time.
    line = LINE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) + 1 <= 140, (
        f"entry is {len(line) + 1} chars with newline, gate allows 1-140"
    )
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
