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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(str(TAB_COUNT))


if __name__ == "__main__":
    main()
