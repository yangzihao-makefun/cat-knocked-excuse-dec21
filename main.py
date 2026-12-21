#!/usr/bin/env python3
"""The cat's excuse for knocking it over, one line.

No apology, pure promotion logic: the object was not
knocked off, it was promoted to the floor where gravity
could appreciate it properly. Smug, unrepentant, and
exactly how a cat would file the incident report.
"""

import os

LIMIT = 280
LINE = ("I didn't knock it off; I promoted it to the floor, where "
        "gravity could finally appreciate it properly.")


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Revision pass Dec 21: incident report re-read for smug
# tone; output unchanged.
