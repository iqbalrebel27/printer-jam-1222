"""Mom Is Grounding the Shoe — a printer explains the red ink."""

import os
from pathlib import Path

EXCUSE = (
    "I printed your report card in red because you hid my spare toner "
    "in a shoe, and your mother is currently grounding the shoe."
)
MAX_CHARS = 160
FILENAME = "entry.txt"


def candidate_folders():
    """Yield output folders in priority order, without duplicates."""
    raw = ["/output", os.environ.get("MAKEFUN_OUTPUT_DIR"), "output", "."]
    seen = set()
    for item in raw:
        if not item:
            continue
        folder = Path(item)
        key = str(folder)
        if key in seen:
            continue
        seen.add(key)
        yield folder


def save_line(line):
    """Write the excuse to the first folder that accepts it."""
    for folder in candidate_folders():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            destination = folder / FILENAME
            destination.write_text(line + "\n", encoding="utf-8")
            return destination
        except OSError:
            continue
    return None


def check_line(line):
    """Guard the format: single line, in limit, punchline intact."""
    assert "\n" not in line and "\r" not in line
    assert 0 < len(line) <= MAX_CHARS
    assert line.startswith("I printed your report card in red")
    assert "spare toner in a shoe" in line
    assert line.endswith("grounding the shoe.")
    return line


def main():
    line = check_line(EXCUSE.strip())
    saved = save_line(line)
    if saved is None:
        raise SystemExit("no writable output folder found")
    print(f"{len(line)} chars, saved to {saved}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
