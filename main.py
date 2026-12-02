#!/usr/bin/env python3
"""One line, under 160 characters: the funniest excuse for being late to work. It must read like a real excuse someone would say to a boss, land its laugh on its own, and find a premise the rest of the field will not use — no alarm, no traffic, no dog.

The program writes exactly that text and nothing else to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

TEXT = "Sorry I'm late — my fridge held my keys hostage until I promised to stop buying vegetables I never eat."


def main():
    assert 1 <= len(TEXT) <= 159, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
