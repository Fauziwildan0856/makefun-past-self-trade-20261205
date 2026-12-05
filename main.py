"""One Line to Your Past Self Before That Trade.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default: ./output).

The entry is one line addressed to the entrant's past self, moments before
the one trade he regrets: selling 2 BTC at $16,000 to cover the rent.
Two years later that same stack would have bought a house, and he is
still renting the flat he sold it to keep.
"""

import os
import sys

ENTRY = (
    "Don't sell your 2 BTC at $16,000 for next month's rent - "
    "in two years they'll buy a house, and you'll still be renting this flat."
)


def main() -> int:
    """Write ENTRY to entry.txt, validate the gate, read it back."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    # Gate: 1-280 characters, one line, not only whitespace.
    if not 1 <= len(ENTRY) <= 280:
        print(f"entry is {len(ENTRY)} characters, outside 1-280", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read back and compare byte-for-byte.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1

    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
