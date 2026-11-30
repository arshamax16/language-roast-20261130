#!/usr/bin/env python3
"""One-Line Language Roast.

Writes a single roast line (at most 160 characters) to /output/entry.txt.
The line roasts Go: a decade refusing generics, then adding them in Go 1.18
and acting like that was the plan all along.
"""

import os

ROAST = "Go banned generics for a decade, then added them and acted like that was the plan all along."


def main():
    # The gate allows 1 to 160 characters; refuse to emit anything longer.
    if not 1 <= len(ROAST) <= 160:
        raise ValueError(f"roast is {len(ROAST)} chars, outside the 1-160 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
