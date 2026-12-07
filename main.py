#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line Only: The Late-for-Work Excuse Contest"""
import os

TEXT = "Sorry I'm late — my smart fridge locked me out of the kitchen, and I had to negotiate my release with a toaster that only accepts compliments."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
