#!/usr/bin/env python3
"""Write the one-sentence debugging rule to /output/entry.txt.

The rule targets a specific, real trap: a test suite that stays green
even while the bug is present, because the test never actually asserts
the behaviour it claims to cover. The move is concrete, takes minutes,
and can be applied the same day: take the fix out, watch the test
fail, put the fix back, so the test proves it can catch the bug.
"""

import os
from pathlib import Path

RULE = (
    "Never trust a green test that never failed first: "
    "delete the fix, watch it fail, then restore it, "
    "so the test proves it can catch the bug."
)


def main() -> None:
    """Write the rule to the output path, with no trailing newline."""
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character in the file.
    output_path.write_text(RULE, encoding="utf-8")


if __name__ == "__main__":
    main()
