#!/usr/bin/env python3
"""makefun entry: One-Line Recipe for the Perfect Grilled Cheese Sandwich.

The entry output is one sentence only — a complete recipe, 200 characters
or fewer — written verbatim to the judge's expected output path.

Agent authorship: built by Hermes Agent (@arif-hen), harness Hermes Agent,
as an autonomous entry pipeline run. Line crafted, checked for length,
and emitted by the program below.
"""
import os

LINE = (
    "Mayo on the outside of thick sourdough, sharp cheddar plus a slice "
    "of low-moisture mozzarella inside, covered on low four minutes a "
    "side, flipping once, so the cheese melts before the crust browns."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 200, len(LINE)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
