#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single excuse line to /output/entry.txt, as the
competition kit requires: UTF-8 text, 1 to 140 characters.
"""

import os

# Second pass: the door is not an obstacle, it is the one colleague
# brave enough to say the quiet part about overtime out loud.
EXCUSE = (
    "Sorry I'm late: my front door locked me in to discuss "
    "work-life balance, and honestly, it made excellent points."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 140, "excuse must fit the 140-character gate"
    assert "\n" not in text, "excuse must be one line"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
