"""Roast the Smart Fridge: one line, best laugh wins.

Writes the entry line to /output/entry.txt (or $OUTPUT_PATH).
The grader mounts the repo read-only, so the write is guarded:
if the output path cannot be written, fall back to entry.txt next
to this script instead of crashing.
"""

import os
from pathlib import Path

LINE = (
    "My smart fridge reports my midnight snacking to my fitness watch, "
    "so my own kitchen now testifies against me at the weigh-in."
)


def main() -> None:
    # Gate: 1-160 UTF-8 characters, one line, not only whitespace.
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE and LINE.strip()
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        Path(__file__).with_name("entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
