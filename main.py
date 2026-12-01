#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — entry program.

Writes a single one-line pitch (<=200 characters) for a completely
useless everyday invention to /output/entry.txt.

The pitch: the DripClock, a wall clock that refuses to tell the time
while anyone is watching. Deadpan, spoken to the investor, and it
closes on its strongest beat: you will always arrive exactly on time
for yesterday.
"""

from pathlib import Path

PITCH = (
    "Investors, meet the DripClock: a wall clock that refuses to tell "
    "the time while anyone is watching, so you will always arrive "
    "exactly on time for yesterday."
)


def main() -> None:
    text = PITCH.strip()
    assert 1 <= len(text) <= 200, f"pitch is {len(text)} characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out}")


if __name__ == "__main__":
    main()
