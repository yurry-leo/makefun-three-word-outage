#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert.

Writes one line to /output/entry.txt. Limit: 140 characters.
Format: three-word alert plus a short parenthetical cause.
"""

import os
import sys

# Three words of alert, then the three details every on-call engineer
# dreads in combination: Friday, 4:59 p.m., and "one tiny change."
MESSAGE = "Prod Is Down (Friday, 4:59 p.m., someone said 'one tiny change')"


def output_path() -> str:
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = MESSAGE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 140, f"entry is {len(line)} chars, gate allows 140"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
