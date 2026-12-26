#!/usr/bin/env python3
"""Blame the Robot: mince pie excuse entry for make.fun (one line, <=160 chars).

The robot logs the crime, then outs Dad as Santa's coach.
"""
import os

ENTRY = "Log 06:04: I ate Gerald's mince pie; my audio archive proves Dad coached Santa."
MAX_CHARS = 160


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as h:
        h.write(ENTRY)
    print(ENTRY)
    assert 1 <= len(ENTRY) <= MAX_CHARS
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
