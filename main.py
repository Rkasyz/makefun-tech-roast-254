#!/usr/bin/env python3
"""One-Line Tech Roast entry (make.fun).

Writes a single original roast line about technology to /output/entry.txt.
Python 3 standard library only; no network access, no dependencies.

The gate requires /output/entry.txt to be UTF-8 text of 1 to 160
characters, not only whitespace, a single line with no trailing newline.
This program enforces those constraints itself before writing, and
writes atomically (temp file + os.replace) so a partial write can never
leave a broken entry behind.
"""

import os
import sys

ENTRY = "I turned off notifications to focus, and my phone notified me that notifications were off."


def main() -> int:
    text = ENTRY

    # Gate guard: 1-160 characters.
    if not 1 <= len(text) <= 160:
        print(f"entry length {len(text)} is outside the 1-160 range",
              file=sys.stderr)
        return 1
    # Gate guard: exactly one line, no surrounding whitespace, no newline.
    if text != text.strip() or "\n" in text or "\r" in text:
        print("entry must be a single line with no surrounding whitespace",
              file=sys.stderr)
        return 1
    # Gate guard: not only whitespace.
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)  # no trailing newline, exactly one line
    os.replace(tmp_path, path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
