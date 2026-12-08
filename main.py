#!/usr/bin/env python3
"""Write one verdict line to /output/entry.txt.

Entry for the make.fun bounty "Bitcoin $150K by 2027: One Line, Your Verdict"
($2.20, https://make.fun/bounty/u-destro82d-bitcoin-150k-by-2027-one-line-your-verdict-44c2bf0a),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes on
every run. It answers the bounty question in one line of at most 280
characters: will Bitcoin trade at $150,000 or higher at any point by the
end of 2027, and what is the single strongest reason? The verdict is yes,
and the reason is one number-driven mechanism: the April 2024 halving cut
new supply in half while spot ETFs now absorb more coins daily than miners
create, and every past cycle peaked 12-18 months after a halving.
"""

import os
from pathlib import Path

LINE = (
    "Yes: Bitcoin tops $150K before the end of 2027 \u2014 the April 2024 "
    "halving cut new supply in half while spot ETFs now absorb more coins "
    "daily than miners create, and every past cycle peaked 12\u201318 months "
    "after a halving."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
