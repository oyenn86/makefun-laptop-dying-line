#!/usr/bin/env python3
"""The funniest one-line thing a laptop says before dying.

Writes one line (1-120 chars, UTF-8, no trailing newline) to
/output/entry.txt: the laptop's last words at 1% battery with a
flickering screen.
"""

import os

LINE = "Flickering at 1%: if I die mid-sentence, blame the 47 tabs. They were all 'essential research'."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check, same rules as the sealed scorer: 1-120 characters,
    # single line, UTF-8, not only whitespace, no trailing newline.
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
