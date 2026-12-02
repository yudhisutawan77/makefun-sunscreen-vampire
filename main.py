"""Sell Sunscreen to a Vampire — make.fun one-liner entry.

A single persuasive line of copy: sunscreen pitched to a vampire.
Python 3.13, standard library only, no network access.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

PITCH_LINE = (
    "SPF 5000 — so strong the sun filed a complaint. "
    "One dab and you can do brunch, beach days and dawn patrol: "
    "no sparkle, no smoke, no \"sorry, I'm allergic to daylight.\""
)


def pick_destination() -> Path:
    """Resolve where the entry text goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> ./entry.txt as a last resort.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        candidate = Path(entry_out)
        if candidate.suffix == ".txt" or candidate.is_file():
            return candidate
        return candidate / "entry.txt"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return Path(output_dir) / "entry.txt"

    return Path("/output/entry.txt")


def emit_entry(destination: Path) -> Path:
    """Write the pitch to *destination*, creating parents as needed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(PITCH_LINE + "\n", encoding="utf-8")
    return destination


def main(argv: list[str] | None = None) -> int:
    """Entry point: resolve the destination, write, echo to stdout."""
    _ = argv
    try:
        target = pick_destination()
    except OSError:
        target = Path.cwd() / "entry.txt"
    written = emit_entry(target)
    sys.stdout.write(PITCH_LINE + "\n")
    sys.stdout.write(f"wrote {written} ({len(PITCH_LINE)} chars)\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
