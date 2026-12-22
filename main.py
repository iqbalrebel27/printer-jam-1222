#!/usr/bin/env python3
"""Mrs. Delgado's Empanadas - one-line printer excuse entry.

Writes the single entry line to entry.txt in the first writable
candidate location and echoes it to stdout.
"""

import sys
from pathlib import Path

ENTRY = (
    "I stopped at page 12 because Mrs. Delgado from 3B pays me in "
    "empanadas to cool six more in my output tray, and your résumé "
    "now smells like beef."
)

LIMIT = 160


def candidate_paths():
    script_dir = Path(__file__).resolve().parent
    seen = []
    for base in (Path.cwd(), script_dir, Path("/tmp"), Path.home()):
        target = base / "entry.txt"
        if target not in seen:
            seen.append(target)
    return seen


def main():
    line = ENTRY.strip()
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    if len(line) > LIMIT:
        raise SystemExit(f"entry is {len(line)} chars, over the {LIMIT} limit")
    if len(line) >= 2 and line[0] == line[-1] and line[0] in "\"'":
        raise SystemExit("entry must not be wrapped in quotes")

    if not line:
        raise SystemExit("entry must not be empty")

    payload = line + "\n"
    written = []
    errors = []
    for target in candidate_paths():
        try:
            target.write_text(payload, encoding="utf-8")
            # Read back and require an exact single-line match before
            # counting this location as a successful delivery.
            if target.read_text(encoding="utf-8") != payload:
                errors.append(f"{target}: read-back mismatch")
                continue
            written.append(str(target))
        except OSError as exc:
            errors.append(f"{target}: {exc}")

    if not written:
        raise SystemExit("could not write entry.txt anywhere: " + "; ".join(errors))

    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
