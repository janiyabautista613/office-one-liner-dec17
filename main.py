# SPDX-License-Identifier: MIT
"""The Office One-Liner Sprint — make.fun entry.

Writes a single office-life one-liner (at most 140 characters) to
/output/entry.txt, exactly as this competition's RULES.txt requires:
a program in a new repository (main.py) writes one text there, and a
sealed scorer checks it is UTF-8 text of 1 to 140 characters.
"""

from pathlib import Path

# The line, revised for punch. The printer is the most honest colleague
# in any office: everyone else says yes and quietly resents it, while
# the printer refuses out loud, in public, usually two minutes before
# the meeting. That refusal is the joke — and the envy underneath it.
# Tightening pass: dropped the filler ("really", "whole", "to anybody"),
# swapped the comma splice for an em dash so the twist lands in one
# breath, and kept it well under the 140-character cap so it reads as
# something a colleague would actually repeat at the water cooler.
LINE = "Our printer isn't broken — it's just the only one in this office allowed to say no."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
