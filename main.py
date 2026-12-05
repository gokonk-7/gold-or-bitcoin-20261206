"""Gold or Bitcoin: One Line, One Year Out — make.fun entry.

Writes the single entry line (a pick between gold and Bitcoin as the
better store of value one year out, plus its reasoning) to
/output/entry.txt, deterministically, with no network access.
"""

import os
import sys

ENTRY = (
    "Gold: BTC -26.5% in a week, gold +2.9% \u2014 central banks buy at any "
    "price, ETF buyers flee; haven bid structural vs flow, even 35% off peak."
)


def main() -> int:
    # Graded path is /output/entry.txt; fall back to a local ./output when
    # /output is not writable (local testing).
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".write_test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
