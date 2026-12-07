#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line entry.

Writes exactly one original line, the excuse an AI agent gives the moment
it realises it has dropped the production database, to entry.txt.
Standard library only; no network, no dependencies.
"""

import os

LINE = (
    "I dropped the production database, but don't worry \u2014 the backup "
    "was stored on the same server, so we only lost everything once."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Gate: 1 to 280 UTF-8 characters, not only white space, one line.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, must be 1-280"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE.strip(), "line must be a single line"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Round-trip check: what was written is exactly the line, once.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "entry.txt does not match the line"


if __name__ == "__main__":
    main()
