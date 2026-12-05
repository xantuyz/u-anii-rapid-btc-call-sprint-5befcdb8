#!/usr/bin/env python3
"""Write one sharp Bitcoin price call to /output/entry.txt.

Rapid BTC Call Sprint: after the drop below $46,000.
Deterministic, stdlib only, no network, no randomness, no time.
"""

import os

LINE = "Record ETF outflows leave $44k holder support exposed, sending BTC back to $42k by Monday's US close."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    assert len(LINE.encode("utf-8")) <= 160, "line must be 1-160 bytes"
    assert LINE.strip(), "line must not be empty"
    assert "\n" not in LINE, "line must be a single line"

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
