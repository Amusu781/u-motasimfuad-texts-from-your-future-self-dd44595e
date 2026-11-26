#!/usr/bin/env python3
"""Texts From Your Future Self.

Writes a single funny text message, under 200 characters, that the
writer's future self sends back to them, to /output/entry.txt.
"""

import os
import shutil

MAX_CHARS = 200

LINE = "It's you from 2036. The plant died. The cactus died. Stop buying plants."

assert 1 <= len(LINE) <= MAX_CHARS and LINE.strip(), "line must be 1-200 non-blank chars"

OUT = os.environ.get("MAKEFUN_OUT", "/output")


def main():
    os.makedirs(OUT, exist_ok=True)
    for name in os.listdir(OUT):
        path = os.path.join(OUT, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
