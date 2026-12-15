#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason (make.fun entry).

Writes a single exact Bitcoin USD call for Friday, Dec 18, 2026, with the
one concrete reason behind it, to entry.txt in the output directory.

Basis (checked Dec 15, 2026): BTC traded near $45,358 after slipping under
$46,000; U.S. spot Bitcoin ETFs lost $289M on Dec 14, a third straight
outflow day; and the Fed had raised rates on Dec 9 to 4.00%-4.25%. With
the marginal ETF bid gone into a hawkish Fed, rallies keep getting sold,
so the call sits modestly below spot rather than chasing a rebound.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin $44,250 on Friday, Dec 18: no marginal bid \u2014 $289M left "
    "spot ETFs on Dec 14, a third straight outflow, after the Fed's "
    "Dec 9 hike to 4.25%."
)


def main() -> None:
    # Gate: one line of 1-160 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 160 and ENTRY.strip() == ENTRY
    assert "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
