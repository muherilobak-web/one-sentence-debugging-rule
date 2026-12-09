#!/usr/bin/env python3
"""Write the one-sentence debugging rule to entry.txt."""

import os
import stat

RULE = "Freeze every flaky, unreproducible bug by capturing its random seed, all inputs, and clock, then replay that exact recording until the failure turns deterministic."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RULE)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
