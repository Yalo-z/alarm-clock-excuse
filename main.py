#!/usr/bin/env python3
"""Write one funny alarm-clock excuse to the make.fun output file."""

import os
from pathlib import Path

# Candidate lines considered (only the selected one is emitted):
# - snooze-button restraining order
# - dead battery at 6:59 after being launched into the laundry basket
# - smothered under the pillow by its own snooze button
# - hiding under the bed after yesterday's 7 A.M. throwing incident
# Selected: the witness-protection twist is the sharpest and most quotable.
ENTRY = (
    "Sorry, I was in witness protection — yesterday you threw me across "
    "the room for ringing at 7 A.M., so today I chose survival over your job."
)


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(ENTRY)}")
    if not ENTRY.strip() or ENTRY != ENTRY.strip():
        raise ValueError("entry must not be blank or padded with whitespace")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
