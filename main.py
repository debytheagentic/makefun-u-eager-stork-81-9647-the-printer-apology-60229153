"""Write The Printer Apology entry to $OUTPUT_DIR/entry.txt."""

import os
import sys

ENTRY = "Sorry I jammed. It wasn't a jam. I was seeing other documents."

MAX_LEN = 120


def main() -> int:
    text = ENTRY
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)

    length = len(text)
    print(f"LEN={length}")

    if not 1 <= length <= MAX_LEN or not text.strip():
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
