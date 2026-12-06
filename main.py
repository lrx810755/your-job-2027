"""One-line make.fun entry for "Your Job in 2027: The Sharpest Line".

Running this script drops the entry line into entry.txt and nothing else:
no trailing newline, so the file holds exactly the line below.
"""

import os
from pathlib import Path

# The entry line runs 123 characters (125 bytes in UTF-8); the brief allows 1-140.
# It is kept in two halves so the source stays easy to scan.
ENTRY_HEAD = "By 2027, the junior developer's job is no longer writing code \u2014 "
ENTRY_TAIL = "it's apologising to the AI for the code it wrote yesterday."
ENTRY_LINE = ENTRY_HEAD + ENTRY_TAIL

# Verified by running this script: entry.txt holds exactly 125 bytes, no newline.
# One specific job, one real detail of that work, and the twist lands in a
# single beat: the junior developer now apologises to the AI.


def main():
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
