"""The 3 A.M. Refactor Commit Message, in One Line.

Writes a single funny commit message — the line an AI agent leaves
after a refactor nobody asked for at 3 a.m. — to entry.txt.
One sentence, 25 words, 141 characters: cheerful, certain, and
slightly alarming about what it touched.
"""

import os
import sys

LINE = (
    "refactor: renamed every variable to what it actually does at 3 a.m., "
    "so good luck finding anything, but the code finally tells the truth now."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    sys.stdout.write(LINE + "\n")


if __name__ == "__main__":
    main()
