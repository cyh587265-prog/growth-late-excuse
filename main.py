"""Write the one-line entry for the excuse-for-being-late bounty.

The program is intentionally deterministic: it emits the same UTF-8
line on every run and checks the competition's size limit first.
"""

import os
from pathlib import Path


ENTRY = (
    "Sorry I'm late — my train stopped between stations, my phone "
    "chose that moment to update, and I've been rehearsing this "
    "apology ever since."
)
MAX_CHARACTERS = 140


def validate(entry: str) -> None:
    """Fail locally if the line ever drifts outside the gate."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) > MAX_CHARACTERS:
        raise ValueError("entry exceeds the character limit")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
