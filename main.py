#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes one line to /output/entry.txt: the note a neglected
houseplant leaves for the person who forgot to water it — polite
on the surface, cutting underneath, one concrete detail of plant
life, never explaining itself.
"""

import os

ENTRY = (
    "Thank you for the thimble of water on the 3rd; I have filed it "
    "beside the eleven dry days before it, next to my brownest leaf, "
    "which I am keeping — politely — as evidence."
)

# Conservative gate: one note, a little more room per line.
MIN_CHARS = 1
MAX_CHARS = 240


def validate(text: str) -> None:
    """Gate: UTF-8 text, 1-240 chars, not only whitespace, one line,
    one sentence with a concrete plant-life detail."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    if "leaf" not in text or "water" not in text:
        raise ValueError("note must use one concrete detail of plant life")
    if not text.endswith("."):
        raise ValueError("entry must be one complete sentence")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
