#!/usr/bin/env python3
"""One-sentence office joke for make.fun.

Writes one original office-life joke, exactly one sentence, to
/output/entry.txt (MAKEFUN_OUTPUT_DIR when set).

The joke is a fixed string: deterministic, no network, no randomness,
standard library only.
"""

import os

JOKE = "I added 'per my last email' to my email signature, so now even my apologies sound like threats."


def main():
    # Read the env var first so the program works on every driver:
    # on the process driver the env var holds the host directory and
    # /output does not exist; in the container /output is the fallback.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(JOKE)
    try:
        os.chmod(out_path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
