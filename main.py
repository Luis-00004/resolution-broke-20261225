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


def main() -> int:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
