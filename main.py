#!/usr/bin/env python3
"""The second samosa: one line about typing dots that vanish.

Priya typed for four minutes, then stopped. The writer had been
saving a second samosa in case her answer to dinner was yes.
Eating it is the verdict the dots never sent.

Writes the single line (107 characters, inside the 140 cap) as
UTF-8 to /output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only, deterministic, no network.
"""

import os

LINE = (
    "Priya typed for four minutes, stopped, so I ate the second "
    "samosa I'd saved in case she said yes to dinner."
)


def main():
    # Guard the 140 cap in code so the line can never drift over it.
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
