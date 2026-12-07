#!/usr/bin/env python3
"""Doomsday prediction entry for make.fun.

Writes a single line naming the day the world ends and a short funny
reason to /output/entry.txt. Deterministic, standard library only, no
network access, no randomness, and no reads outside this repository.
"""

import os

LINE = (
    "December 31, 2032: the world ends at midnight when the universe's "
    "free trial expires and nobody remembered the password to renew it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
