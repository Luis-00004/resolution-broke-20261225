#!/usr/bin/env python3
"""The Resolution I Already Broke: One Funny Line — Luis make.fun entry.

Writes one funny line (at most 160 characters) confessing a New Year's
resolution already broken, to $OUTPUT_DIR/entry.txt (default /output).
Pure Python standard library, fully deterministic.
"""

import os
import sys

LINE = (
    "I resolved to cancel every subscription, so I paid for an app "
    "that cancels subscriptions \u2014 and forgot to cancel that one."
)


MAX_CHARS = 160


def validate(line: str) -> None:
    """Guard the kit constraints before anything is written.

    The joke only lands if the confession itself breaks the
    resolution, so the text must stay a single non-empty line
    within the character cap; anything else is a build error,
    not something to silently truncate.
    """
    assert 1 <= len(line) <= MAX_CHARS, (
        f"line must be 1-{MAX_CHARS} chars, got {len(line)}"
    )
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line, "line must be a single line"


def main() -> int:
    validate(LINE)

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
