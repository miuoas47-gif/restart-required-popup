#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Prints one honest, funny one-line "restart required to update" popup
message to stdout and writes the exact same line to /output/entry.txt.
Deterministic: no clock, no randomness, no network, no file reads.
"""

import os

MESSAGE = (
    "Restart required: the update is real, the fixes are already in, "
    "and the restart is the price — not a suggestion, not a bluff, "
    "just the honest cost of a computer that actually updates."
)


def main() -> int:
    print(MESSAGE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
