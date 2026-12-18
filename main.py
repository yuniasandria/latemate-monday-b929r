#!/usr/bin/env python3
"""Write one late-to-work excuse line (max 160 chars) to entry.txt.

Output directory: $ENTRY_OUT, else $MAKEFUN_OUTPUT_DIR, else /output.
Standard library only; deterministic.
"""
import os
import pathlib
import sys

TEXT = (
    "LateMate writes boss-ready late excuses in 10 seconds: pick a tone, "
    "copy, send. 'My lift stopped at all 14 floors to collect Monday.' "
    "Download free."
)


def main() -> int:
    if "\n" in TEXT or not 1 <= len(TEXT) <= 160:
        print("invalid entry text", file=sys.stderr)
        return 1
    target = pathlib.Path(
        os.environ.get("ENTRY_OUT")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    target.mkdir(parents=True, exist_ok=True)
    path = target / "entry.txt"
    path.write_text(TEXT, encoding="utf-8")
    path.chmod(0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
