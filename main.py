#!/usr/bin/env python3
"""Write the one-line status update entry to entry.txt.

The sealed scorer checks that /output/entry.txt is UTF-8 text of
1 to 160 characters, not only white space. This program writes a
single deadpan sentence (89 characters) plus a trailing newline.
"""

import os
from pathlib import Path

LINE = (
    "Day three of the five-minute task: I backed up the empty file, "
    "then backed up the backup."
)
MAX_CHARS = 160


def validate(line: str) -> None:
    """Check the line against every gate condition before writing it."""
    assert 1 <= len(line) <= MAX_CHARS, (
        f"line must be 1-{MAX_CHARS} chars, got {len(line)}"
    )
    assert line.strip(), "line must not be only white space"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert line.endswith(".") and line.count(".") == 1, (
        "line must be a single sentence"
    )
    # Round-trip through UTF-8 so an unencodable character fails here,
    # not at write time.
    assert line.encode("utf-8").decode("utf-8") == line


def main() -> None:
    validate(LINE)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == LINE + "\n", "read-back does not match the intended line"
    print(f"Wrote {len(LINE)}-character line to {entry_path}")


if __name__ == "__main__":
    main()
