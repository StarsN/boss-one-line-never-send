"""Write one line to a boss you'd never send, to the entry file.

The line is a single sentence, 1-200 characters, no trailing newline.
"""

import os
import sys

LINE = (
    "Per my last email: your 5:58 p.m. Friday 'quick question' became a "
    "meeting, a thread and a deck, and the answer is still sitting in "
    "the doc I sent Tuesday."
)

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> None:
    if not (MIN_CHARS <= len(LINE) <= MAX_CHARS) or not LINE.strip():
        print(f"line fails the gate: {len(LINE)} characters", file=sys.stderr)
        raise SystemExit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
