#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes one line of advice for starting over to /output/entry.txt.
Pure Python standard library; no third-party dependencies.
"""

from pathlib import Path

ENTRY = (
    "Do one small thing today that your future self will thank you for, "
    "then do it again tomorrow."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    """Check that the entry is exactly one clean sentence of sane length."""
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text:
        raise ValueError("entry must fit on a single line")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry length out of range")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
