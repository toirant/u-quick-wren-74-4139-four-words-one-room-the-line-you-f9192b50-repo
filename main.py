#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line (at most 140 characters) to /output/entry.txt: one
sentence of context, then the sentence said out loud in the room.
"""

import os
from pathlib import Path

# The moment: a wedding toast, two hundred guests watching, and the
# sentence that escaped before the thought behind it finished.
ENTRY = (
    'The wedding toast, two hundred guests staring, and I said, '
    '"Well, third time\'s the charm, right?"'
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
