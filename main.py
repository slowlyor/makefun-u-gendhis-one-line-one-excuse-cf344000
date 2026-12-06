#!/usr/bin/env python3
"""One Line, One Excuse — make.fun bounty entry.

Writes a single funny, believable sentence explaining why a game studio
has delayed its biggest game yet again. The line is a single sentence of
at most 200 characters. The program is deterministic,
uses only the Python standard library, and writes exactly one file:
entry.txt inside MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

LINE = (
    "We're delaying the launch because our lead playtester has beaten "
    "the final boss fourteen times, and the engine has now started "
    "filing bug reports against him."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
