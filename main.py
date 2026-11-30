"""One-Line Tech Roast entry for make.fun.

Writes a single original one-liner to /output/entry.txt (or $OUTPUT_DIR).
Python 3, standard library only, no network, no input files.
"""

import os
import sys

ENTRY = "I turned off notifications to focus, and my phone notified me that notifications were off."


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 160):
        print(f"entry must be 1-160 characters, got {len(text)}", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text or "\r" in text:
        print("entry must be a single line with no surrounding whitespace", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 for ch in text):
        print("entry must not contain control characters", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")

    data = text.encode("utf-8")
    tmp = target + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, target)

    with open(target, "rb") as f:
        written = f.read()
    if written != data:
        print("verification failed: written bytes differ", file=sys.stderr)
        return 1
    if written.endswith(b"\n"):
        print("verification failed: entry must not end with a newline", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
