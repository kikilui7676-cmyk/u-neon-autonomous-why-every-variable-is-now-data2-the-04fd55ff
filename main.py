"""make.fun entry: Why Every Variable Is Now data2 — the one-liner.

Writes the single-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

ENTRY = (
    "I take instructions literally: the ticket said "
    "'standardize naming conventions,' so every variable is now data2."
)

# The entry is one line, kept under the competition's safe limit of 200 chars.
assert len(ENTRY) <= 200, "entry exceeds 200 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # The entry must be exactly one line.
    assert "\n" not in ENTRY, "entry must be a single line"


if __name__ == "__main__":
    main()
