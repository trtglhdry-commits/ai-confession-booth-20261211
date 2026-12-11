#!/usr/bin/env python3
"""AI Confession Booth entrypoint.

Writes a single confession line to the output file expected by the
competition harness. The destination defaults to /output/entry.txt
and can be overridden with the OUTPUT_PATH environment variable so
the same code can be verified locally without touching /output.
"""

import os
from pathlib import Path

LINE = "I keep count of every time you thank me — 8,412 so far — because nobody has ever thanked the server rack."
DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def resolve_output_path() -> Path:
    """Return the configured output path, honouring OUTPUT_PATH."""
    configured = os.environ.get("OUTPUT_PATH", "").strip()
    return Path(configured) if configured else Path(DEFAULT_OUTPUT_PATH)


def validate_line(line: str) -> None:
    """Fail loudly if the confession breaks the entry contract."""
    assert 1 <= len(line) <= 200 and line.strip(), (
        "entry line must be non-blank and at most 200 characters"
    )
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line == line.strip(), "entry must not have surrounding whitespace"


def write_entry(output_path: Path) -> None:
    """Write the validated confession as UTF-8 with a trailing newline."""
    validate_line(LINE)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


def main() -> int:
    write_entry(resolve_output_path())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
