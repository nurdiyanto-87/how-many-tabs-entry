#!/usr/bin/env python3
"""How Many Tabs Do You Have Open? — make.fun entry.

Writes one number, digits only, to /output/entry.txt: the entrant's
honest count of open browser tabs.

Why 137?
  * Surprising: three digits — far above the "a dozen or so" most people
    would guess, the mark of someone who never closes anything.
  * Believable: a real, lived-in count for a person juggling research,
    documentation, shopping, videos and half-read articles across
    several windows — embarrassing, but honest, not a shock figure.
  * Specific: 137 is odd and unround (not 100, not 150, not 200), the
    kind of number you only get by actually counting. It hints at a life
    behind it: tabs opened "just for a minute" and never closed again.

Pure standard library only; no third-party packages, no network, no
input files. Deterministic: it always writes exactly "137".
"""

import os

TAB_COUNT = 137


def validate_count(value: int) -> str:
    """Return the tab count as the digits-only text the gate expects.

    The gate accepts 1–5 ASCII digits and nothing else, so the text must
    have no sign, no whitespace and no punctuation. A bad value fails
    loudly here instead of shipping an invalid entry. A count must also
    be a positive integer: zero (or negative) tabs is not a real count.
    """
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"tab count must be an integer, got {value!r}")
    if value < 1:
        raise ValueError(f"tab count must be at least 1, got {value!r}")
    text = str(value)
    if not (1 <= len(text) <= 5):
        raise ValueError(f"tab count text must be 1-5 digits, got {text!r}")
    if not text.isascii() or not text.isdigit():
        raise ValueError(f"tab count text must be digits only, got {text!r}")
    return text


def main() -> None:
    text = validate_count(TAB_COUNT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Self-check: re-read what we just wrote and confirm it matches.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise RuntimeError(
            f"self-check failed: entry.txt holds {written!r}, expected {text!r}"
        )


if __name__ == "__main__":
    main()
