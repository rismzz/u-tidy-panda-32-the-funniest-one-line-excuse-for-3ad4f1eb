#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late Because Your Cat Sat
on Your Shoes.

program/v1 gate: UTF-8 text of 1 to 159 characters written to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, stdlib only, no network.

Voice: cat-hostage, specific — both shoes held like rent collateral
under an unblinking stare, as if the shoes secure a debt.
Punchline last.
"""

import os

LINE = (
    "Sorry I'm late: my cat is sitting on both shoes, staring like "
    "I owe her rent and these are collateral."
)

assert 1 <= len(LINE) <= 159, f"line is {len(LINE)} chars"
assert "\n" not in LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
