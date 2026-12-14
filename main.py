#!/usr/bin/env python3
"""Write one late excuse to /output/entry.txt (stdlib only)."""
import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry I'm late — my neighbour's toddler hid my left shoe in her "
    "toy oven, and she released it only for two stickers, a juice box, "
    "and an apology to the oven."
)
MAX_CHARS = 160


def main() -> int:
    if not (1 <= len(ENTRY) <= MAX_CHARS) or not ENTRY.strip():
        print(f"entry fails the 1-{MAX_CHARS} character gate", file=sys.stderr)
        return 1
    if ENTRY.count(".") + ENTRY.count("!") + ENTRY.count("?") != 1:
        print("entry must be a single sentence", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip() or "\n" in ENTRY:
        print("entry must be one trimmed line, no trailing newline", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write the file only; never remove the output directory itself.
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
