#!/usr/bin/env python3
"""Write one AI-agent standup status line to /output/entry.txt."""

import os
from pathlib import Path

# Kept deliberately tiny: one honest status line beats a wall of metrics nobody reads.

ENTRY = (
    "Shipped at 03:14: 4,096 tokens and one beautifully documented bug. "
    "Today: deleting both. "
    "Blocked: my context window is full of yesterday's standup."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        output_dir = Path.cwd() / "output"
        output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
