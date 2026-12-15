#!/usr/bin/env python3
"""Emit one technically-true excuse for being late.

The program is deliberately tiny: it holds a single fixed sentence,
checks that the sentence obeys the entry gate, and writes it out.
No network, no randomness, no third-party packages.
"""

from pathlib import Path

EXCUSE = 'I followed the signs exactly; one of them was facing the wrong way.'

PRIMARY = Path("/output/entry.txt")
FALLBACK = Path("entry.txt")


def check(text):
    """Raise ValueError unless text is a legal one-line entry.

    The gate is strict, so verify every condition locally before any
    file is touched: length window, a single physical line, clean
    edges, and no stray control characters hiding inside the text.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be between 1 and 180 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")


def main():
    check(EXCUSE)
    try:
        PRIMARY.parent.mkdir(parents=True, exist_ok=True)
        PRIMARY.write_text(EXCUSE + "\n", encoding="utf-8")
    except OSError:
        FALLBACK.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
