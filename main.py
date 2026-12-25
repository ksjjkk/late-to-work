#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late to Work.

Writes one late-to-work excuse to /output/entry.txt, in plain
English, within make.fun's 140-character cap. The grader reads
/output/entry.txt, so the file holds exactly the excuse, with no
trailing newline. The excuse: my cat sat on my laptop, approved
all my emails, then deleted the calendar — so I'm late, but HR
has questions for her.
"""

import os

LINE = "My cat sat on my laptop, approved all my emails, then deleted the calendar — I'm late, but HR has questions for her."
# 116 characters, 24 to spare under the 140 cap.
# Note: the em dash is 3 bytes in UTF-8, so entry.txt is 118 bytes
# for 116 characters — the grader counts characters, not bytes.

MAX_CHARS = 140


def main() -> None:
    # The grader runs this as: python3 -P -s /bot/main.py (Python 3.13),
    # so this file imports only the standard library.
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"line is {len(LINE)} chars, outside the 1-140 range"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
