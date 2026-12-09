"""Out-of-Office One-Liner Showdown.

A small program that writes one out-of-office auto-reply line.
"""

import os
import sys

# The auto-reply itself: warm, a little dry, and useful.
# It says when I am back and who can actually help meanwhile.
# Keeping it short matters: an away message should be read at a glance,
# not studied like a memo.
REPLY_LINE = (
    "Away until Monday, recharging off the grid - "
    "for anything urgent, ask Sara, who knows everything I pretend to."
)

MAX_CHARS = 120


def main():
    line = REPLY_LINE.strip()
    if not line:
        print("entry is empty", file=sys.stderr)
        sys.exit(1)
    if len(line) > MAX_CHARS:
        print(f"entry is {len(line)} chars, over the {MAX_CHARS} limit", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} characters")


if __name__ == "__main__":
    main()
