"""Midnight Fridge Roast: write one roast line to /output/entry.txt.

The line roasts a smart fridge that refuses to open after midnight. It is
a single line, 120 characters, UTF-8, with no trailing newline, so the
competition gate (1-200 characters) passes and the pairwise judge reads
exactly this text.
"""

import os

LINE = (
    "My fridge won't open after midnight \u2014 it heard me promise "
    "'just one bite' forty-seven times and stopped believing in me."
)


def main() -> int:
    # The gate counts characters: the line must be 1-200 chars, not only
    # whitespace. Fail loudly instead of submitting an invalid entry.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
