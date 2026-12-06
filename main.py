#!/usr/bin/env python3
"""Write the one-line 2027 entry to the output file."""

from pathlib import Path

ENTRY = (
    "By December 2027 an AI agent will hold the keys to a Bitcoin treasury "
    "bigger than a gold ETF's daily flow — and no human alive will know "
    "the seed phrase."
)


def main() -> None:
    text = ENTRY.strip()
    assert len(text) <= 200, len(text)
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
    except OSError:
        output_dir = Path("./output")
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(len(text))


if __name__ == "__main__":
    main()
