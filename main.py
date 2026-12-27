#!/usr/bin/env python3
"""Write the smoke detector's one-line restaurant review."""

import os
from pathlib import Path

ENTRY = (
    "One star: garlic bread cremated, I screamed through dinner, and the "
    "chef fanned me with a tea towel like I was the emergency. "
    "Wouldn't return, but I live here."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError(f"Entry must be 1-180 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line")
    if ENTRY != ENTRY.strip() or "  " in ENTRY:
        raise ValueError("Entry must not have padding or double spaces")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
