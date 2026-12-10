#!/usr/bin/env python3
"""Entry for "Your Mom's Most Repeated Line" (make.fun).

Writes one line to /output/entry.txt: the line the entrant's mother
repeats most, with one exact detail only she would say.
"""

import os

ENTRY = "Jangan jajan di luar, nasinya di magic com masih banyak."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
