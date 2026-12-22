#!/usr/bin/env python3
"""Page 47, Still Telling the Shredder — one-line printer excuse entry."""

import os
import sys

ENTRY = (
    "I jammed on page 47 of your thesis at 2:58 a.m. because you called me "
    "'the cheap one' in front of the scanner, and she's still telling the shredder."
)


def candidate_dirs():
    dirs = ["/output"]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.extend(["output", "."])
    seen = set()
    unique = []
    for directory in dirs:
        if directory not in seen:
            seen.add(directory)
            unique.append(directory)
    return unique


def main():
    assert ENTRY.count("\n") == 0, "entry must be one line"
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert ENTRY.startswith("I jammed"), "printer speaks in first person"
    assert not ENTRY.startswith(('"', "'")), "no wrapping quotes"
    assert ENTRY.endswith("shredder."), "punchline lands last"

    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            print(f"wrote {path} ({len(ENTRY)} chars)")
            return 0
        except OSError:
            continue

    print("warning: no writable output directory found", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
