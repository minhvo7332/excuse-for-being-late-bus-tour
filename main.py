#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes a single excuse line to /output/entry.txt, exactly as the
competition's gate reads it: UTF-8 text, 1 to 140 characters, one line.

The line: a deadpan text you would actually send a boss. Beat one sets
up an ordinary delay (the bus driver took a wrong turn); beat two
reverses it into something absurd (he gave all 12 passengers a free
tour of the industrial estate before admitting it). The consequence is
counted and concrete: 12 people, one industrial estate. The file holds
the line with no trailing newline, so the gate counts exactly the line.
"""

import os

LINE = (
    "Sorry I'm late \u2014 the bus driver took a wrong turn and gave all "
    "12 of us a free tour of the industrial estate before admitting it."
)


def main() -> None:
    # Gate: 1-140 chars, one line. Fail loudly here rather than ship invalid.
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE, "line breaks the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
