#!/usr/bin/env python3
"""Write the one-line excuse for being late to /output/entry.txt.

Stdlib only. Writes exactly one line, no trailing newline.
"""

import os

LINE = "Sorry I'm late \u2014 the lift was fine, the stairs were fine, I just stood in the hallway deciding which one deserved me."


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
