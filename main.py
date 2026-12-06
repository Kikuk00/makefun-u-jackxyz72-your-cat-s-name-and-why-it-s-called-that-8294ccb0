"""make.fun entry: Your Cat's Name and Why It's Called That: One Line.

Writes a single line of plain text (the cat's name and the reason behind
it) to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

ENTRY = (
    "We call him Mayor because the first night he moved in, he marched "
    "straight onto the best chair in the house, surveyed the room, and "
    "never once asked permission."
)

assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
assert ENTRY.strip() == ENTRY, "entry must not have leading/trailing whitespace"
assert "\n" not in ENTRY, "entry must be a single line"

import os
from pathlib import Path


def main() -> None:
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    )
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        output_dir = Path("./output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
