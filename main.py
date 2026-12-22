"""Printer's confession, delivered as a single line of text."""

from pathlib import Path
import os

CONFESSION = (
    "I jammed on page 47 of your thesis at 2:58 a.m. because you called me "
    "'the cheap one' in front of the scanner, and she's still telling the shredder."
)
LIMIT = 160


def destinations():
    places = [Path("/output")]
    override = os.getenv("MAKEFUN_OUTPUT_DIR")
    if override:
        places.append(Path(override))
    places += [Path("output"), Path.cwd()]
    ordered = []
    for place in places:
        if place not in ordered:
            ordered.append(place)
    return ordered


def deliver(text):
    for folder in destinations():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            pass
    return None


def run():
    line = CONFESSION.strip()
    assert "\n" not in line
    assert 0 < len(line) <= LIMIT
    assert line.startswith("I jammed on page 47")
    assert line.endswith("telling the shredder.")
    written = deliver(line)
    where = written if written is not None else "nowhere writable"
    print(f"entry ready: {len(line)} characters -> {where}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
