#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026.

Ten candidates were drafted in CANDIDATES.md. The pick is unmistakably a
product review ("Two stars, would not rebook"), opens with huge specific
petty numbers (3,412 alarms snoozed, 214 gym plans abandoned), names a
concrete survivor (one houseplant still alive out of spite), and saves
the twist for the back half: the reviewer, not the year, was the buggy
update. The revision added "would not rebook" so the review framing lands
in the first four words and tightened the verb list into review
shorthand. The final line is 145 characters; the spare room under the
160 limit was left unused so nothing follows the twist. Writes the
single line (no title, no quotation marks around it) to entry.txt.
"""

import os

LINE = (
    "Two stars, would not rebook: 3,412 alarms snoozed, 214 gym plans "
    "abandoned, and one houseplant still alive out of spite — I was the "
    "buggy update."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 160, f"entry is {len(LINE)} characters, limit is 160"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    try:
        os.chmod(output_dir, 0o755)
    except PermissionError:
        pass  # grader-owned mount; the directory mode is not ours to set

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
