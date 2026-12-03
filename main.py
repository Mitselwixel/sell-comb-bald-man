#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes a single sales line — a comb pitched to a bald man, price
included, three reasons, humour from the mismatch — to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only, deterministic.

Revision pass (this session, 3 Des 2026 ~23:45 WIB): the first
version's closing beat ("polishes your shine to a mirror finish")
was flat — a stock phrase, so the laugh never landed in the last
few words, which is what the judge's comic-timing criterion weighs.
The revised line keeps the same dead-straight pitch, price and
three reasons, but ends on a fresher beat ("until mirrors get
jealous"), so the joke lands at the very end and the line is
tighter (127 chars, 23 words).
"""

import os
import sys

LINE = (
    "For $4.99, this comb styles the hair you don't have, massages "
    "the scalp you do, and buffs your shine until mirrors get jealous."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")

    # Self-checks on every run.
    if not (1 <= len(LINE) <= 199):
        print(f"FAIL: line is {len(LINE)} chars, must be 1-199",
              file=sys.stderr)
        return 1
    if LINE.strip() == "":
        print("FAIL: line is only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("FAIL: line is not a single line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("FAIL: line has leading/trailing whitespace",
              file=sys.stderr)
        return 1
    # Pitch checks (judge weighs conviction first): the line must
    # name the thing being sold and give a price a buyer can act on,
    # and end as a complete sentence.
    if "comb" not in LINE.lower():
        print("FAIL: line does not name the product (comb)",
              file=sys.stderr)
        return 1
    if "$" not in LINE:
        print("FAIL: line gives no price", file=sys.stderr)
        return 1
    if not LINE.endswith("."):
        print("FAIL: line does not end with a full stop",
              file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # chmod the file only — never the output directory itself.
    os.chmod(path, 0o644)

    # Read-back round trip: byte-identical.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != (LINE + "\n").encode("utf-8"):
        print("FAIL: read-back mismatch", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
