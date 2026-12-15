#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one dry, needy, observant line."""

import os
from pathlib import Path

ENTRY = (
    "3am. I hid the last pizza slice behind the spinach like you asked. "
    "Your roommate's asleep — move quiet, accomplice, and don't slam me this time."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
