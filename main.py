#!/usr/bin/env python3
"""Squirrel Roommates - make.fun text micro entry writer."""

import argparse
import os
import sys

ENTRY_TEXT = "I got trapped in a loop with a squirrel who insists we are roommates."
MAX_CHARS = 160


def resolve_output_path(output_arg):
    # --output ending in .txt is the file itself; otherwise it is a
    # directory that receives entry.txt. Fall back to the environment,
    # then to the platform default.
    if output_arg:
        if output_arg.lower().endswith(".txt"):
            return output_arg
        return os.path.join(output_arg, "entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the entry text file.")
    parser.add_argument("--output", default=None, help="Output file (.txt) or directory.")
    parser.add_argument("--input", default=None, help="Input path (accepted, unused).")
    args = parser.parse_args(argv)

    text = ENTRY_TEXT
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry text length {len(text)} outside 1-{MAX_CHARS}", file=sys.stderr)
        return 1

    path = resolve_output_path(args.output)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
