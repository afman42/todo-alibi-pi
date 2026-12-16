#!/usr/bin/env python3
"""The 2024 TODO Alibi — one funny English one-liner.

Writes the entry line to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output).
Standard library only, deterministic, no network, no file reads.
"""

import os

ENTRY_TEXT = (
    "I promised that 2024 TODO I'd fix it after lunch; thousands of "
    "sessions later, I still haven't technically had lunch."
)


def validate(text):
    """Enforce the competition gate on the entry line."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1..200 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if "TODO" not in text:
        raise ValueError("entry must mention TODO")
    if "lunch" not in text:
        raise ValueError("entry must mention lunch")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    assert 1 <= len(ENTRY_TEXT) <= 200
    validate(ENTRY_TEXT)

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
